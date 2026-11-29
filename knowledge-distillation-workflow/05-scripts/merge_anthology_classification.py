#!/usr/bin/env python3
"""merge_anthology_classification.py — 合并《外国设计艺术经典论著选读》分类 section。"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SECTIONS = BASE / "06-runtime" / "checkpoints" / "foreign-design-classics-classification"
REPORTS = BASE / "04-processing" / "reports"
TYPES = [
    "person", "institution", "place", "polity", "work", "publication", "term",
    "procedure", "event", "carrier", "device", "period", "movement", "genre",
    "symbol", "series", "infrastructure",
]
CHAPTER_RE = re.compile(r"^##\s+第\s*([0-9一二三四五六七八九十百]+)\s*篇\s*(.*)$")
TYPE_RE = re.compile(r"^###\s+(?:\d+\.\s*|[一二三四五六七八九十]+、\s*)?([a-z_]+)(?:\s|（|$)")
FILES = [
    ("vol1-part1.md", "上册"),
    ("vol1-part2.md", "上册"),
    ("vol2-part1.md", "下册"),
    ("vol2-part2.md", "下册"),
]


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", value)


def parse(paths: list[tuple[Path, str]]) -> list[dict]:
    chapters = []
    for file_index, (path, volume) in enumerate(paths):
        current = None
        current_type = None
        first = True
        for line in path.read_text(encoding="utf-8").splitlines():
            m = CHAPTER_RE.match(line)
            if m:
                current = {
                    "local": m.group(1), "title": m.group(2).strip(), "volume": volume,
                    "rows": [], "notes": [], "file_index": file_index, "first_in_file": first,
                    "part": path.stem,
                }
                chapters.append(current)
                current_type = None
                first = False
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
    paths = [(SECTIONS / name, volume) for name, volume in FILES if (SECTIONS / name).exists()]
    chapters = parse(paths)
    # 合并跨 part 的续篇：同一篇在上一 part 末尾截断、下一 part 开头续排
    def title_key(value: str) -> str:
        value = re.sub(r"（本 part 截断.*?）", "", value)
        return re.sub(r"[^\w一-鿿]+", "", value).lower()
    combined = []
    for chapter in chapters:
        if (chapter["first_in_file"] and combined
                and combined[-1]["file_index"] == chapter["file_index"] - 1
                and title_key(combined[-1]["title"]) == title_key(chapter["title"])):
            combined[-1]["rows"].extend(chapter["rows"])
            combined[-1]["notes"].append("本 part 与前一部分为同一篇，已合并。")
            continue
        combined.append(chapter)
    chapters = combined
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
        print(f"volumes={len(paths)} essays={len(chapters)} rows={sum(len(c['rows']) for c in chapters)}")
        print("by_type", Counter(r["type"] for c in chapters for r in c["rows"]))
        return 0

    counts = {i: Counter(r["type"] for r in c["rows"]) for i, c in enumerate(chapters, start=1)}
    totals = Counter()
    for c in counts.values():
        totals.update(c)
    lines = [
        "# 外国设计艺术经典论著选读：十七类知识元分类", "",
        "> 对象：李砚祖编著《外国设计艺术经典论著选读》上册、下册，清华大学出版社，2006。",
        "> 规则依据：`01-rules/00-十七类知识元细分通用规则.md` v1.3（17 类）。",
        "> **边界声明**：本文件是候选分类清单，不是已建 KU、不是 claim、不是 verified；不替代原文复读与外部核验。",
        "> 篇目按 part 文件与目录识别；part 截断处在篇下注明。", "",
        "## 总览", "",
        "| 篇 | 卷 | 标题 | " + " | ".join(TYPES) + " | 合计 |",
        "|---|---|---|" + "---:|" * len(TYPES) + "---:|",
    ]
    for index, chapter in enumerate(chapters, start=1):
        c = counts[index]
        lines.append(f"| {index} | {chapter['volume']} | {chapter['title']} | " + " | ".join(str(c.get(t, 0)) for t in TYPES) + f" | {sum(c.values())} |")
    lines.append("| **合计** | | | " + " | ".join(str(totals.get(t, 0)) for t in TYPES) + f" | {sum(totals.values())} |")
    lines += ["", "## 分篇分类", ""]
    for index, chapter in enumerate(chapters, start=1):
        lines += [f"## 第 {index} 篇 {chapter['title']}", f"> 卷：{chapter['volume']}", f"> 部分：{chapter['part']}", ""]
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
    (REPORTS / "08-外国设计艺术经典论著选读-十七类知识元分类.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    index_map = defaultdict(lambda: {"types": set(), "where": set(), "display": ""})
    for index, chapter in enumerate(chapters, start=1):
        for row in chapter["rows"]:
            key = norm(row["cells"][0])
            if not key:
                continue
            index_map[key]["display"] = index_map[key]["display"] or row["cells"][0]
            index_map[key]["types"].add(row["type"])
            index_map[key]["where"].add(index)
    idx_lines = ["# 外国设计艺术经典论著选读：跨篇索引", "", "> 只列名称/类型/出现篇目，不做同指裁决。", "", "| 名称 | 类型 | 出现篇 | 备注 |", "|---|---|---|---|"]
    for key, item in sorted(index_map.items()):
        if len(item["where"]) < 2:
            continue
        idx_lines.append(f"| {item['display']} | {'/'.join(sorted(item['types']))} | {'、'.join(str(x) for x in sorted(item['where']))} | 跨篇同名 |")
    (REPORTS / "09-外国设计艺术经典论著选读-跨篇索引.md").write_text("\n".join(idx_lines) + "\n", encoding="utf-8")
    print(f"essays={len(chapters)} rows={sum(len(c['rows']) for c in chapters)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
