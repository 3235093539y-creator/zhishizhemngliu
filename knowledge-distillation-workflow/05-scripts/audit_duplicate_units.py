#!/usr/bin/env python3
"""audit_duplicate_units.py — 同义/同名知识元重复审计（只读）。"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT_MD = BASE / "04-processing" / "reports" / "duplicate-audit-2026-11-26.md"
OUT_JSON = BASE / "04-processing" / "reports" / "duplicate-audit-2026-11-26.json"

TYPES = {"person","institution","place","polity","work","publication","term","procedure","event","carrier","device","period","movement","genre","symbol","series","infrastructure"}
TRUNCATED = {"dc","la","mig","mxy","scr","tb","ki","sm","me","gaz","rea","lm","hp","ac","fran","term","design","culture","the","late"}

# 人工确认的同类型同义组
A_GROUPS = [
    ["du-pont", "dupont"],
    ["icdhds", "international-committee-for-design-history-and-design-studies"],
    ["frederick-taylor", "frederick-winslow-taylor"],
    ["alison-clarke", "alison-j-clarke"],
    ["ferdinand-braudel", "fernand-braudel"],
    ["herbert-a-simon", "herbert-simon"],
    ["j-christopher-jones", "jones"],
    ["jeffrey-l-meikle", "meikle"],
    ["john-a-walker", "walker"],
    ["philip-b-meggs", "philip-meggs"],
    ["bruno-mathsson", "bruno-matthson"],
    ["buckminster-fuller", "r-buckminster-fuller"],
    ["charles-coiner", "charles-t-coiner"],
    ["cyrus-mccormick-jr", "cyrus-mccormick"],
    ["kawai-kanjir", "kawai-kanjiro"],
    ["beaverbrook", "lord-beaverbrook"],
    ["designerly-ways-of-knowing", "designerly-ways-of-knowing-2"],
    ["sustainable-design", "sustainable-design-2"],
    ["culture-concept", "culture"],
    ["system-of-objects", "system-of-objects-2"],
]

# 跨类型同指：genre/term、movement/term
B_GROUPS = [
    (["corporate-literature-2", "corporate-literature"], "genre", "术语概念，宜保留 genre 或统一为 term"),
    (["magazine-2", "magazine"], "genre", "体裁 vs 术语，宜保留 genre"),
    (["newspaper-2", "newspaper"], "genre", "体裁 vs 术语，宜保留 genre"),
    (["cultural-studies-3", "cultural-studies-2"], "movement", "学派/思潮，宜保留 movement"),
    (["marxism-2", "marxism"], "movement", "思潮，宜保留 movement"),
    (["post-structuralism", "poststructuralism"], "movement", "同一思潮，movement 与 term 各一条"),
]

# 同名但不同对象：明确不合并
C_GROUPS = [
    (["asme", "asme-2"], "机构 vs 1992 年会议"),
    (["audac", "audac-2"], "机构 vs 第一次展览"),
    (["dmwd", "dmwd-2"], "机构 vs 成立事件"),
    (["icdhs", "icdhs-2", "icdhs-3"], "会议系列 vs 单届会议"),
    (["dtrs", "dtrs-2"], "不同年份的两届会议"),
    (["vkhutemas", "vkhutemas-2", "vkhutemas-3"], "机构 vs 建立/关闭事件"),
    (["osrd", "osrd-2"], "机构 vs 成立事件"),
    (["ndrc", "ndrc-2"], "机构 vs 成立事件"),
    (["svomas", "svomas-2"], "机构 vs 成立事件"),
    (["wpa", "wpa-2"], "机构 vs 失去支持事件"),
    (["mit", "mit-2"], "大学 vs 1999 年会议"),
    (["ais", "ais-2"], "机构 vs 成立事件"),
    (["design-history-workshop-japan", "design-history-workshop-japan-2"], "机构 vs 成立事件"),
    (["conde-nast", "conde-nast-2"], "人物 vs 出版集团"),
    (["henry-kaiser", "henry-kaiser-2"], "人物 vs 工程公司"),
    (["bauhaus-light", "bauhaus-light-2"], "灯具 vs 专著"),
    (["eames-lounge-chair", "eames-lounge-chair-2"], "椅子 vs 专著"),
    (["tupperware", "tupperware-2"], "品牌/符号 vs 专著"),
    (["design-science", "design-science-2"], "出版物 vs 概念"),
    (["design-studies", "design-studies-2"], "期刊 vs 系列论文"),
    (["state-of-design-history", "state-of-design-history-2"], "Part I vs Part II"),
    (["rethinking-design-thinking", "rethinking-design-thinking-2"], "Part I vs Part II"),
    (["petroski", "petroski-2"], "1992 vs 2006 两部专著"),
    (["a-c", "a-c-2"], "1984 vs 1986 两篇论文"),
    (["dc", "dc-2"], "DC-2 vs DC-3 两种机型"),
    (["scr", "scr-2", "scr-3", "scr-4", "scr-5"], "SCR-300/536/584/625/720 不同设备"),
    (["mig", "mig-2"], "MIG-1 vs MIG-3"),
    (["la", "la-2"], "La-5 vs La-7"),
    (["tb", "tb-2"], "TB-1 vs TB-3"),
    (["ki", "ki-2"], "Ki-45 vs Ki-48"),
    (["sm", "sm-2"], "SM79 vs SM93"),
    (["modernism", "modernisme"], "现代主义 vs 加泰罗尼亚 Modernisme"),
    (["fran-2", "fran-3"], "两个不同 Francis，需人工核对"),
    (["late", "late-2"], "19 世纪末 vs 1980 年代末"),
]


def load_units():
    units = {}
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---", text, re.S)
        fm = yaml.safe_load(m.group(1)) if m else {}
        units[path.stem] = {
            "slug": path.stem,
            "type": fm.get("type"),
            "title": fm.get("title") or "",
            "name_en": fm.get("name_en") or "",
            "aliases": fm.get("aliases") or [],
            "path": path.relative_to(UNITS).as_posix(),
        }
    return units


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\ ]", "", value)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-path", default=str(BASE))
    args = parser.parse_args()
    base = Path(args.base_path).resolve()
    units = load_units()

    def group(slugs, reason, tier, action):
        items = [units[s] for s in slugs if s in units]
        if len(items) < 2:
            return None
        return {"tier": tier, "reason": reason, "action": action, "items": items}

    groups = []
    for slugs in A_GROUPS:
        g = group(slugs, "人工白名单：同类型同义实体", "A", "建议合并")
        if g:
            groups.append(g)
    for slugs, main_type, reason in B_GROUPS:
        g = group(slugs, reason, "B", f"建议合并为 {main_type}")
        if g:
            groups.append(g)
    for slugs, reason in C_GROUPS:
        g = group(slugs, reason, "C", "保留区分")
        if g:
            groups.append(g)

    # D: 截断 name_en 的组
    by_en = defaultdict(list)
    for u in units.values():
        if u["name_en"]:
            by_en[norm(u["name_en"])].append(u)
    for key, items in sorted(by_en.items()):
        if len(items) > 1 and (len(key) <= 4 or key in TRUNCATED):
            groups.append({"tier": "D", "reason": f"name_en 截断/过短：{items[0]['name_en']}", "action": "修正 name_en，不合并", "items": items})

    summary = {t: sum(1 for g in groups if g["tier"] == t) for t in "ABCD"}
    lines = [
        "# 知识元同义重复审计",
        "",
        "> 日期：2026-11-26",
        f"> 范围：`03-knowledge/units/` 共 {len(units)} 个 KU；本报告只读，不修改知识库。",
        "",
        "## 摘要",
        "",
        "| 级别 | 含义 | 组数 |",
        "|---|---|---:|",
        f"| A | 同类型同义实体，建议合并 | {summary['A']} |",
        f"| B | 跨类型同指，建议合并到主类型 | {summary['B']} |",
        f"| C | 同名但不同对象，保留区分 | {summary['C']} |",
        f"| D | `name_en` 截断/过短导致的假重复，修正字段 | {summary['D']} |",
        "",
        "## A 级 · 建议合并（同类型）",
        "",
        "| 名称 | 类型 | slugs | 建议 |",
        "|---|---|---|---|",
    ]
    for g in groups:
        if g["tier"] != "A":
            continue
        items = g["items"]
        lines.append(f"| {items[0]['title']} | {items[0]['type']} | {' / '.join(x['slug'] for x in items)} | {g['action']} |")
    lines += ["", "## B 级 · 跨类型同指（建议合并到主类型）", "", "| 名称 | 类型 | slugs | 建议 |", "|---|---|---|---|"]
    for g in groups:
        if g["tier"] != "B":
            continue
        items = g["items"]
        lines.append(f"| {items[0]['title']} | {'/'.join(sorted({str(x['type']) for x in items}))} | {' / '.join(x['slug'] for x in items)} | {g['action']} |")
    lines += ["", "## C 级 · 同名但不同对象（保留区分）", "", "| 名称 | 类型 | slugs | 理由 |", "|---|---|---|---|"]
    for g in groups:
        if g["tier"] != "C":
            continue
        items = g["items"]
        lines.append(f"| {items[0]['title']} | {'/'.join(sorted({str(x['type']) for x in items}))} | {' / '.join(x['slug'] for x in items)} | {g['reason']} |")
    lines += ["", "## D 级 · `name_en` 字段问题（修正，不合并）", "", "| name_en | 类型 | slugs | 建议 |", "|---|---|---|---|"]
    for g in groups:
        if g["tier"] != "D":
            continue
        items = g["items"]
        lines.append(f"| {items[0]['name_en']} | {'/'.join(sorted({str(x['type']) for x in items}))} | {' / '.join(x['slug'] for x in items)} | 补全 name_en |")
    lines += [
        "",
        "## 结论",
        "",
        f"- A 级 {summary['A']} 组、B 级 {summary['B']} 组为建议合并项，共 {summary['A']+summary['B']} 组。",
        f"- C 级 {summary['C']} 组为同名但不同对象，不应合并；若强行合并会造成实体混淆。",
        f"- D 级 {summary['D']} 组是 `name_en` 截断/缩写造成的假重复，先修字段。",
        "- 本轮只审计，不删除/合并任何 KU；合并批次需另行确认。",
        "",
    ]
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    OUT_JSON.write_text(json.dumps({"summary": summary, "groups": groups}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("written", OUT_MD, "groups", summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
