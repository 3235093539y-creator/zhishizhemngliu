#!/usr/bin/env python3
"""plan_source_semantics.py — 按来源段落生成关系抽取窗口。"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
SOURCES = BASE / "02-sources"
INDEX = BASE / "03-knowledge" / "quality" / "relation-index.yml"
OUT = BASE / "06-runtime" / "checkpoints" / "source-relations-2026-12-06"


def load(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(m.group(1)) or {} if m else {}


def norm(value: str) -> str:
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", str(value or "")).lower()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit-docs", type=int, default=0)
    parser.add_argument("--max-windows", type=int, default=80)
    parser.add_argument("--skip-existing", action="store_true", help="skip docs with an existing window file")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    rels = yaml.safe_load(INDEX.read_text(encoding="utf-8")) or []
    sem = Counter()
    for r in rels:
        if r.get("relation_type") != "member_of":
            sem[r.get("source")] += 1
            sem[r.get("target")] += 1

    units = []
    name_map = defaultdict(set)
    for p in sorted(UNITS.glob("*/*.md")):
        if p.name == "README.md":
            continue
        fm = load(p)
        typ, title, en = fm.get("type"), fm.get("title", ""), fm.get("name_en", "")
        names = {title, en, *[str(x) for x in (fm.get("aliases") or [])]}
        names = {x for x in names if x}
        units.append({"slug": p.stem, "ref": f"{p.parent.name}/{p.name}", "type": typ, "names": names})
        for n in names:
            name_map[norm(n)].add(p.stem)
    unique = {k: next(iter(v)) for k, v in name_map.items() if len(v) == 1 and len(k) >= 2}
    by_slug = {u["slug"]: u for u in units}

    # source docs from KU evidence refs
    doc_to_path = {}
    canonical = {}
    for d in SOURCES.iterdir():
        if not d.is_dir():
            continue
        mds = [x for x in d.glob("*.md") if x.name != "README.md"]
        if mds:
            path = max(mds, key=lambda x: x.stat().st_size)
            doc_to_path[d.name] = path
            m = re.match(r"2020-margolin-whd[12]-ch(\d+)-", d.name)
            if m:
                alias = f"world-design-history-ch{int(m.group(1))}"
                doc_to_path[alias] = path
                canonical[alias] = d.name

    isolated_by_doc = Counter()
    # count isolated units per doc via sources
    for p in UNITS.glob("*/*.md"):
        if p.name == "README.md":
            continue
        fm = load(p); ref = f"{p.parent.name}/{p.name}"
        if sem[ref] != 0:
            continue
        for s in fm.get("sources") or []:
            doc = (s.get("evidence_ref") or {}).get("doc_id")
            if doc:
                isolated_by_doc[canonical.get(doc, doc)] += 1

    docs = [(d, n) for d, n in isolated_by_doc.items() if d in doc_to_path]
    if args.skip_existing:
        docs = [(d, n) for d, n in docs if not (OUT / f"{d}.jsonl").exists()]
    docs.sort(key=lambda x: -x[1])
    if args.limit_docs:
        docs = docs[: args.limit_docs]

    name_pattern = re.compile("|".join(re.escape(k) for k in sorted(unique, key=len, reverse=True)), re.I) if unique else None
    summary = []
    for doc_id, iso_count in docs:
        path = doc_to_path[doc_id]
        lines = path.read_text(encoding="utf-8").splitlines()
        windows = []
        start = 0
        for i, line in enumerate(lines + [""], start=1):
            if line.strip():
                continue
            if i - 1 <= start:
                start = i
                continue
            text = "\n".join(lines[start:i - 1]).strip()
            found = []
            if name_pattern is not None:
                for m in name_pattern.finditer(norm(text)):
                    slug = unique.get(m.group(0).lower())
                    if slug:
                        found.append(slug)
            found = list(dict.fromkeys(found))
            if len(found) >= 2:
                iso = [s for s in found if sem[by_slug[s]["ref"]] == 0]
                if iso:
                    windows.append({
                        "doc_id": doc_id, "source_file": str(path.relative_to(BASE)),
                        "line_start": start + 1, "line_end": i - 1,
                        "text": text[:6000], "candidate_slugs": found,
                        "isolated_slugs": iso,
                    })
            start = i
        windows.sort(key=lambda w: (-len(w["isolated_slugs"]), w["line_start"]))
        windows = windows[: args.max_windows]
        out = OUT / f"{doc_id}.jsonl"
        out.write_text("\n".join(json.dumps(w, ensure_ascii=False) for w in windows) + ("\n" if windows else ""), encoding="utf-8")
        summary.append({"doc_id": doc_id, "isolated_units": iso_count, "windows": len(windows)})

    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# 来源语义抽取窗口（2026-12-06）", "", "| 来源 | 孤岛 KU | 窗口 |", "|---|---:|---:|"]
    for s in summary:
        lines.append(f"| {s['doc_id']} | {s['isolated_units']} | {s['windows']} |")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"docs": len(summary), "windows": sum(s["windows"] for s in summary)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
