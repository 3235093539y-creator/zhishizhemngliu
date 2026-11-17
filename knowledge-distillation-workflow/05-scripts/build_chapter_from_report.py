#!/usr/bin/env python3
"""build_chapter_from_report.py — 从全书分类报告主表生成章节 YAML 候选。

用法：
    python 05-scripts/build_chapter_from_report.py 8 \
      --doc-id 2020-margolin-whd1-ch08-industrial-revolution \
      --pkg-file ch08-industrial-revolution.md \
      --out 06-runtime/checkpoints/distill-batch-03/chapters/2020-margolin-whd1-ch08-industrial-revolution.yaml

只解析每章每类的“主候选表”，跳过“只作 source”“不能算”等排除表。
生成的 desc 直接取报告中的身份/说明，不外部编造；未在原文命中的候选记 [1,1] 并输出 debt。
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
REPORT = BASE / "04-processing" / "reports" / "03-全书十七类知识元细分.md"
TYPE_SECTION_RE = re.compile(r"^### [一二三四五六七八九十]+、([a-z_]+)（", re.MULTILINE)
LATIN_RE = re.compile(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’.\- ]{1,}")
CHAPTER_ZH = {
    8: "第8章 欧洲与美国的工业革命",
}
PKG = {
    8: "ch08-industrial-revolution.md",
}


def norm(text: str) -> str:
    text = str(text or "").strip().strip('"\'')
    text = re.sub(r"[（(].*?[）)]", "", text)
    text = re.sub(r"[^\w一-鿿]+", "", text).lower()
    return text


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", str(text or "").replace("**", "")).strip()


def english(text: str) -> str:
    match = LATIN_RE.search(str(text or ""))
    if not match:
        return ""
    value = match.group(0).strip(" .-")
    value = re.sub(r"^(the|a|an)\s+", "", value, flags=re.I)
    return value if len(value) >= 2 else ""


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"[^A-Za-z0-9]+", "-", text.lower()).strip("-")
    return text or ""


def existing_index() -> tuple[set[str], dict[str, str]]:
    slugs: set[str] = set()
    titles: dict[str, str] = {}
    units = BASE / "03-knowledge" / "units"
    for path in units.glob("*/*.md"):
        if path.name == "README.md":
            continue
        slugs.add(path.stem)
        text = path.read_text(encoding="utf-8")
        match = re.search(r"^title:\s*(.+)$", text, re.MULTILINE)
        if match:
            titles.setdefault(norm(match.group(1)), path.stem)
        name_en = re.search(r"^name_en:\s*(.+)$", text, re.MULTILINE)
        if name_en:
            titles.setdefault(norm(name_en.group(1)), path.stem)
        aliases = re.search(r"^aliases:\s*(.+)$", text, re.MULTILINE)
        if aliases:
            for alias in re.findall(r'"([^"]+)"', aliases.group(1)):
                titles.setdefault(norm(alias), path.stem)
    return slugs, titles


def chapter_title(chapter_no: int) -> str:
    match = re.search(rf"^## 第 {chapter_no} 章\s*(.+)$", REPORT.read_text(encoding="utf-8"), re.MULTILINE)
    return f"第{chapter_no}章 {match.group(1).strip()}" if match else f"第{chapter_no}章"


def chapter_volume(chapter_no: int) -> int:
    return 1 if chapter_no <= 19 else 2


def parse_chapter(chapter_no: int) -> list[dict]:
    text = REPORT.read_text(encoding="utf-8")
    chapter = re.split(rf"^## 第 {chapter_no} 章", text, flags=re.MULTILINE)
    if len(chapter) < 2:
        raise SystemExit(f"chapter {chapter_no} not found")
    body = chapter[1].split("\n## 第 ", 1)[0]
    sections = list(TYPE_SECTION_RE.finditer(body))
    rows: list[dict] = []
    for index, match in enumerate(sections):
        type_name = match.group(1)
        if type_name not in {
            "person", "institution", "place", "polity", "work", "publication",
            "term", "procedure", "event", "carrier", "device", "period",
            "movement", "genre", "symbol", "series", "infrastructure",
        }:
            continue
        end = sections[index + 1].start() if index + 1 < len(sections) else len(body)
        chunk = body[match.end():end]
        # 主候选表在第一个 #### 子标题之前
        sub = re.search(r"^#### ", chunk, re.MULTILINE)
        main = chunk[:sub.start()] if sub else chunk
        table = [
            line for line in main.splitlines()
            if line.startswith("|") and not re.match(r"^\|\s*-", line)
        ]
        if not table:
            continue
        header = table[0]
        for line in table[1:]:
            cells = [clean(cell) for cell in line.strip().strip("|").split("|")]
            if not cells or not cells[0]:
                continue
            if type_name == "term":
                if len(cells) < 2:
                    continue
                standard, alias, subtype = cells[1], cells[0], (cells[2] if len(cells) > 2 else "")
                identity = f"{alias}；{subtype}".strip("；")
                judgment = subtype
            elif type_name == "person":
                standard = cells[0]
                alias = cells[1] if len(cells) > 1 else ""
                identity = cells[2] if len(cells) > 2 else ""
                judgment = cells[3] if len(cells) > 3 else ""
            elif type_name == "institution":
                standard, alias = cells[0], cells[1] if len(cells) > 1 else ""
                subtype = cells[2] if len(cells) > 2 else ""
                identity = f"{subtype}；{cells[3] if len(cells) > 3 else ''}".strip("；")
                judgment = subtype
            elif type_name == "place":
                standard, alias = cells[0], ""
                identity = f"{cells[1] if len(cells) > 1 else ''}；{cells[2] if len(cells) > 2 else ''}".strip("；")
                judgment = ""
            elif type_name == "work":
                standard, alias = cells[0], ""
                subtype = cells[1] if len(cells) > 1 else ""
                identity = cells[2] if len(cells) > 2 else ""
                judgment = subtype
            elif type_name == "publication":
                standard, alias = cells[0], ""
                subtype = cells[1] if len(cells) > 1 else ""
                identity = cells[2] if len(cells) > 2 else ""
                judgment = subtype
            elif type_name == "procedure":
                standard, alias = cells[0], ""
                identity = cells[1] if len(cells) > 1 else ""
                judgment = ""
            elif type_name == "event":
                standard, alias = cells[0], ""
                identity = f"{cells[1] if len(cells) > 1 else ''}；{cells[2] if len(cells) > 2 else ''}".strip("；")
                judgment = ""
            elif type_name == "polity":
                standard, alias = cells[0], ""
                subtype = cells[1] if len(cells) > 1 else ""
                identity = f"{cells[2] if len(cells) > 2 else ''}；{cells[3] if len(cells) > 3 else ''}".strip("；")
                judgment = subtype
            elif type_name == "device":
                standard, alias = cells[0], ""
                subtype = cells[1] if len(cells) > 1 else ""
                identity = cells[2] if len(cells) > 2 else ""
                judgment = subtype
            elif type_name == "period":
                standard, alias = cells[0], ""
                subtype = cells[1] if len(cells) > 1 else ""
                identity = cells[2] if len(cells) > 2 else ""
                judgment = subtype
            elif type_name == "movement":
                standard, alias = cells[0], ""
                subtype = cells[1] if len(cells) > 1 else ""
                identity = cells[2] if len(cells) > 2 else ""
                judgment = subtype
            else:
                continue
            standard = standard.strip('"').strip()
            if not standard:
                continue
            bad_markers = (
                "泛称", "待回写", "建议", "本章出现", "作为建筑", "作为系列",
                "（term）", "（institution）", "（person）", "。",
            )
            if any(marker in standard for marker in bad_markers):
                continue
            if len(standard) > 120 or standard.count("、") >= 3:
                continue
            if type_name in {"person", "institution", "polity"} and "、" in standard:
                continue
            rows.append({
                "type": type_name,
                "standard": standard,
                "alias": alias,
                "identity": identity,
                "judgment": judgment,
                "subtype": (cells[2] if type_name == "term" and len(cells) > 2 else
                            cells[1] if type_name in {"institution", "work", "publication", "polity", "device", "period", "movement"} else ""),
            })
    return rows


def lookup_line(source: list[str], standard: str, alias: str) -> int | None:
    needles: list[str] = []
    for raw in (standard, alias):
        text = str(raw or "")
        needles.append(text)
        needles.extend(x.strip() for x in re.split(r"[、，,;/／]", text) if x.strip())
        needles.extend(x.strip() for x in re.split(r"[·・]", text) if len(x.strip()) >= 2)
    en = english(alias) or english(standard)
    if en:
        needles.append(en)
    for needle in needles:
        needle = needle.strip('“”"《》（）() ')
        if len(needle) < 2:
            continue
        for index, line in enumerate(source, start=1):
            if needle in line:
                return index
    return None


def hierarchy(type_name: str, identity: str, subtype: str) -> tuple[str, str, str, str]:
    text = f"{identity} {subtype}"
    if type_name == "person":
        if any(k in text for k in ("历史", "学者", "理论", "思想", "批评", "经济")):
            return "A", "A.1", "design-history-institutionalization", "key_person"
        if any(k in text for k in ("政治", "贵族", "议员", "改革", "企业家", "资本家", "银行")):
            return "E", "E.1", "design-under-political-economy", "key_person"
        if any(k in text for k in ("出版", "编辑", "记者", "作家", "诗人")):
            return "D", "D.1", "print-and-exhibition-culture", "key_person"
        return "C", "C.1", "industrial-production-and-craft", "key_person"
    if type_name == "institution":
        if any(k in text for k in ("协会", "学院", "学校", "博物馆", "学会")):
            return "A", "A.1", "design-history-institutionalization", "key_institution"
        if any(k in text for k in ("政府", "议会", "军队", "委员会")):
            return "E", "E.1", "design-under-political-economy", "key_institution"
        return "C", "C.1", "industrial-production-and-craft", "key_institution"
    if type_name == "place":
        return "E", "E.1", "design-under-political-economy", "geographical_context"
    if type_name == "work":
        if any(k in text for k in ("展览", "水晶宫", "博览会", "场馆")):
            return "D", "D.1", "print-and-exhibition-culture", "key_work"
        return "C", "C.1", "industrial-production-and-craft", "key_work"
    if type_name == "publication":
        return "D", "D.1", "print-and-exhibition-culture", "key_publication"
    if type_name == "term":
        if any(k in text for k in ("概念", "理论", "思想", "风格", "主义")):
            return "B", "B.1", "design-definition-boundary", "term_anchor"
        return "C", "C.1", "industrial-production-and-craft", "term_anchor"
    if type_name == "procedure":
        return "C", "C.1", "industrial-production-and-craft", "procedure"
    if type_name == "event":
        if any(k in text for k in ("展览", "博览会")):
            return "D", "D.1", "print-and-exhibition-culture", "evidence_event"
        if any(k in text for k in ("革命", "战争", "法案", "政治")):
            return "E", "E.1", "design-under-political-economy", "evidence_event"
        return "C", "C.1", "industrial-production-and-craft", "evidence_event"
    if type_name == "polity":
        return "E", "E.1", "design-under-political-economy", "historical_context"
    if type_name == "device":
        return "C", "C.1", "industrial-production-and-craft", "representative_work"
    if type_name == "period":
        return "C", "C.1", "industrial-production-and-craft", "historical_context"
    if type_name == "movement":
        return "C", "C.1", "industrial-production-and-craft", "term_anchor"
    return "C", "C.1", "industrial-production-and-craft", "term_anchor"


def build_blocks(source: list[str]) -> list[list]:
    headings = [i for i, line in enumerate(source, start=1) if line.startswith("## ")]
    starts = [1] + [i for i in headings if i != 1]
    if len(starts) < 8:
        step = max(20, len(source) // 10)
        starts = sorted(set(starts + list(range(1, len(source) + 1, step))))
    starts = sorted(set(starts))[:24]
    blocks = []
    for index, start in enumerate(starts):
        end = starts[index + 1] - 1 if index + 1 < len(starts) else None
        label = clean(source[start - 1])[:40] or f"第 {start} 行起"
        blocks.append([end, label])
    return blocks


def clean_title(title: str, en: str) -> str:
    title = title.strip()
    has_chinese = re.search(r"[一-鿿]", title) is not None
    if not has_chinese:
        return title
    # 去掉不含拉丁字母的中文括注
    title = re.sub(r"（[^A-Za-zÀ-ÿ]*）\s*$", "", title).strip()
    if en and not re.match(r"^ch\d{2}-", en) and en not in title:
        return f"{title}（{en}）"
    return title


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", type=int)
    parser.add_argument("--doc-id", required=True)
    parser.add_argument("--pkg-file", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    source_path = BASE / "02-sources" / args.doc_id / args.pkg_file
    source = source_path.read_text(encoding="utf-8-sig").splitlines()
    rows = parse_chapter(args.chapter)
    existing_slugs, existing_titles = existing_index()
    blocks = build_blocks(source)
    # block id -> range
    block_ranges = []
    prev = 1
    for end, label in blocks:
        real_end = len(source) if end is None else min(int(end), len(source))
        block_ranges.append((prev, real_end, label))
        prev = real_end + 1
    sus = []
    for index in range(0, len(block_ranges), 2):
        group = block_ranges[index:index + 2]
        start = group[0][0]
        end = group[-1][1]
        label = "；".join(item[2] for item in group)
        excerpt = clean("\n".join(source[start - 1:min(end, start + 3)]))[:140]
        sus.append({
            "id": f"su-{len(sus) + 1}",
            "blocks": [f"ch{args.chapter:02d}-b{i + 1:02d}" for i in range(index, min(index + 2, len(block_ranges)))],
            "summary": f"自动压缩：{label}。{excerpt}",
            "uncertainty": "自动生成，未经逐段语义复读",
        })

    kus = []
    debt = []
    used_slugs = set(existing_slugs)
    for index, row in enumerate(rows, start=1):
        type_name = row["type"]
        title = row["standard"]
        alias = row["alias"]
        en = english(alias) or english(title)
        if not en:
            en = f"ch{args.chapter:02d}-{type_name}-{index:03d}"
        slug = slugify(en) or f"ch{args.chapter:02d}-{type_name}-{index:03d}"
        if slug in used_slugs:
            if norm(en) in existing_titles:
                slug = existing_titles[norm(en)]
            elif norm(title) in existing_titles:
                slug = existing_titles[norm(title)]
            else:
                suffix = 2
                base = slug
                while f"{base}-{suffix}" in used_slugs:
                    suffix += 1
                slug = f"{base}-{suffix}"
        used_slugs.add(slug)
        line = lookup_line(source, title, alias)
        if line is None:
            debt.append({"unit": slug, "title": title, "type": type_name, "reason": "name_not_found_in_source"})
            continue
        dim, theme, topic, role = hierarchy(type_name, row["identity"], row["subtype"])
        title = clean_title(title, en)
        desc = clean(row["identity"]) or clean(row["judgment"]) or title
        core = [
            ["原文别名", alias] if alias else ["类型", type_name],
            ["报告判定", clean(row["judgment"]) or type_name],
            ["章节", chapter_title(args.chapter)],
        ]
        su_id = next((su["id"] for su in sus if line >= min(
            block_ranges[int(su["blocks"][0].split("-b")[1]) - 1][0], block_ranges[int(su["blocks"][-1].split("-b")[1]) - 1][0]
        ) and line <= block_ranges[int(su["blocks"][-1].split("-b")[1]) - 1][1]), sus[0]["id"])
        kus.append({
            "t": type_name,
            "slug": slug,
            "title": title,
            "en": en,
            "sub": row["subtype"] or {
                "term": "concept", "procedure": "craft", "device": "tool",
                "period": "era", "movement": "design_movement", "person": "other",
                "institution": "other", "place": "other", "work": "other",
                "publication": "other", "event": "other", "polity": "other",
            }.get(type_name, "other"),
            "desc": desc,
            "core": core,
            "tags": [f"第{args.chapter}章", type_name, row["subtype"] or "other"],
            "src": [[line, line]],
            "dim": dim,
            "theme": theme,
            "role": role,
            "topics": [[topic, role]],
            "rel": [],
            "su": [su_id],
            "uncertainty": "候选来自分类报告主表，desc 未逐句回核原文",
        })

    data = {
        "meta": {
            "doc_id": args.doc_id,
            "volume": chapter_volume(args.chapter),
            "chapter_no": args.chapter,
            "chapter_zh": chapter_title(args.chapter),
            "pkg_file": args.pkg_file,
            "file_prefix": f"ch{args.chapter:02d}",
            "acceptance_note": "由分类报告主表 + 原文行号自动生成；desc 取报告身份/判定，未逐条复读原文。",
        },
        "blocks": blocks,
        "semantic_units": sus,
        "kus": kus,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=240), encoding="utf-8")
    debt_path = args.out.parent.parent / "unmatched-lines.json"
    debt_path.write_text(json.dumps(debt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"chapter={args.chapter} candidates={len(kus)} blocks={len(blocks)} sus={len(sus)} unmatched={len(debt)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
