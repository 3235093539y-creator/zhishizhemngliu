#!/usr/bin/env python3
"""merge_place_duplicates.py — 合并同名 place 重复卡。"""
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
OUT = BASE / "04-processing" / "reports" / "place-dedup-2026-11-27.json"
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
GENERIC = {"国家", "城市", "地区", "区域", "岛屿", "村庄", "港口", "场所", "地带", "省份", "王国", "帝国", "大陆", "大洲"}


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


def base_name(title: str) -> str:
    value = re.sub(r"（.*?）", "", title).strip()
    value = re.sub(r"(地区|区域)$", "", value).strip()
    return value


def placeholder(card: dict) -> bool:
    return bool(re.search(r"ch\d{2}-|20\d{2}-[a-z]", card["title"])) or bool(re.search(r"ch\d{2}-|20\d{2}-[a-z]", str(card["en"])))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    helpers = merge_helpers()
    cards = []
    for path in sorted(UNITS.glob("places/*.md")):
        if path.name == "README.md":
            continue
        fm, _ = load(path)
        cards.append({
            "slug": path.stem, "path": path, "title": fm.get("title", ""),
            "en": fm.get("name_en", ""), "sources": len(fm.get("sources") or []),
            "relations": len(fm.get("relations") or []),
        })
    groups = defaultdict(list)
    for card in cards:
        name = base_name(card["title"])
        if not name or name in GENERIC or len(name) < 2:
            continue
        groups[name].append(card)

    merges = []
    for name, items in groups.items():
        if len(items) < 2:
            continue
        proper = [x for x in items if not placeholder(x)]
        keep = max(proper or items, key=lambda x: x["sources"] + x["relations"])
        for drop in items:
            if drop["slug"] != keep["slug"]:
                merges.append((keep["slug"], drop["slug"], name))
    print(f"groups={sum(1 for v in groups.values() if len(v)>1)} merges={len(merges)}")
    if not args.apply:
        for keep, drop, name in merges[:20]:
            print("MERGE", keep, "<-", drop, f"({name})")
        return 0

    remap = {}
    for keep, drop, _ in merges:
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
    for _, drop, _ in merges:
        drop_path = next(UNITS.glob(f"*/{drop}.md"), None)
        if drop_path and drop_path.exists():
            drop_path.unlink()

    OUT.write_text(json.dumps({"merges": [{"keep": k, "drop": d, "base": n} for k, d, n in merges]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("applied", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
