#!/usr/bin/env python3
"""plan_source_relations.py — 从 D8 来源段落提取显式关系候选（只读）。"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT_DIR = BASE / "06-runtime" / "checkpoints" / "relation-batch-05"
D8_YAML = [
    BASE / "06-runtime" / "checkpoints" / "distill-batch-08" / "books" / "wang.yaml",
    BASE / "06-runtime" / "checkpoints" / "distill-batch-08" / "books" / "zhu.yaml",
]
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
GENERIC = {
    "设计","文化","艺术","现代主义","设计史","设计研究","工业设计","建筑","产品","技术","社会","历史",
    "理论","方法","范式","消费","生产","媒介","美学","学科","科学","教育","实践","研究","国家","城市",
    "大学","杂志","报纸","公司","组织","机构","博物馆","展览","会议","作品","出版物","人物","地点",
    "时期","运动","术语","风格","材料","工艺","市场","广告","电影","摄影","平面设计","室内设计",
}

# (source_type, target_type, relation_type, capture regex)
RULES = [
    ("person", "institution", "associated_institution", r"(?:任教于|任职于|工作于|教授于|执教于)\s*([^，。；;]{2,30})"),
    ("event", "place", "occurred_at", r"(?:在|于)\s*([^，。；;]{2,20}?)\s*(?:举行|召开|举办)"),
    ("publication", "institution", "published_by", r"([^，。；;]{2,30}?)\s*(?:出版社|出版)"),
    ("institution", "place", "located_at", r"(?:位于|设于|坐落于)\s*([^，。；;]{2,30})"),
    ("work", "place", "located_at", r"(?:位于|收藏于)\s*([^，。；;]{2,30})"),
    ("work", "movement", "instantiates", r"(?:属于|代表|典型)\s*([^，。；;]{2,30})"),
    ("publication", "publication", "cites", r"(?:引用|参见)\s*([^，。；;]{2,30})"),
]


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    return yaml.safe_load(match.group(1)) or {}, text[match.end():]


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", value)


def base_names(unit: dict) -> list[str]:
    title = unit["title"]
    if re.search(r"ch\d{2}-", title):
        return []
    core = re.sub(r"《|》|〈|〉", "", title)
    core = re.split(r"（", core)[0].strip()
    candidates = [core, unit.get("en", "")] + list(unit.get("aliases") or [])
    names = []
    for raw in candidates:
        raw = str(raw or "").strip()
        if not raw or raw.lower() in GENERIC or re.search(r"ch\d{2}-[a-z]+-\d+", raw):
            continue
        if re.search(r"[一-鿿]", raw):
            if len(re.sub(r"[^一-鿿·]", "", raw)) < 3:
                continue
        else:
            words = raw.split()
            if len(words) < 2 and len(raw) < 5:
                continue
            if raw[0].islower():
                continue
        names.append(raw)
    return list(dict.fromkeys(names))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--new-yaml", nargs="*", type=Path, default=[])
    parser.add_argument("--all", action="store_true", help="scan all units")
    args = parser.parse_args()

    units = {}
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm, body = load(path)
        desc = re.search(r"## 描述\n+(.*?)(?=\n## |\Z)", body, re.S)
        units[path.stem] = {
            "slug": path.stem, "type": fm.get("type"), "title": fm.get("title", ""),
            "en": fm.get("name_en", ""), "aliases": fm.get("aliases") or [], "fm": fm,
            "desc": desc.group(1).strip() if desc else "",
        }
    new_slugs = set(units) if args.all else set()
    for path in ([] if args.all else (args.new_yaml or D8_YAML)):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for ku in data.get("kus") or []:
            if ku.get("slug") in units:
                new_slugs.add(ku["slug"])
    if args.limit:
        new_slugs = set(sorted(new_slugs)[: args.limit])

    name_map = defaultdict(set)
    for slug, unit in units.items():
        for name in base_names(unit):
            name_map[norm(name)].add(slug)
        if unit["type"] == "person":
            core = re.split(r"（", re.sub(r"《|》|〈|〉", "", unit["title"]))[0].strip()
            if "·" in core:
                surname = core.split("·")[-1].strip()
                if len(surname) >= 2:
                    name_map[norm(surname)].add(slug)
            if unit["en"]:
                last = unit["en"].split()[-1]
                if len(last) >= 4 and last[0].isupper():
                    name_map[norm(last)].add(slug)
    unique_names = {k: next(iter(v)) for k, v in name_map.items() if len(v) == 1}
    names_sorted = sorted(unique_names, key=len, reverse=True)

    existing = set()
    index = BASE / "03-knowledge" / "quality" / "relation-index.yml"
    for row in yaml.safe_load(index.read_text(encoding="utf-8")) or []:
        existing.add((row.get("source"), row.get("target"), row.get("relation_type")))
    # map slug -> units relative path
    paths = {p.stem: f"{p.parent.name}/{p.name}" for p in UNITS.glob("*/*.md") if p.name != "README.md"}

    candidates = {}
    for slug in sorted(new_slugs):
        unit = units[slug]
        for source in unit["fm"].get("sources") or []:
            ref = source.get("evidence_ref") or {}
            source_file = ref.get("source_file")
            doc_id = ref.get("doc_id")
            location = source.get("location") or ""
            if not source_file or not doc_id:
                continue
            path = BASE / source_file
            if not path.exists():
                continue
            span = re.search(r"行\s*(\d+)(?:\s*[-–]\s*(\d+))?", location)
            if not span:
                continue
            lines = path.read_text(encoding="utf-8-sig").splitlines()
            start = max(1, int(span.group(1)) - 2)
            end = min(len(lines), int(span.group(2) or span.group(1)) + 2)
            text = "\n".join(lines[start - 1:end])
            for sentence in re.split(r"(?<=[。！？.!?;；])\s*", text):
                if not sentence.strip():
                    continue
                for source_type, target_type, relation_type, regex in RULES:
                    if unit["type"] != source_type:
                        continue
                    for match in re.finditer(regex, sentence, re.I):
                        fragment = match.group(1).strip()
                        if not fragment:
                            continue
                        for name in names_sorted:
                            target_slug = unique_names[name]
                            if target_slug == slug or units[target_slug]["type"] != target_type:
                                continue
                            if name.lower() not in fragment.lower():
                                continue
                            key = (slug, target_slug, relation_type)
                            if key in candidates or (paths[slug], paths[target_slug], relation_type) in existing:
                                continue
                            candidates[key] = {
                                "source_slug": slug, "target_slug": target_slug,
                                "relation_type": relation_type, "tier": "source",
                                "note": f"{unit['title']} → {units[target_slug]['title']}",
                                "evidence_quote": sentence.strip()[:500],
                                "evidence_ref": f"{source_file}#L{start}-L{end}", "source_doc": doc_id,
                                "source_type": unit["type"], "target_type": target_type,
                                "method": f"source:{regex}",
                            }
                            break

    args.out_dir.mkdir(parents=True, exist_ok=True)
    rows = sorted(candidates.values(), key=lambda x: (x["source_slug"], x["relation_type"]))
    (args.out_dir / "candidates.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + ("\n" if rows else ""), encoding="utf-8")
    by_type = Counter((r["source_type"], r["target_type"], r["relation_type"]) for r in rows)
    lines = ["# Relation R5 来源段落候选", "", f"- D8 扫描：{len(new_slugs)}", f"- 候选：{len(rows)}", "", "## 分布", ""]
    for (st, tt, rt), count in by_type.most_common():
        lines.append(f"- {st} → {tt} `{rt}`：{count}")
    (args.out_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"new": len(new_slugs), "candidates": len(rows), "by_type": {f"{a}->{b}:{c}": n for (a,b,c),n in by_type.items()}}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
