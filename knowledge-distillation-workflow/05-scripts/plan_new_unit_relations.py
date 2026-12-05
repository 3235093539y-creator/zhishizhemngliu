#!/usr/bin/env python3
"""plan_new_unit_relations.py — 为 D6/D7 新增 KU 生成显式关系候选（只读）。"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT_DIR = BASE / "06-runtime" / "checkpoints" / "relation-batch-02"
LEDGERS = [
    "1982-cross-designerly-ways-of-knowing",
    "2001-cross-designerly-ways-of-knowing-discipline-science",
    "2009-lees-maffei-production-consumption-mediation",
    "2010-cross-developing-design-as-a-discipline",
    "2013-lees-maffei-huppatz-why-design-history",
    "2016-lees-maffei-design-history-state-of-the-art",
    "2016-palmer-dodson-aesthetics",
    "2017-lees-maffei-design-history-at-40",
]

GENERIC = {
    "设计","文化","艺术","现代主义","设计史","设计研究","工业设计","建筑","产品","技术","社会","历史",
    "理论","方法","范式","消费","生产","媒介","美学","学科","科学","教育","实践","研究","国家","城市",
    "大学","杂志","报纸","公司","组织","机构","博物馆","展览","会议","作品","出版物","人物","地点",
    "时期","运动","术语","风格","材料","工艺","市场","广告","电影","摄影","平面设计","室内设计",
    "design","culture","art","modernism","design history","design studies","history","theory","method",
    "education","science","technology","society","production","consumption","mediation","aesthetics",
}

# 只有“作者/设计者/提出者”明确出现在描述里才建卡；不做共现。
AUTHOR_PATTERNS = [
    ("publication", "authored_by", r"^\s*([^，。；;]{1,40}?)(?:等)?(?:合)?(?:专著|著|编著|编|主编)", "tier1"),
    ("publication", "authored_by", r"(?:by|著|编)\s*([^，。；;]{1,30})", "tier2"),
    ("work", "created_by", r"^\s*(?:由)?([^，。；;]{1,30}?)(?:等)?(?:合作)?(?:设计|创作)", "tier1"),
    ("work", "created_by", r"(?:由|by)\s*([^，。；;]{1,30}?)\s*(?:设计|创作)", "tier2"),
    ("work", "created_by", r"([^，。；;]{2,20}?)为[^，。；;]{2,20}?设计", "tier2"),
    ("term", "introduced_by", r"^\s*([^，。；;]{1,30}?)(?:提出|首创|coined|introduced)", "tier1"),
]

PERSON_REL_PATTERNS = [
    ("person", "associated_institution", r"(?:任教于|任职于|工作于|教授于|执教于|任教|任职|执教)\s*([^，。；;]{2,30})", "tier2"),
    ("person", "influenced_by", r"受([^，。；;]{2,20})影响", "tier2"),
    ("person", "influenced", r"影响([^，。；;]{2,20})", "tier2"),
]

PUBLICATION_PATTERNS = [
    ("publication", "published_by", r"([^，。；;]{2,30})(?:出版社|出版)", "tier2"),
    ("publication", "cites", r"(?:引用|参见)\s*([^，。；;]{2,30})", "tier2"),
]

INSTITUTION_PATTERNS = [
    ("institution", "located_at", r"(?:位于|设于|坐落于)\s*([^，。；;]{2,30})", "tier2"),
    ("event", "occurred_at", r"(?:在|于)\s*([^，。；;]{2,30}?)(?:举行|召开|举办)", "tier2"),
    ("work", "located_at", r"(?:收藏于|位于)\s*([^，。；;]{2,30})", "tier2"),
    ("work", "instantiates", r"(?:属于|代表)\s*([^，。；;]{2,30})", "tier2"),
]

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    return yaml.safe_load(match.group(1)) or {}, text[match.end():]


def section(body: str, name: str) -> str:
    match = re.search(rf"## {name}\n+(.*?)(?=\n## |\Z)", body, re.S)
    return match.group(1).strip() if match else ""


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
    parser.add_argument("--new-yaml", nargs="*", type=Path, default=[])
    parser.add_argument("--all", action="store_true", help="scan all units, not only new ledgers")
    args = parser.parse_args()

    units = {}
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm, body = load(path)
        desc = section(body, "描述") or fm.get("description") or ""
        units[path.stem] = {
            "slug": path.stem, "path": path, "type": fm.get("type"), "title": fm.get("title", ""),
            "en": fm.get("name_en", ""), "aliases": fm.get("aliases") or [],
            "fm": fm, "body": body, "desc": desc,
        }

    new_slugs = set()
    if args.all:
        new_slugs = set(units)
    elif args.new_yaml:
        for path in args.new_yaml:
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            for ku in data.get("kus") or []:
                slug = ku.get("slug")
                if slug in units:
                    new_slugs.add(slug)
    else:
        for doc_id in LEDGERS:
            ledger = BASE / "04-processing" / doc_id / "candidate-ledger.jsonl"
            if not ledger.exists():
                continue
            for line in ledger.read_text(encoding="utf-8").splitlines():
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if row.get("candidate_type") != "unit":
                    continue
                payload = row.get("payload") or {}
                if (payload.get("knowledge_match") or {}).get("status") != "novel":
                    continue
                slug = Path(payload.get("written_to") or "").stem
                if slug in units:
                    new_slugs.add(slug)

    # name index: full names unique; person surname aliases unique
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

    existing = set()
    paths = {slug: f"{u['path'].parent.name}/{u['path'].name}" for slug, u in units.items()}
    index = BASE / "03-knowledge" / "quality" / "relation-index.yml"
    if index.exists():
        for row in yaml.safe_load(index.read_text(encoding="utf-8")) or []:
            existing.add((row.get("source"), row.get("target"), row.get("relation_type")))

    def split_names(fragment: str) -> list[str]:
        fragment = re.sub(r"[（(].*?[）)]", "", fragment)
        parts = re.split(r"[、，,&]|与|和|\band\b", fragment)
        return [p.strip() for p in parts if p.strip()]

    def resolve(fragment: str, expected_type: str) -> list[str]:
        found = []
        for token in split_names(fragment):
            slug = unique_names.get(norm(token))
            if slug and (expected_type is None or units[slug]["type"] == expected_type):
                found.append(slug)
        if found:
            return list(dict.fromkeys(found))
        # 作者串常含“沃克设计史…专著”之类的额外词；退回到片段内最长唯一名匹配
        haystack = norm(fragment)
        for name in sorted(unique_names, key=len, reverse=True):
            slug = unique_names[name]
            if (expected_type is not None and units[slug]["type"] != expected_type) or len(name) < 2:
                continue
            if name in haystack:
                found.append(slug)
                if len(found) >= 6:
                    break
        return list(dict.fromkeys(found))

    candidates = {}
    for slug in sorted(new_slugs):
        unit = units[slug]
        desc = unit["desc"]
        if not desc:
            continue
        ref = next((s.get("evidence_ref") for s in unit["fm"].get("sources") or [] if s.get("evidence_ref")), {})
        doc_id = ref.get("doc_id")
        source_file = ref.get("source_file")
        patterns = []
        for source_type, relation_type, regex, tier in AUTHOR_PATTERNS + INSTITUTION_PATTERNS + PUBLICATION_PATTERNS:
            if unit["type"] == source_type:
                patterns.append((relation_type, regex, tier))
        if unit["type"] == "person":
            patterns += [(rt, rx, tier) for st, rt, rx, tier in PERSON_REL_PATTERNS if st == "person"]
        for relation_type, regex, tier in patterns:
            for match in re.finditer(regex, desc, re.I):
                fragment = match.group(1).strip()
                target_type = {
                    "authored_by": "person", "created_by": "person", "introduced_by": "person",
                    "associated_institution": "institution", "located_at": "place",
                    "occurred_at": "place", "instantiates": "movement",
                    "published_by": "institution", "influenced_by": None, "cites": "publication",
                    "influenced": None,
                }.get(relation_type)
                for target_slug in resolve(fragment, target_type):
                    key = (slug, target_slug, relation_type)
                    if key in candidates or (paths[slug], paths[target_slug], relation_type) in existing:
                        continue
                    candidates[key] = {
                        "source_slug": slug, "target_slug": target_slug,
                        "relation_type": relation_type, "tier": tier,
                        "note": f"{unit['title']} → {units[target_slug]['title']}",
                        "evidence_quote": match.group(0)[:300],
                        "evidence_ref": f"{source_file}#L1" if source_file else None,
                        "source_doc": doc_id,
                        "source_type": unit["type"], "target_type": target_type,
                        "method": f"desc:{regex}",
                    }

    args.out_dir.mkdir(parents=True, exist_ok=True)
    rows = sorted(candidates.values(), key=lambda x: (x["tier"], x["source_slug"], x["relation_type"]))
    (args.out_dir / "candidates.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + ("\n" if rows else ""),
        encoding="utf-8",
    )
    by_type = Counter((r["source_type"], r["target_type"], r["relation_type"]) for r in rows)
    summary = [
        "# Relation R2 候选摘要", "",
        f"- 新 KU：{len(new_slugs)}",
        f"- 候选：{len(rows)}（tier1 {sum(1 for r in rows if r['tier']=='tier1')} / tier2 {sum(1 for r in rows if r['tier']=='tier2')}）",
        "", "## 类型分布", "",
    ]
    for (st, tt, rt), count in by_type.most_common():
        summary.append(f"- {st} → {tt} `{rt}`：{count}")
    (args.out_dir / "summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print(json.dumps({"new": len(new_slugs), "candidates": len(rows), "by_type": {f"{a}->{b}:{c}": n for (a,b,c),n in by_type.items()}}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
