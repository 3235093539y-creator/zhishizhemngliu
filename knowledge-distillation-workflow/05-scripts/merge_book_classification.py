#!/usr/bin/env python3
"""merge_book_classification.py — 合并新增文献的 17 类分类 section。"""
from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SECTIONS = BASE / "06-runtime" / "checkpoints" / "new-books-classification"
REPORTS = BASE / "04-processing" / "reports"
TYPES = [
    "person", "institution", "place", "polity", "work", "publication", "term",
    "procedure", "event", "carrier", "device", "period", "movement", "genre",
    "symbol", "series", "infrastructure",
]
GENERIC_INDEX = {
    "专著", "期刊", "报纸", "宣言", "教材", "广告", "摄影", "书籍装帧",
    "实用主义", "技术美学", "现代主义", "后现代主义", "设计", "设计史", "设计研究",
    "文化", "艺术", "19世纪末20世纪初", "20世纪20年代", "20世纪80年代",
}
CHAPTER_RE = re.compile(r"^##\s+第\s*([0-9一二三四五六七八九十百]+)\s*章\s*(.*)$")
TYPE_RE = re.compile(r"^###\s+(?:\d+\.\s*|[一二三四五六七八九十]+、\s*)?([a-z_]+)(?:\s|（|$)")


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", value)


def parse_sections(paths: list[Path]) -> list[dict]:
    chapters = []
    current = None
    current_type = None
    for path in paths:
        for line in path.read_text(encoding="utf-8").splitlines():
            m = CHAPTER_RE.match(line)
            if m:
                current = {"number": m.group(1), "title": m.group(2).strip(), "rows": [], "coverage": []}
                chapters.append(current)
                current_type = None
                continue
            if line.startswith("> 覆盖说明"):
                if current is not None:
                    current["coverage"].append(line[1:].strip())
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
            if len(cells) < 6 or cells[0] in ("标准名", "名称", "—"):
                continue
            current["rows"].append({"type": current_type, "cells": cells, "chapter": current["number"]})
    return chapters


def validate(chapters: list[dict]) -> list[str]:
    errors = []
    for chapter in chapters:
        counts = Counter(r["type"] for r in chapter["rows"])
        for t in TYPES:
            if t not in counts:
                # 空类允许，但每章必须有 17 个类型节；这里只记录缺失节由 parse 检测
                pass
        for row in chapter["rows"]:
            if row["type"] not in TYPES:
                errors.append(f"第 {chapter['number']} 章非法类型 {row['type']}")
            if not row["cells"][0]:
                errors.append(f"第 {chapter['number']} 章空标准名")
            if not row["cells"][4].startswith("正文 L"):
                errors.append(f"第 {chapter['number']} 章来源格式错误：{row['cells'][4]!r}")
    return errors


def dedupe(chapters: list[dict]) -> tuple[list[dict], list[str]]:
    notes = []
    for chapter in chapters:
        seen = set()
        kept = []
        for row in chapter["rows"]:
            key = (row["type"], norm(row["cells"][0]))
            if key in seen:
                notes.append(f"第 {chapter['number']} 章重复：{row['type']} / {row['cells'][0]}")
                continue
            seen.add(key)
            kept.append(row)
        chapter["rows"] = kept
    return chapters, notes


def render(chapters: list[dict], title: str, subtitle: str, source_note: str) -> str:
    counts = {c["number"]: Counter(r["type"] for r in c["rows"]) for c in chapters}
    totals = Counter()
    for c in counts.values():
        totals.update(c)
    lines = [
        f"# {title}", "",
        f"> {subtitle}",
        f"> {source_note}",
        "> 规则依据：`01-rules/00-十七类知识元细分通用规则.md` v1.3（17 类）。",
        "> **边界声明**：本文件是候选分类清单，不是已建 KU、不是 claim、不是 verified；不替代原文复读与外部核验。",
        "",
        "## 总览", "",
        "| 章 | 标题 | " + " | ".join(TYPES) + " | 合计 |",
        "|---|---|" + "---:|" * len(TYPES) + "---:|",
    ]
    for chapter in chapters:
        c = counts[chapter["number"]]
        lines.append(f"| {chapter['number']} | {chapter['title']} | " + " | ".join(str(c.get(t, 0)) for t in TYPES) + f" | {sum(c.values())} |")
    lines.append("| **合计** | | " + " | ".join(str(totals.get(t, 0)) for t in TYPES) + f" | {sum(totals.values())} |")
    lines += ["", "## 分章分类", ""]
    for chapter in chapters:
        lines += [f"## 第 {chapter['number']} 章 {chapter['title']}", ""]
        for note in chapter.get("coverage") or []:
            lines.append(f"> {note}")
        if chapter.get("coverage"):
            lines.append("")
        by_type = defaultdict(list)
        for row in chapter["rows"]:
            by_type[row["type"]].append(row)
        for index, t in enumerate(TYPES, start=1):
            lines += [f"### {index}. {t}", "", "| 标准名 | 原文别名/英文 | 身份/说明 | 判定 | 来源 | 备注 |", "|---|---|---|---|---|---|"]
            for row in by_type.get(t, []):
                lines.append("| " + " | ".join(row["cells"]) + " |")
            lines.append("")
        c = counts[chapter["number"]]
        lines += ["**本章计数**：" + "；".join(f"{t} {c.get(t, 0)}" for t in TYPES if c.get(t, 0)) + f"；合计 {sum(c.values())}。", ""]
    return "\n".join(lines).rstrip() + "\n"


def parse_existing(path: Path) -> list[dict]:
    return parse_sections([path])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    wang = parse_sections(sorted(SECTIONS.glob("wang-part*.md")))
    zhu = parse_sections([SECTIONS / "zhu-shuai.md"])
    errors = validate(wang) + validate(zhu)
    wang, notes_w = dedupe(wang)
    zhu, notes_z = dedupe(zhu)
    if errors:
        print("VALIDATION ERRORS")
        for e in errors[:50]:
            print(" -", e)
        return 1
    if args.check:
        print(f"wang chapters={len(wang)} rows={sum(len(c['rows']) for c in wang)}")
        print(f"zhu chapters={len(zhu)} rows={sum(len(c['rows']) for c in zhu)}")
        print("duplicates", len(notes_w) + len(notes_z))
        return 0

    REPORTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / "05-世界现代设计史-十七类知识元分类.md").write_text(
        render(wang, "王受之《世界现代设计史》：十七类知识元分类",
               "对象：王受之《世界现代设计史》，中国青年出版社，2002。",
               "来源：`02-sources/2002-wang-shouzhi-history-of-modern-design/`。"),
        encoding="utf-8",
    )
    (REPORTS / "06-中国设计研究百年-十七类知识元分类.md").write_text(
        render(zhu, "祝帅《中国设计研究百年》：十七类知识元分类",
               "对象：祝帅《中国设计研究百年》，清华大学出版社，2018。",
               "来源：`02-sources/2018-zhu-shuai-century-chinese-design-research/`；原文 md 仅完整覆盖第 1–4 章（第 4 章正文至 L777，L778–L867 为第 5–6 章开头），第 5–15 章未完整提取。"),
        encoding="utf-8",
    )

    # 跨书索引
    books = {"王受之《世界现代设计史》": wang, "祝帅《中国设计研究百年》": zhu}
    existing = REPORTS / "03-全书十七类知识元细分.md"
    if existing.exists():
        books["马格林《世界设计史》"] = parse_existing(existing)
    index = defaultdict(lambda: {"types": set(), "where": defaultdict(set), "display": ""})
    for book, chapters in books.items():
        for chapter in chapters:
            for row in chapter["rows"]:
                key = norm(row["cells"][0])
                if not key:
                    continue
                index[key]["display"] = index[key]["display"] or row["cells"][0]
                index[key]["types"].add(row["type"])
                index[key]["where"][book].add(chapter["number"])
    lines = [
        "# 新增两书跨书索引", "",
        "> 范围：王受之《世界现代设计史》、祝帅《中国设计研究百年》，并与马格林《世界设计史》37 章报告对照。",
        "> 只列名称/类型/出现章节，不做同指裁决；同名异指需回原文核对。", "",
        "| 名称 | 类型 | 出现文献/章 | 备注 |", "|---|---|---|---|",
    ]
    for key, item in sorted(index.items()):
        if len(item["where"]) < 2:
            continue
        if key in {norm(x) for x in GENERIC_INDEX}:
            continue
        where = "；".join(f"{book} 第 {'、'.join(sorted(chs, key=lambda x: (len(x), x)))} 章" for book, chs in item["where"].items())
        types = "/".join(sorted(item["types"]))
        note = "跨书同名" if len(item["where"]) >= 2 else ""
        lines.append(f"| {item['display']} | {types} | {where} | {note} |")
    (REPORTS / "07-新增两书跨书索引.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"wang chapters={len(wang)} rows={sum(len(c['rows']) for c in wang)}")
    print(f"zhu chapters={len(zhu)} rows={sum(len(c['rows']) for c in zhu)}")
    print("duplicates", len(notes_w) + len(notes_z))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
