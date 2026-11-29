#!/usr/bin/env python3
"""audit_fuzzy_boundaries.py — 查找跨类型同名/近义的模糊边界知识元。"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT_MD = BASE / "04-processing" / "reports" / "fuzzy-boundary-audit-2026-11-29.md"
OUT_JSON = BASE / "04-processing" / "reports" / "fuzzy-boundary-audit-2026-11-29.json"

RECOMMEND = {
    ("movement", "term"): "merge_to_movement",
    ("procedure", "term"): "review_procedure_vs_term",
    ("event", "institution"): "disambiguate",
    ("publication", "term"): "disambiguate",
    ("institution", "work"): "disambiguate",
    ("institution", "publication"): "disambiguate",
    ("movement", "publication"): "disambiguate",
    ("institution", "person"): "disambiguate",
    ("period", "term"): "disambiguate",
    ("institution", "place"): "disambiguate",
    ("institution", "symbol"): "disambiguate",
    ("device", "institution"): "disambiguate",
    ("event", "publication"): "disambiguate",
    ("publication", "work"): "disambiguate",
    ("event", "term"): "disambiguate",
    ("person", "work"): "disambiguate",
    ("place", "polity"): "review_place_polity",
    ("genre", "term"): "review_genre_vs_term",
    ("event", "work"): "disambiguate",
    ("infrastructure", "institution"): "disambiguate",
    ("institution", "movement"): "disambiguate",
}


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) or {}


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", value)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    units = []
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm = load(path)
        units.append({
            "slug": path.stem, "type": fm.get("type"), "title": fm.get("title", ""),
            "en": fm.get("name_en", ""), "disambiguation": fm.get("disambiguation", ""),
            "sources": len(fm.get("sources") or []), "relations": len(fm.get("relations") or []),
        })
    groups = defaultdict(list)
    for unit in units:
        key = norm(unit["title"]) or norm(unit["en"])
        if key:
            groups[key].append(unit)
    rows = []
    for key, items in groups.items():
        types = tuple(sorted({x["type"] for x in items}))
        slugs = {x["slug"] for x in items}
        if len(types) < 2 or len(slugs) < 2:
            continue
        pair = types if len(types) == 2 else types
        rec = RECOMMEND.get(types) or RECOMMEND.get((types[0], types[1])) if len(types) == 2 else "review_multi_type"
        rows.append({"key": key, "types": list(types), "recommendation": rec or "review", "items": items})
    pair_counts = Counter(tuple(r["types"]) for r in rows)
    rec_counts = Counter(r["recommendation"] for r in rows)
    missing_dis = [r for r in rows if not all(x["disambiguation"] for x in r["items"])]

    lines = [
        "# 模糊边界知识元审计", "",
        "> 日期：2026-11-29",
        f"> 范围：{len(units)} 个 KU；跨类型同名/近义组 {len(rows)}。",
        "> 只读审计；不合并、不改类型。", "",
        "## 摘要", "",
    ]
    for pair, count in pair_counts.most_common():
        lines.append(f"- {'/'.join(pair)}：**{count}** 组")
    lines += ["", "## 建议动作", ""]
    for rec, count in rec_counts.most_common():
        lines.append(f"- `{rec}`：**{count}** 组")
    lines += ["", "## 分组清单", "", "| 名称 | 类型 | slugs | 建议 | disambiguation |", "|---|---|---|---|---|"]
    for row in sorted(rows, key=lambda x: (x["types"], x["key"])):
        title = row["items"][0]["title"]
        slugs = " / ".join(x["slug"] for x in row["items"])
        dis = "有" if all(x["disambiguation"] for x in row["items"]) else "缺"
        lines.append(f"| {title} | {'/'.join(row['types'])} | {slugs} | {row['recommendation']} | {dis} |")
    lines += ["", "## 说明", "",
              "- `merge_to_movement`：movement/term 同指，建议保留 movement。",
              "- `review_procedure_vs_term`：procedure 是可执行方法，term 是概念名；需按原文侧重裁决。",
              "- `disambiguate`：不同对象共用名称，应补 `disambiguation`，不合并。",
              "- `review_place_polity`：地理区域与政体，保留双卡并互相指向。",
              ""]
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    OUT_JSON.write_text(json.dumps({"summary": {"groups": len(rows), "pair_counts": {"/".join(k): v for k, v in pair_counts.items()}, "recommendations": rec_counts, "missing_disambiguation": len(missing_dis)}, "groups": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"groups": len(rows), "pair_counts": {"/".join(k): v for k, v in pair_counts.items()}, "recommendations": rec_counts, "missing_disambiguation": len(missing_dis)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
