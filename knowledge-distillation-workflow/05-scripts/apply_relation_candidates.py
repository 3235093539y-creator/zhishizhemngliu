#!/usr/bin/env python3
"""apply_relation_candidates.py — 将已批准的关系候选写回 KU（默认 dry-run）。"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

from _relation_schema import INVERSE_MAP, RELATION_TYPES

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
TODAY = "2026-11-26"

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise SystemExit(f"no frontmatter: {path}")
    return yaml.safe_load(match.group(1)) or {}, text[match.end():]


def rel_path(path: Path) -> str:
    return f"{path.parent.name}/{path.name}"


def add_bullet(body: str, target: Path, relation_type: str, note: str) -> str:
    bullet = f"- [{target.stem}](../{rel_path(target)})（{relation_type}：{note}）"
    if bullet in body:
        return body
    if "- 待补（目标 KU 与 relation 确认后再补）" in body:
        return body.replace("- 待补（目标 KU 与 relation 确认后再补）", bullet, 1)
    marker = "## 相关知识元"
    if marker not in body:
        return body.rstrip() + f"\n\n## 相关知识元\n\n{bullet}\n"
    idx = body.find(marker) + len(marker)
    end = body.find("\n## ", idx)
    section = body[idx:end if end != -1 else len(body)]
    if not section.strip():
        replacement = f"\n\n{bullet}\n"
    else:
        replacement = section.rstrip() + f"\n{bullet}\n"
    return body[:idx] + replacement + (body[end:] if end != -1 else "")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidates", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    paths = {}
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name != "README.md":
            paths[path.stem] = path

    files = {}
    seen = set()
    stats = {"rows": 0, "pairs": 0, "inverse": 0, "skipped": 0, "rejected": 0}
    rejected = []
    for line in args.candidates.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        stats["rows"] += 1
        source, target = row.get("source_slug"), row.get("target_slug")
        rtype = row.get("relation_type")
        if source not in paths or target not in paths:
            stats["rejected"] += 1; rejected.append((source, target, rtype, "missing endpoint")); continue
        if rtype not in RELATION_TYPES:
            stats["rejected"] += 1; rejected.append((source, target, rtype, "invalid type")); continue
        pair = (source, target, rtype)
        if pair in seen:
            stats["skipped"] += 1; continue
        seen.add(pair)
        source_path, target_path = paths[source], paths[target]
        source_fm, source_body = files.get(source_path, load(source_path))
        target_fm, target_body = files.get(target_path, load(target_path))
        existing = {(r.get("target"), r.get("relation_type")) for r in source_fm.get("relations") or []}
        rel_target = f"../{rel_path(target_path)}"
        if (rel_target, rtype) in existing:
            stats["skipped"] += 1; continue
        note = row.get("note") or f"{source} → {target}"
        evidence = row.get("evidence_quote") or note
        evidence_ref = row.get("evidence_ref")
        confidence = "high" if row.get("tier") == "tier1" else "medium"
        source_fm.setdefault("relations", []).append({
            "target": rel_target, "relation_type": rtype, "note": note,
            "evidence": evidence, "evidence_ref": evidence_ref,
            "relation_source": "explicit", "confidence": confidence,
            "review_status": "evidence_backed_relation",
        })
        stats["pairs"] += 1
        inverse = INVERSE_MAP.get(rtype)
        if inverse:
            inv_target = f"../{rel_path(source_path)}"
            have = {(r.get("target"), r.get("relation_type")) for r in target_fm.get("relations") or []}
            if (inv_target, inverse) not in have:
                target_fm.setdefault("relations", []).append({
                    "target": inv_target, "relation_type": inverse, "note": f"反向：{note}",
                    "evidence": evidence, "evidence_ref": evidence_ref,
                    "relation_source": "explicit", "confidence": confidence,
                    "review_status": "evidence_backed_relation",
                })
                stats["inverse"] += 1
            target_body = add_bullet(target_body, source_path, inverse, f"反向：{note}")
        source_body = add_bullet(source_body, target_path, rtype, note)
        files[source_path] = (source_fm, source_body)
        files[target_path] = (target_fm, target_body)

    for path, (fm, body) in files.items():
        if args.apply:
            fm["updated"] = TODAY
            fm["version"] = int(fm.get("version", 1)) + 1
            path.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=240) + "---\n" + body, encoding="utf-8")

    print(json.dumps({"applied": args.apply, **stats, "rejected_detail": rejected[:20]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
