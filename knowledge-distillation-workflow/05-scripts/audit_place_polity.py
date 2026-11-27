#!/usr/bin/env python3
"""audit_place_polity.py — 审计 place/polity 主卡与地区卡是否统一。"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT_MD = BASE / "04-processing" / "reports" / "place-polity-audit-2026-11-27.md"
OUT_JSON = BASE / "04-processing" / "reports" / "place-polity-audit-2026-11-27.json"


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) if match else {}


def placeholder(card: dict) -> bool:
    return bool(re.search(r"ch\d{2}-|20\d{2}-[a-z]", card["title"])) or bool(re.search(r"ch\d{2}-|20\d{2}-[a-z]", str(card["en"])))


def base_name(card: dict) -> str:
    title = re.sub(r"（.*?）", "", card["title"])
    title = re.sub(r"(地区|政体|区域)$", "", title).strip()
    return title


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    cards = []
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm = load(path)
        if fm.get("type") not in {"place", "polity"}:
            continue
        cards.append({
            "slug": path.stem, "type": fm.get("type"), "title": fm.get("title", ""),
            "en": fm.get("name_en", ""), "dis": fm.get("disambiguation", ""),
            "sources": len(fm.get("sources") or []), "relations": len(fm.get("relations") or []),
        })
    groups = defaultdict(list)
    for card in cards:
        if base_name(card):
            groups[base_name(card)].append(card)

    rows = []
    for name, items in sorted(groups.items()):
        places = [x for x in items if x["type"] == "place"]
        polities = [x for x in items if x["type"] == "polity"]
        if not places or not polities:
            continue
        proper_place = [x for x in places if not placeholder(x)]
        proper_polity = [x for x in polities if not placeholder(x)]
        region = any("地区" in x["title"] or "region" in str(x["en"]).lower() for x in places)
        polity_distinct = bool(proper_place and proper_polity and base_name(proper_polity[0]) != base_name(proper_place[0]))
        if proper_place and proper_polity and (region or polity_distinct):
            status = "已修正"
        elif proper_polity and not proper_place:
            status = "可安全地区化"
        elif not proper_polity and proper_place:
            status = "polity 待提升"
        elif len(places) > 1:
            status = "place 重复待合并"
        elif len(polities) > 1:
            status = "多 polity 待裁决"
        else:
            status = "待人工裁决"
        rows.append({
            "name": name, "status": status,
            "places": places, "polities": polities,
            "proper_place": bool(proper_place), "proper_polity": bool(proper_polity),
            "region": region,
        })

    summary = Counter(r["status"] for r in rows)
    lines = [
        "# place/polity 主卡审计", "",
        "> 日期：2026-11-27",
        "> 口径：同一地名应有一个 polity 主卡（国家/政体）与一个 place 地区卡（地理区域）。",
        "> 只读审计；不批量合并，不猜历史政体。", "",
        "## 摘要", "",
        f"- place/polity 同名组：**{len(rows)}**",
    ]
    for status, count in summary.most_common():
        lines.append(f"- {status}：**{count}**")
    lines += ["", "## 分组", "", "| 组名 | place 卡 | polity 卡 | 规范 place | 规范 polity | 已有地区卡 | 建议 |", "|---|---:|---:|---|---|---|---|"]
    for row in rows:
        lines.append(f"| {row['name']} | {len(row['places'])} | {len(row['polities'])} | {'是' if row['proper_place'] else '否'} | {'是' if row['proper_polity'] else '否'} | {'是' if row['region'] else '否'} | {row['status']} |")
    lines += ["", "## 重点", ""]
    for row in rows:
        if row["status"] in {"已修正", "可安全地区化"}:
            continue
        place_slugs = " / ".join(x["slug"] for x in row["places"])
        polity_slugs = " / ".join(x["slug"] for x in row["polities"])
        lines.append(f"- **{row['name']}**（{row['status']}）：place `{place_slugs}`；polity `{polity_slugs}`")
    lines += ["", "## 说明", "", "- “polity 待提升”表示只有占位 polity 卡，需人工决定提升哪一张或新建。", "- “place 重复待合并”表示同一地名有多张 place 卡，先列清单，不自动合并。", "- 安全修正仅限已有规范 polity、place 为占位卡的组。", ""]
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    OUT_JSON.write_text(json.dumps({"summary": summary, "groups": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"groups": len(rows), "summary": summary}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
