#!/usr/bin/env python3
"""build_book_chapters_from_report.py — 从新书 17 类报告生成整书 YAML。"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
CHAPTER_RE = re.compile(r"^## 第\s*([0-9一二三四五六七八九十百]+)\s*[章篇]\s*(.*)$")
TYPE_RE = re.compile(r"^###\s+(?:\d+\.\s*|[一二三四五六七八九十]+、\s*)?([a-z_]+)(?:\s|（|$)")
TYPES = {
    "person", "institution", "place", "polity", "work", "publication", "term",
    "procedure", "event", "carrier", "device", "period", "movement", "genre",
    "symbol", "series", "infrastructure",
}
DEFAULTS = {
    "person": "other", "institution": "other", "place": "other", "polity": "other",
    "work": "other", "publication": "other", "term": "concept", "procedure": "craft",
    "event": "other", "carrier": "other", "device": "tool", "period": "era",
    "movement": "design_movement", "genre": "other", "symbol": "other",
    "series": "other", "infrastructure": "other",
}
PART_OFFSETS = {"vol1-part1": 0, "vol1-part2": 2302, "vol2-part1": 0, "vol2-part2": 2176}


def helpers():
    path = BASE / "05-scripts" / "build_chapter_from_report.py"
    spec = importlib.util.spec_from_file_location("chapter_report", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}, text
    return yaml.safe_load(match.group(1)) or {}, text[match.end():]


def existing_index() -> tuple[set[str], dict[tuple[str, str], str]]:
    slugs = set()
    by_key: dict[tuple[str, str], str] = {}
    for path in (BASE / "03-knowledge" / "units").glob("*/*.md"):
        if path.name == "README.md":
            continue
        fm, _ = load(path)
        typ = fm.get("type")
        slugs.add(path.stem)
        names = [fm.get("title"), fm.get("name_en")] + list(fm.get("aliases") or [])
        for name in names:
            if not name:
                continue
            by_key.setdefault((str(typ), re.sub(r"[^\w一-鿿]+", "", str(name)).lower()), path.stem)
    return slugs, by_key


def parse_report(path: Path) -> list[dict]:
    chapters = []
    current = None
    current_type = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = CHAPTER_RE.match(line)
        if m:
            current = {"number": m.group(1), "title": m.group(2).strip(), "volume": "", "rows": []}
            chapters.append(current)
            current_type = None
            continue
        if current is not None and line.startswith("> 卷："):
            current["volume"] = line.split("：", 1)[1].strip()
            continue
        if current is not None and line.startswith("> 部分："):
            current["part"] = line.split("：", 1)[1].strip()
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
        current["rows"].append({
            "type": current_type, "standard": cells[0], "alias": cells[1],
            "identity": cells[2], "judgment": cells[3], "source": cells[4], "note": cells[5],
            "chapter": current["number"], "chapter_title": current["title"],
        })
    return chapters


def parse_spans(text: str) -> list[list[int]]:
    spans = []
    for m in re.finditer(r"L(\d+)(?:\s*[-–]\s*L?(\d+))?", text):
        a = int(m.group(1)); b = int(m.group(2) or a)
        spans.append([a, b])
    return spans


def subtype(judgment: str, type_name: str) -> str:
    m = re.search(r"（([^）]+)）", judgment)
    if m:
        value = m.group(1).strip()
        if value and value not in TYPES:
            return value.split(" / ")[0].strip()
    return DEFAULTS.get(type_name, "other")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--doc-id", required=True)
    parser.add_argument("--pkg-file", required=True)
    parser.add_argument("--citation", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--volume", default="")
    parser.add_argument("--chapter", default="")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    h = helpers()
    chapters = parse_report(args.report)
    if args.volume:
        chapters = [c for c in chapters if c.get("volume") == args.volume]
    if args.chapter:
        chapters = [c for c in chapters if str(c.get("number")) == str(args.chapter)]
    source_path = BASE / "02-sources" / args.doc_id / args.pkg_file
    source = source_path.read_text(encoding="utf-8-sig").splitlines()
    blocks = h.build_blocks(source)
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
        excerpt = h.clean(" ".join(source[start - 1:min(end, start + 2)]))[:120]
        sus.append({
            "id": f"su-{len(sus) + 1}",
            "blocks": [f"book-b{i + 1:02d}" for i in range(index, min(index + 2, len(block_ranges)))],
            "summary": f"自动压缩：{label}。{excerpt}",
            "uncertainty": "自动生成，未经逐段语义复读",
        })

    existing_slugs, existing_by_key = existing_index()
    used = set(existing_slugs)
    buckets: dict[tuple[str, str], dict] = {}
    for chapter in chapters:
        unit = "篇" if chapter.get("volume") else "章"
        for row in chapter["rows"]:
            key = (row["type"], h.norm(row["standard"]))
            spans = parse_spans(row["source"])
            offset = PART_OFFSETS.get(chapter.get("part", ""), 0)
            spans = [[a + offset, b + offset] for a, b in spans]
            if key in buckets:
                item = buckets[key]
                for span in spans:
                    if span not in item["src"]:
                        item["src"].append(span)
                if f"第{chapter['number']}{unit}" not in item["tags"]:
                    item["tags"].append(f"第{chapter['number']}{unit}")
                continue
            type_name = row["type"]
            en = h.english(row["alias"]) or h.english(row["standard"])
            if not en:
                en = f"{args.doc_id}-{type_name}-{len(buckets)+1:03d}"
            slug = existing_by_key.get(key, "") or existing_by_key.get((type_name, h.norm(en)), "")
            if not slug:
                base_slug = h.slugify(en) or f"{args.doc_id}-{type_name}-{len(buckets)+1:03d}"
                slug = base_slug
                suffix = 2
                while slug in used:
                    slug = f"{base_slug}-{suffix}"
                    suffix += 1
            used.add(slug)
            sub = subtype(row["judgment"], type_name)
            dim, theme, topic, role = h.hierarchy(type_name, row["identity"], sub)
            title = h.clean_title(row["standard"], en)
            first_line = spans[0][0] if spans else 1
            su_id = next((su["id"] for su in sus if first_line <= block_ranges[int(su["blocks"][-1].split("-b")[1]) - 1][1]), sus[0]["id"])
            buckets[key] = {
                "t": type_name, "slug": slug, "title": title, "en": en, "sub": sub,
                "desc": h.clean(row["identity"]) or h.clean(row["judgment"]) or title,
                "core": [["原文别名", row["alias"]] if row["alias"] not in ("", "—") else ["类型", type_name],
                         ["报告判定", h.clean(row["judgment"]) or type_name],
                         ["章节", f"第{chapter['number']}{unit} {chapter['title']}"]],
                "tags": [f"第{chapter['number']}{unit}", type_name, sub],
                "src": spans or [[1, 1]], "dim": dim, "theme": theme, "role": role,
                "topics": [[topic, role]], "rel": [], "su": [su_id],
                "uncertainty": "候选来自分类报告，desc 未逐条回核原文",
            }

    kus = list(buckets.values())
    data = {
        "meta": {
            "doc_id": args.doc_id, "volume": 2 if args.volume == "下册" else 1, "chapter_no": 0,
            "chapter_zh": args.title, "pkg_file": args.pkg_file,
            "file_prefix": "book", "citation": args.citation,
            "acceptance_note": "由新书 17 类分类报告 + 原文行号自动生成；desc 取报告身份/判定，未逐条复读原文。",
        },
        "blocks": blocks, "semantic_units": sus, "kus": kus,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=240), encoding="utf-8")
    print(f"chapters={len(chapters)} rows={sum(len(c['rows']) for c in chapters)} unique_kus={len(kus)} blocks={len(blocks)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
