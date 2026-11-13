#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""37 章 fragments：新增 8 个边界提升类章节，并迁移明确属于新类型的表行。

用法：
  python3 -I reclassify_chapters.py --dry-run
  python3 -I reclassify_chapters.py --apply
"""
import csv
import glob
import os
import re
import sys

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
FRAG = os.path.join(os.path.dirname(BASE), "00-分析/.fragments")
WP = os.path.join(BASE, "06-runtime/automation/chapter-17-reclass")

NEW_SECTIONS = [
    ("十四", "carrier", "载体", ["标准名", "sub_type", "原文依据"]),
    ("十五", "device", "装置", ["标准名", "sub_type", "原文依据"]),
    ("十六", "period", "时期", ["标准名", "sub_type", "时间/说明"]),
    ("十七", "movement", "运动/风格/学派", ["标准名", "sub_type", "原文依据"]),
    ("十八", "genre", "体裁", ["标准名", "sub_type", "说明"]),
    ("十九", "symbol", "符号/品牌", ["标准名", "sub_type", "原文依据"]),
    ("二十", "series", "系列", ["标准名", "sub_type", "说明"]),
    ("二十一", "infrastructure", "基础设施", ["标准名", "sub_type", "原文依据"]),
]

MOVES = {
    # carrier
    "莎草纸卷轴": ("carrier", "scroll"), "泥板文书": ("carrier", "tablet"),
    "甲骨文片": ("carrier", "oracle_bone"), "维吉尔抄本": ("carrier", "manuscript"),
    "手抄本": ("carrier", "manuscript"), "石碑": ("carrier", "inscription_stone"),
    # device
    "陶轮": ("device", "machine"), "犁": ("device", "tool"), "印刷机": ("device", "machine"),
    "汽转球": ("device", "machine"), "马克 I 坦克": ("device", "weapon"),
    "维克斯机枪": ("device", "weapon"), "福克 E1": ("device", "aircraft"),
    "DH4": ("device", "aircraft"),
    # period
    "青铜时代": ("period", "age"), "铁器时代": ("period", "age"),
    "新石器时代": ("period", "era"), "魏玛时期": ("period", "interwar"),
    "战间期": ("period", "interwar"), "工业革命": ("period", "era"),
    "博览会时代": ("period", "era"), "明治时代": ("period", "era"),
    "江户时代": ("period", "era"),
    # movement
    "新艺术运动": ("movement", "design_movement"), "风格派": ("movement", "design_movement"),
    "构成主义": ("movement", "design_movement"), "现代主义": ("movement", "design_movement"),
    "达达主义": ("movement", "design_movement"), "工艺美术运动": ("movement", "design_movement"),
    "未来主义": ("movement", "design_movement"), "超现实主义": ("movement", "design_movement"),
    "维也纳分离派": ("movement", "school_of_thought"), "青年风格": ("movement", "style"),
    "功能主义": ("movement", "style"), "流线型": ("movement", "style"),
    # genre
    "期刊": ("genre", "periodical"), "报纸": ("genre", "newspaper"),
    "宣言": ("genre", "manifesto"), "目录": ("genre", "catalogue"),
    "教材": ("genre", "textbook"), "图录": ("genre", "exhibition_catalogue"),
    # symbol
    "锤子与镰刀标志": ("symbol", "logo"), "卐字": ("symbol", "symbol"),
    "虎标万金油": ("symbol", "brand"), "跃虎商标": ("symbol", "logo"),
    "桂格麦片男子": ("symbol", "mascot"),
    # series
    "世界博览会": ("series", "exhibition_series"), "米兰三年展": ("series", "exhibition_series"),
    "沙龙展": ("series", "exhibition_series"),
    # infrastructure
    "加拿大太平洋线": ("infrastructure", "transport"), "伦敦地铁线路": ("infrastructure", "transport"),
    "铁路线": ("infrastructure", "transport"), "车站": ("infrastructure", "transport"),
    "电网": ("infrastructure", "utility"), "运河": ("infrastructure", "transport"),
}


def sections(lines):
    out = []
    cur = ("preamble", [])
    for l in lines:
        if l.startswith("### "):
            out.append(cur)
            cur = (l[4:].strip(), [])
        else:
            cur[1].append(l)
    out.append(cur)
    return out


def is_table_row(l):
    s = l.strip()
    return s.startswith("|") and not set(s) <= set("|-: ")


def split_cells(l):
    return [c.strip() for c in l.strip().strip("|").split("|")]


def join_row(cells):
    return "| " + " | ".join(cells) + " |"


def find_moves(lines):
    """返回 [(section, row_index, name, new_type, sub_type, evidence)]。"""
    secs = sections(lines)
    found = []
    for si, (heading, body) in enumerate(secs):
        if not heading:
            continue
        # 只从实体表迁移：work / publication / term；排除“不能算”“风险”“不属于”“跨章复用”
        if not (heading.startswith("四、work") or heading.startswith("五、publication") or heading.startswith("六、term")):
            continue
        in_table = False
        seen_table = False
        for ri, l in enumerate(body):
            if not is_table_row(l):
                s = l.strip()
                if s.startswith("|") and set(s) <= set("|-: "):
                    continue
                if in_table:
                    # 第一张表结束；不再扫描“不能算 X”等后续表
                    break
                continue
            if not in_table:
                if seen_table:
                    break
                in_table = True
                seen_table = True
            cells = split_cells(l)
            if len(cells) < 2:
                continue
            # 第一列精确匹配
            if cells[0] in MOVES:
                nt, ns = MOVES[cells[0]]
                ev = ("term 组表：" + cells[0]) if heading.startswith("六、term") else cells[-1]
                found.append((heading, ri, cells[0], nt, ns, ev))
                continue
            # term 组表：第二列可能含多个术语
            if len(cells) >= 3:
                parts = [p.strip() for p in re.split(r"[、，,/]", cells[1]) if p.strip()]
                for p in parts:
                    if p in MOVES:
                        nt, ns = MOVES[p]
                        ev = ("term 组表：" + cells[0]) if heading.startswith("六、term") else cells[-1]
                        found.append((heading, ri, p, nt, ns, ev))
    return found


def remove_from_body(body, moves):
    """从 section body 删除/裁剪 moves；返回新 body。"""
    out = []
    for ri, l in enumerate(body):
        rm = [m for m in moves if m[1] == ri]
        if not rm:
            out.append(l); continue
        cells = split_cells(l)
        # 第一列精确匹配：整行删
        if cells and cells[0] == rm[0][2]:
            continue
        # term 合并单元格：删词
        if len(cells) >= 3:
            parts = [p.strip() for p in re.split(r"[、，,/]", cells[1]) if p.strip()]
            for m in rm:
                if m[2] in parts:
                    parts.remove(m[2])
            if parts:
                cells[1] = "、".join(parts)
                out.append(join_row(cells))
            continue
        out.append(l)
    return out


def ensure_sections(lines, chapter_moves):
    text = "\n".join(lines)
    if "### 十四、carrier" in text:
        return lines
    # 在末尾追加 8 节
    by_type = {}
    for (heading, ri, name, nt, ns, ev) in chapter_moves:
        by_type.setdefault(nt, []).append((name, ns, ev))
    out = lines[:]
    if out and out[-1].strip():
        out.append("")
    for num, typ, label, cols in NEW_SECTIONS:
        out.append(f"### {num}、{typ}（{label}）")
        out.append("")
        items = by_type.get(typ, [])
        if not items:
            out.append(f"0 条（本章未出现明确属于 {typ} 的实体）。")
            out.append("")
            continue
        out.append("| " + " | ".join(cols) + " |")
        out.append("|" + "---|" * len(cols))
        for name, sub, ev in items:
            out.append(f"| {name} | {sub} | {ev or '原文依据待补'} |")
        out.append("")
    return out


def main():
    apply = "--apply" in sys.argv
    os.makedirs(WP, exist_ok=True)
    files = sorted(glob.glob(os.path.join(FRAG, "第*章*.md")))
    rows = []
    for p in files:
        lines = open(p, encoding="utf-8").read().splitlines()
        moves = find_moves(lines)
        for (heading, ri, name, nt, ns, ev) in moves:
            rows.append({"chapter": os.path.basename(p), "section": heading, "name": name,
                         "new_type": nt, "new_sub_type": ns, "evidence": ev})
        if apply:
            # 先删旧行，再追加新节
            secs = sections(lines)
            new_lines = []
            for heading, body in secs:
                body = remove_from_body(body, moves)
                if heading != "preamble":
                    new_lines.append("### " + heading)
                new_lines.extend(body)
            out = ensure_sections(new_lines, moves)
            open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")
    ledger = os.path.join(WP, "ledger.csv")
    with open(ledger, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["chapter", "section", "name", "new_type", "new_sub_type", "evidence"])
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print("candidates", len(rows), Counter(r["new_type"] for r in rows))
    print("chapters", len(files), "ledger", ledger)
    if not apply:
        print("dry-run")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
