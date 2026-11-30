#!/usr/bin/env python3
"""merge_new_papers_classification.py — 合并 6 篇新论文 17 类分类 section。"""
from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SECTIONS = BASE / "06-runtime" / "checkpoints" / "new-papers-classification"
REPORTS = BASE / "04-processing" / "reports"
TYPES = [
    "person", "institution", "place", "polity", "work", "publication", "term",
    "procedure", "event", "carrier", "device", "period", "movement", "genre",
    "symbol", "series", "infrastructure",
]
CHAPTER_RE = re.compile(r"^##\s+第\s*([0-9一二三四五六七八九十百]+)\s*篇\s*(.*)$")
TYPE_RE = re.compile(r"^###\s+(?:\d+\.\s*|[一二三四五六七八九十]+、\s*)?([a-z_]+)(?:\s|（|$)")
FILES = [f"{i:02d}.md" for i in range(1, 7)]


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", value)


def parse(paths: list[Path]) -> list[dict]:
    chapters = []
    for path in paths:
        current = None
        current_type = None
        for line in path.read_text(encoding="utf-8").splitlines():
            m = CHAPTER_RE.match(line)
            if m:
                current = {"local": m.group(1), "title": m.group(2).strip(), "rows": [], "notes": []}
                chapters.append(current)
                current_type = None
                continue
            if line.startswith("> ") and current is not None:
                current["notes"].append(line[2:].strip())
                continue
            m = TYPE_RE.match(line)
            if m and m.group(1) in TYPES:
                current_type = m.group(1)
                continue
            if line.startswith("### "):
                current_type = None
                continue
            if current is None or current_type is None or not line.startswith("|"):
                continue
            if re.match(r"^\|\s*-", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != 6 or cells[0] in ("标准名", "名称", "—"):
                continue
            current["rows"].append({"type": current_type, "cells": cells})
    return chapters


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    paths = [SECTIONS / name for name in FILES if (SECTIONS / name).exists()]
    chapters = parse(paths)
    errors = []
    for index, chapter in enumerate(chapters, start=1):
        for row in chapter["rows"]:
            if row["type"] not in TYPES:
                errors.append(f"篇 {index} 非法类型 {row['type']}")
            if not row["cells"][0]:
                errors.append(f"篇 {index} 空标准名")
            if not row["cells"][4].startswith("正文 L"):
                errors.append(f"篇 {index} 来源格式错误 {row['cells'][4]!r}")
    if errors:
        print("VALIDATION ERRORS")
        for e in errors[:50]:
            print(" -", e)
        return 1
    if args.check:
        print(f"papers={len(chapters)} rows={sum(len(c['rows']) for c in chapters)}")
        print("by_type", Counter(r["type"] for c in chapters for r in c["rows"]))
        return 0

    counts = {i: Counter(r["type"] for r in c["rows"]) for i, c in enumerate(chapters, start=1)}
    totals = Counter()
    for c in counts.values():
        totals.update(c)
    lines = [
        "# 六篇设计史文献：十七类知识元分类", "",
        "> 对象：6 篇台湾设计史/设计研究文献（2019 包豪斯视觉、2021 包豪斯工艺、1997 设计史再思考、2020 Open Arts Journal 专辑、2006 设计风格成因、2016 设计文化）。",
        "> 规则依据：`01-rules/00-十七类知识元细分通用规则.md` v1.3。",
        "> **边界声明**：本文件是候选分类清单，不是已建 KU、不是 claim、不是 verified。", "",
        "## 总览", "",
        "| 篇 | 标题 | " + " | ".join(TYPES) + " | 合计 |",
        "|---|---|" + "---:|" * len(TYPES) + "---:|",
    ]
    for index, chapter in enumerate(chapters, start=1):
        c = counts[index]
        lines.append(f"| {index} | {chapter['title']} | " + " | ".join(str(c.get(t, 0)) for t in TYPES) + f" | {sum(c.values())} |")
    lines.append("| **合计** | | " + " | ".join(str(totals.get(t, 0)) for t in TYPES) + f" | {sum(totals.values())} |")
    lines += ["", "## 分篇分类", ""]
    for index, chapter in enumerate(chapters, start=1):
        lines += [f"## 第 {index} 篇 {chapter['title']}", ""]
        for note in chapter["notes"]:
            lines.append(f"> {note}")
        if chapter["notes"]:
            lines.append("")
        by_type = defaultdict(list)
        for row in chapter["rows"]:
            by_type[row["type"]].append(row)
        for i, t in enumerate(TYPES, start=1):
            lines += [f"### {i}. {t}", "", "| 标准名 | 原文别名/英文 | 身份/说明 | 判定 | 来源 | 备注 |", "|---|---|---|---|---|---|"]
            for row in by_type.get(t, []):
                lines.append("| " + " | ".join(row["cells"]) + " |")
            lines.append("")
        c = counts[index]
        lines += ["**本篇计数**：" + "；".join(f"{t} {c.get(t, 0)}" for t in TYPES if c.get(t, 0)) + f"；合计 {sum(c.values())}。", ""]
    (REPORTS / "10-六篇设计史文献-十七类知识元分类.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    index_map = defaultdict(lambda: {"types": set(), "where": set(), "display": ""})
    for index, chapter in enumerate(chapters, start=1):
        for row in chapter["rows"]:
            key = norm(row["cells"][0])
            if not key:
                continue
            index_map[key]["display"] = index_map[key]["display"] or row["cells"][0]
            index_map[key]["types"].add(row["type"])
            index_map[key]["where"].add(index)
    idx_lines = ["# 六篇设计史文献：跨篇索引", "", "> 只列名称/类型/出现篇目，不做同指裁决。", "", "| 名称 | 类型 | 出现篇 | 备注 |", "|---|---|---|---|"]
    for key, item in sorted(index_map.items()):
        if len(item["where"]) < 2:
            continue
        idx_lines.append(f"| {item['display']} | {'/'.join(sorted(item['types']))} | {'、'.join(str(x) for x in sorted(item['where']))} | 跨篇同名 |")
    (REPORTS / "11-六篇设计史文献-跨篇索引.md").write_text("\n".join(idx_lines) + "\n", encoding="utf-8")
    print(f"papers={len(chapters)} rows={sum(len(c['rows']) for c in chapters)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
