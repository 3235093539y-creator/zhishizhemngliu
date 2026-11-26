#!/usr/bin/env python3
"""build_paper_from_classification.py — 从八篇分类报告生成单篇论文 YAML。"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
REPORT = BASE / "04-processing" / "reports" / "04-八篇设计史文献十七类知识元分类.md"
TYPES = {"person","institution","place","polity","work","publication","term","procedure","event","carrier","device","period","movement","genre","symbol","series","infrastructure"}
DEFAULTS = {"person":"other","institution":"other","place":"other","polity":"other","work":"other","publication":"other","term":"concept","procedure":"craft","event":"other","device":"tool","period":"era","movement":"design_movement","carrier":"other","genre":"other","symbol":"other","series":"other","infrastructure":"other"}


def load_builder():
    path = BASE / "06-runtime" / "automation" / "build_chapters_batch.py"
    spec = importlib.util.spec_from_file_location("chapter_builder", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    module.TODAY = "2026-11-26"
    module.REVIEW_DUE = "2027-11-26"
    return module


def load_chapter_helpers():
    path = BASE / "05-scripts" / "build_chapter_from_report.py"
    spec = importlib.util.spec_from_file_location("chapter_report", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def paper_section(text: str, paper: str) -> str:
    match = re.search(rf"^## {re.escape(paper)}.*$", text, re.MULTILINE)
    if not match:
        raise SystemExit(f"paper section not found: {paper}")
    rest = text[match.end():]
    end = re.search(r"^## ", rest, re.MULTILINE)
    return rest[:end.start()] if end else rest


def parse_rows(section: str) -> list[dict]:
    rows = []
    current = None
    for line in section.splitlines():
        if line.startswith("### "):
            hm = re.match(r"^###\s+(?:\d+\.\s*)?(?:[一二三四五六七八九十]+、)?([a-z_]+)", line)
            current = hm.group(1) if hm and hm.group(1) in TYPES else None
            continue
        if current is None or not line.startswith("|") or re.match(r"^\|\s*-", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6 or cells[0] in ("标准名", "名称"):
            continue
        source = cells[4]
        if "正文" not in source:
            continue
        if "参考文献作者" in cells[5]:
            continue
        rows.append({
            "type": current,
            "standard": re.sub(r"[*`]", "", cells[0]).strip(),
            "alias": re.sub(r"[*`]", "", cells[1]).strip(),
            "identity": re.sub(r"[*`]", "", cells[2]).strip(),
            "judgment": re.sub(r"[*`]", "", cells[3]).strip(),
            "source": source,
            "note": re.sub(r"[*`]", "", cells[5]).strip(),
        })
    return rows


def source_lines(text: str) -> list[tuple[int, int]]:
    spans = []
    for m in re.finditer(r"L(\d+)(?:\s*[-–]\s*L?(\d+))?", text):
        a = int(m.group(1)); b = int(m.group(2) or a)
        spans.append((a, b))
    return spans or [(1, 1)]


def subtype(judgment: str, type_name: str) -> str:
    m = re.search(r"（([^）]+)）", judgment)
    if m:
        value = m.group(1).strip()
        if value and value != type_name:
            return value.split(" / ")[0].strip()
    return DEFAULTS.get(type_name, "other")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paper", required=True)
    parser.add_argument("--doc-id", required=True)
    parser.add_argument("--pkg-file", required=True)
    parser.add_argument("--citation", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    builder = load_builder()
    helpers = load_chapter_helpers()
    text = REPORT.read_text(encoding="utf-8")
    section = paper_section(text, args.paper)
    rows = parse_rows(section)
    source_path = BASE / "02-sources" / args.doc_id / args.pkg_file
    source = source_path.read_text(encoding="utf-8-sig").splitlines()
    blocks = helpers.build_blocks(source)
    block_ranges = []
    prev = 1
    for end, label in blocks:
        real_end = len(source) if end is None else min(int(end), len(source))
        block_ranges.append((prev, real_end, label))
        prev = real_end + 1
    sus = []
    for index in range(0, len(block_ranges), 2):
        group = block_ranges[index:index + 2]
        start, end = group[0][0], group[-1][1]
        label = "；".join(item[2] for item in group)
        excerpt = " ".join(source[start-1:min(end, start+2)])[:120]
        sus.append({"id": f"su-{len(sus)+1}", "blocks": [f"paper-b{i+1:02d}" for i in range(index, min(index+2, len(block_ranges)))], "summary": f"自动压缩：{label}。{excerpt}", "uncertainty": "自动生成，未经逐段语义复读"})

    existing_slugs, existing_titles = helpers.existing_index()
    used = set(existing_slugs)
    kus = []
    for index, row in enumerate(rows, start=1):
        type_name = row["type"]
        base_title = row["standard"]
        alias = row["alias"]
        en = helpers.english(base_title) or helpers.english(alias) or f"paper-{type_name}-{index:03d}"
        slug = helpers.slugify(en) or f"paper-{type_name}-{index:03d}"
        if slug in used:
            if helpers.norm(en) in existing_titles:
                slug = existing_titles[helpers.norm(en)]
            elif helpers.norm(base_title) in existing_titles:
                slug = existing_titles[helpers.norm(base_title)]
            else:
                suffix = 2
                root = slug
                while f"{root}-{suffix}" in used:
                    suffix += 1
                slug = f"{root}-{suffix}"
        used.add(slug)
        title = helpers.clean_title(base_title, en)
        sub = subtype(row["judgment"], type_name)
        dim, theme, topic, role = helpers.hierarchy(type_name, row["identity"], sub)
        spans = source_lines(row["source"])
        line = spans[0][0]
        su_id = next((su["id"] for su in sus if line >= block_ranges[int(su["blocks"][0].split("-b")[1])-1][0] and line <= block_ranges[int(su["blocks"][-1].split("-b")[1])-1][1]), sus[0]["id"])
        kus.append({
            "t": type_name, "slug": slug, "title": title, "en": en, "sub": sub,
            "desc": row["identity"] or row["judgment"] or title,
            "core": [["原文别名", alias] if alias else ["类型", type_name], ["报告判定", row["judgment"]], ["来源", row["source"]]],
            "tags": [args.paper, type_name, sub],
            "src": spans, "dim": dim, "theme": theme, "role": role,
            "topics": [[topic, role]], "rel": [], "su": [su_id],
            "uncertainty": "候选来自分类报告正文表；desc 取报告身份/说明，未逐句回核原文",
        })

    data = {"meta": {"doc_id": args.doc_id, "volume": 1, "chapter_no": 0, "chapter_zh": args.paper, "pkg_file": args.pkg_file, "file_prefix": "paper", "citation": args.citation, "acceptance_note": "由八篇分类报告正文表自动生成；未逐条复读原文。"}, "blocks": blocks, "semantic_units": sus, "kus": kus}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=240), encoding="utf-8")
    print(f"paper={args.paper} body_candidates={len(kus)} blocks={len(blocks)} sus={len(sus)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
