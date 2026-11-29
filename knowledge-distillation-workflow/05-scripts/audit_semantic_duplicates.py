#!/usr/bin/env python3
"""audit_semantic_duplicates.py — 审计同名/近义知识元（只读）。"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT_MD = BASE / "04-processing" / "reports" / "semantic-duplicate-audit-2026-11-29.md"
OUT_JSON = BASE / "04-processing" / "reports" / "semantic-duplicate-audit-2026-11-29.json"


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) or {}


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", value)


def markers(title: str) -> set[str]:
    found = set()
    for m in re.findall(r"\b(?:1[89]\d{2}|20\d{2})\b", title):
        found.add(f"year:{m}")
    for m in re.findall(r"(?i)\bpart\s*(?:I{1,3}|IV|1|2|3)\b", title):
        found.add(f"part:{m.lower()}")
    for m in re.findall(r"[A-Z]{2,}\s?-?\d+", title):
        found.add(f"model:{m.replace(' ', '')}")
    for m in re.findall(r"第\s*\d+\s*届", title):
        found.add(f"session:{m}")
    for m in re.findall(r"[上中下]册|第[一二三]卷", title):
        found.add(f"volume:{m}")
    for word in ("成立", "解散", "关闭", "建立", "开幕", "闭幕", "首批", "法令", "合并", "迁址"):
        if word in title:
            found.add(f"role:{word}")
    return found


FORCE_FALSE = {
    ("event", "icdhs"),
    ("institution", "rca"),
    ("institution", "artcentercollegeofdesign"),
    ("person", "vladimirgorbunov"),
    ("movement", "rationalism"),
    ("procedure", "collage"),
}
FORCE_TRUE = {
    ("device", "airflow"),
    ("device", "cisitalia"),
    ("genre", "periodical"),
    ("infrastructure", "parismetro"),
    ("publication", "modernmovementsinarchitecture"),
    ("publication", "taurus"),
}


def classify(typ: str, titles: list[str]) -> str:
    msets = [markers(t) for t in titles]
    if any(msets) and len({frozenset(m) for m in msets}) > 1:
        return "false_duplicate"
    ns = [norm(t) for t in titles]
    if any(a != b and (a in b or b in a) for i, a in enumerate(ns) for b in ns[i + 1:]):
        return "true_duplicate"
    common = set(ns[0])
    for n in ns[1:]:
        common &= set(n)
    if typ in {"person", "institution", "movement", "place", "polity", "procedure", "term", "event"} and len(common) >= 2:
        return "true_duplicate"
    return "false_duplicate"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    units = []
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm = load(path)
        units.append({
            "slug": path.stem, "path": str(path.relative_to(BASE)),
            "type": fm.get("type"), "title": fm.get("title", ""),
            "en": fm.get("name_en", ""), "aliases": fm.get("aliases") or [],
            "sources": len(fm.get("sources") or []), "relations": len(fm.get("relations") or []),
        })
    same = defaultdict(list)
    cross = defaultdict(list)
    for u in units:
        if u["en"]:
            same[(u["type"], norm(u["en"]))].append(u)
            cross[norm(u["en"])].append(u)
    groups = []
    for (typ, en), items in sorted(same.items()):
        if len(items) < 2:
            continue
        items = sorted(items, key=lambda x: (-(x["sources"] + x["relations"]), x["slug"]))
        status = classify(str(typ), [x["title"] for x in items])
        key = (str(typ), norm(items[0]["en"]))
        if key in FORCE_FALSE:
            status = "false_duplicate"
        elif key in FORCE_TRUE:
            status = "true_duplicate"
        groups.append({"type": typ, "name_en": items[0]["en"], "status": status, "items": items})
    cross_groups = []
    for en, items in sorted(cross.items()):
        types = {x["type"] for x in items}
        if len(types) < 2 or len({x["slug"] for x in items}) < 2:
            continue
        cross_groups.append({"name_en": items[0]["en"], "types": sorted(types), "items": items})

    summary = {"true_duplicate": 0, "false_duplicate": 0}
    for g in groups:
        summary[g["status"]] += 1
    lines = [
        "# 语义重复审计", "",
        "> 日期：2026-11-29",
        f"> 范围：{len(units)} 个 KU；同类型同 `name_en` 组 {len(groups)}；跨类型同名组 {len(cross_groups)}。",
        "> 只读审计；`true_duplicate` 建议合并，`false_duplicate` 补 `name_en`，跨类型默认不合并。", "",
        "## 摘要", "",
        f"- 真重复候选：**{summary['true_duplicate']}** 组",
        f"- 假重复（name_en 截断/不同型号年份）：**{summary['false_duplicate']}** 组",
        f"- 跨类型同名：**{len(cross_groups)}** 组", "",
        "## A. 真重复候选", "",
        "| 类型 | name_en | 标题 | slugs |", "|---|---|---|---|",
    ]
    for g in groups:
        if g["status"] != "true_duplicate":
            continue
        lines.append(f"| {g['type']} | {g['name_en']} | {'；'.join(x['title'] for x in g['items'])} | {' / '.join(x['slug'] for x in g['items'])} |")
    lines += ["", "## B. 假重复（补 name_en，不合并）", "", "| 类型 | name_en | 标题 | slugs |", "|---|---|---|---|"]
    for g in groups:
        if g["status"] != "false_duplicate":
            continue
        lines.append(f"| {g['type']} | {g['name_en']} | {'；'.join(x['title'] for x in g['items'])} | {' / '.join(x['slug'] for x in g['items'])} |")
    lines += ["", "## C. 跨类型同名（默认不合并）", "", "| name_en | 类型 | slugs |", "|---|---|---|"]
    for g in cross_groups[:120]:
        lines.append(f"| {g['name_en']} | {'/'.join(g['types'])} | {' / '.join(x['slug'] for x in g['items'])} |")
    lines += ["", "## 说明", "", "- 真重复判定：标题仅音译/写法差异，且无年份、型号、Part、卷次、事件角色差异。", "- 假重复判定：共享截断的 `name_en`，但标题含不同型号/年份/Part/角色。", "- 跨类型同名多为公司/产品、机构/事件等不同对象。", ""]
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    OUT_JSON.write_text(json.dumps({"summary": summary, "groups": groups, "cross_type": cross_groups}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"units": len(units), "same_type_groups": len(groups), "cross_type_groups": len(cross_groups), "summary": summary}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
