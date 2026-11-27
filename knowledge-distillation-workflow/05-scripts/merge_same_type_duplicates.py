#!/usr/bin/env python3
"""merge_same_type_duplicates.py — 合并同类型同名重复 KU（place 除外）。"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT = BASE / "04-processing" / "reports" / "same-type-dedup-2026-11-28.json"
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
GENERIC = {
    "名称", "其他", "不详", "未知", "人物", "机构", "公司", "组织", "作品", "出版物",
    "事件", "运动", "术语", "时期", "风格", "材料", "工艺", "技术", "设计", "艺术",
    "文化", "国家", "城市", "地区", "区域", "岛屿", "村庄", "港口", "场所", "地带",
    "省份", "王国", "帝国", "大陆", "大洲",
}
EXCLUDE_BASES = {
    "巴黎世界博览会", "世界博览会", "博览会", "设计展览",
    "《导言》", "《公报》", "《青年》", "《美国》", "《日本》", "《现代艺术》",
    "《民族报》", "《画报周刊》", "《皇家公报》", "《重思设计思维》",
}
KEEP_OVERRIDES = {
    "william-black": "william-blake",
    "vasilly-kandinsky": "wassily-kandinsky",
    "h-muthesius": "hermann-muthesius",
    "stalin": "joseph-stalin",
    "yanagi-s": "yanagi-soetsu",
    "fran": "francois-boucher",
    "ocr": "walter-gropius",
    "person": "wright-brothers",
}


def merge_helpers():
    path = BASE / "05-scripts" / "merge_duplicate_units.py"
    spec = importlib.util.spec_from_file_location("merge_dup", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    return yaml.safe_load(match.group(1)) or {}, text[match.end():]


def placeholder(card: dict) -> bool:
    return bool(re.search(r"ch\d{2}-|20\d{2}-[a-z]", card["title"])) or bool(re.search(r"ch\d{2}-|20\d{2}-[a-z]", str(card["en"])))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    cards = []
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm, _ = load(path)
        if fm.get("type") == "place":
            continue
        title = fm.get("title", "")
        base = re.sub(r"（.*?）", "", title).strip()
        base = re.sub(r"(地区|区域)$", "", base).strip()
        if not base or base in GENERIC or base in EXCLUDE_BASES or base.isdigit() or len(base) < 2:
            continue
        cards.append({
            "slug": path.stem, "path": path, "type": fm.get("type"), "title": title,
            "en": fm.get("name_en", ""), "sources": len(fm.get("sources") or []),
            "relations": len(fm.get("relations") or []), "base": base,
        })
    groups = defaultdict(list)
    for card in cards:
        groups[(card["type"], card["base"])].append(card)

    merges = []
    for (typ, base), items in groups.items():
        if len(items) < 2:
            continue
        override = next((x["slug"] for x in items if x["slug"] in KEEP_OVERRIDES.values()), "")
        if override:
            keep = next(x for x in items if x["slug"] == override)
        else:
            proper = [x for x in items if not placeholder(x)]
            keep = max(proper or items, key=lambda x: x["sources"] + x["relations"])
        for drop in items:
            if drop["slug"] != keep["slug"]:
                merges.append((keep["slug"], drop["slug"], typ, base))
    print(f"groups={sum(1 for v in groups.values() if len(v)>1)} merges={len(merges)}")
    if not args.apply:
        for keep, drop, typ, base in merges[:30]:
            print("MERGE", typ, keep, "<-", drop, f"({base})")
        return 0

    helpers = merge_helpers()
    remap = {}
    for keep, drop, _, _ in merges:
        keep_path = next(UNITS.glob(f"*/{keep}.md"))
        drop_path = next(UNITS.glob(f"*/{drop}.md"))
        keep_rel = f"{keep_path.parent.name}/{keep_path.name}"
        drop_rel = f"{drop_path.parent.name}/{drop_path.name}"
        kfm, kbody = helpers.load(keep_path)
        dfm, dbody = helpers.load(drop_path)
        merged = helpers.merge_frontmatter(kfm, dfm, drop_rel, keep_rel)
        body = helpers.merge_body(kbody, dbody)
        keep_path.write_text("---\n" + yaml.safe_dump(merged, allow_unicode=True, sort_keys=False, width=240) + "---\n" + body, encoding="utf-8")
        remap[drop_rel] = keep_rel

    for path in UNITS.glob("*/*.md"):
        text = path.read_text(encoding="utf-8")
        new = text
        for drop, keep in remap.items():
            new = new.replace(drop, keep).replace("../" + drop, "../" + keep)
        if new != text:
            path.write_text(new, encoding="utf-8")
    for _, drop, _, _ in merges:
        drop_path = next(UNITS.glob(f"*/{drop}.md"), None)
        if drop_path and drop_path.exists():
            drop_path.unlink()

    # 无规范卡可保留时，至少把保留卡的占位标题改为基名
    for keep, _, _, base in merges:
        path = next(UNITS.glob(f"*/{keep}.md"), None)
        if not path:
            continue
        fm, body = load(path)
        if placeholder({"title": fm.get("title", ""), "en": fm.get("name_en", "")}):
            fm["aliases"] = list(dict.fromkeys(list(fm.get("aliases") or []) + [fm.get("title")]))
            fm["title"] = base
            fm["updated"] = "2026-11-28"
            fm["version"] = int(fm.get("version", 1)) + 1
            path.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=240) + "---\n" + body, encoding="utf-8")

    OUT.write_text(json.dumps({"merges": [{"keep": k, "drop": d, "type": t, "base": b} for k, d, t, b in merges]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("applied", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
