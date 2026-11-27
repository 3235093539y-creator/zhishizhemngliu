#!/usr/bin/env python3
"""clean_book_duplicates.py — 清理 D8 后的 40 组同标题重复。"""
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
OUT = BASE / "04-processing" / "reports" / "duplicate-cleanup-2026-11-27.json"
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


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
    if not match:
        raise SystemExit(f"no frontmatter: {path}")
    return yaml.safe_load(match.group(1)) or {}, text[match.end():]


def set_title(path: Path, title: str, name_en: str, disambiguation: str) -> None:
    fm, body = load(path)
    fm["aliases"] = list(dict.fromkeys(list(fm.get("aliases") or []) + [fm.get("title")]))
    fm["title"] = title
    fm["name_en"] = name_en
    fm["disambiguation"] = disambiguation
    fm["updated"] = "2026-11-27"
    fm["version"] = int(fm.get("version", 1)) + 1
    path.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=240) + "---\n" + body, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    helpers = merge_helpers()

    units = {}
    groups = defaultdict(list)
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm, _ = load(path)
        units[path.stem] = {"path": path, "fm": fm, "type": fm.get("type"), "title": fm.get("title", "")}
        groups[fm.get("title", path.stem)].append(path.stem)

    special = {
        "united-states-2": ("美国政体（United States polity）", "United States (polity)", "同名异指：本卡为美国政体；地理空间见 united-states。"),
        "soviet-union-2": ("苏联地区（Soviet Union region）", "Soviet Union (region)", "同名异指：本卡为苏联地理区域；政体见 soviet-union。"),
        "east-germany-3": ("东德地区（East Germany region）", "East Germany (region)", "同名异指：本卡为东德地理区域；政体见 east-germany-2。"),
        "west-germany-3": ("西德地区（West Germany region）", "West Germany (region)", "同名异指：本卡为西德地理区域；政体见 west-germany-2。"),
        "world-war-i-2": ("第一次世界大战时期（World War I period）", "World War I period", "同名异指：本卡为一战时期/分期；事件见 world-war-i。"),
    }

    merges = []
    renames = []
    for title, slugs in groups.items():
        if len(slugs) < 2:
            continue
        names = set(slugs)
        if names & set(special):
            for slug in slugs:
                if slug in special:
                    renames.append((slug, *special[slug]))
            continue
        types = {units[s]["type"] for s in slugs}
        if "movement" in types and "term" in types:
            keep = next(s for s in slugs if units[s]["type"] == "movement")
            drops = [s for s in slugs if s != keep]
        elif "procedure" in types and "term" in types:
            keep = next(s for s in slugs if units[s]["type"] == "term")
            drops = [s for s in slugs if s != keep]
        elif "genre" in types and "term" in types:
            keep = next(s for s in slugs if units[s]["type"] == "genre")
            drops = [s for s in slugs if s != keep]
        elif "device" in types and "work" in types:
            keep = next(s for s in slugs if units[s]["type"] == "device")
            drops = [s for s in slugs if s != keep]
        elif "infrastructure" in types and "work" in types:
            keep = next(s for s in slugs if units[s]["type"] == "infrastructure")
            drops = [s for s in slugs if s != keep]
        elif "symbol" in types and "term" in types:
            keep = next(s for s in slugs if units[s]["type"] == "symbol")
            drops = [s for s in slugs if s != keep]
        elif "institution" in types and "movement" in types:
            keep = next(s for s in slugs if units[s]["type"] == "institution")
            drops = [s for s in slugs if s != keep]
        elif types == {"institution"}:
            keep = max(slugs, key=lambda s: len(units[s]["fm"].get("sources") or []) + len(units[s]["fm"].get("relations") or []))
            drops = [s for s in slugs if s != keep]
        else:
            continue
        for drop in drops:
            merges.append((keep, drop))

    print(f"groups={len(groups)} merges={len(merges)} renames={len(renames)}")
    if not args.apply:
        for keep, drop in merges:
            print("MERGE", keep, "<-", drop)
        for item in renames:
            print("RENAME", item)
        return 0

    remap = {}
    for keep, drop in merges:
        keep_path, drop_path = units[keep]["path"], units[drop]["path"]
        keep_rel = f"{keep_path.parent.name}/{keep_path.name}"
        drop_rel = f"{drop_path.parent.name}/{drop_path.name}"
        keep_fm, keep_body = helpers.load(keep_path)
        drop_fm, drop_body = helpers.load(drop_path)
        merged = helpers.merge_frontmatter(keep_fm, drop_fm, drop_rel, keep_rel)
        body = helpers.merge_body(keep_body, drop_body)
        keep_path.write_text("---\n" + yaml.safe_dump(merged, allow_unicode=True, sort_keys=False, width=240) + "---\n" + body, encoding="utf-8")
        remap[drop_rel] = keep_rel

    for path in UNITS.glob("*/*.md"):
        text = path.read_text(encoding="utf-8")
        new = text
        for drop, keep in remap.items():
            new = new.replace(drop, keep).replace("../" + drop, "../" + keep)
        if new != text:
            path.write_text(new, encoding="utf-8")

    for keep, drop in merges:
        drop_path = units[drop]["path"]
        if drop_path.exists():
            drop_path.unlink()
    for slug, title, name_en, disambiguation in renames:
        set_title(units[slug]["path"], title, name_en, disambiguation)

    OUT.write_text(json.dumps({"merges": [{"keep": k, "drop": d} for k, d in merges], "renames": [{"slug": s, "title": t} for s, t, _, _ in renames]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("applied", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
