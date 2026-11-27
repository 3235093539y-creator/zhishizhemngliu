#!/usr/bin/env python3
"""promote_polity_cards.py — 将 28 组占位 polity 提升为具体历史政体卡。"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT = BASE / "04-processing" / "reports" / "polity-promotion-2026-11-27.json"
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)

RENAMES = {
    "ch15-polity-386": ("清帝国（Qing Empire）", "Qing Empire", "原文兼涉中华民国；本卡以清帝国为主，中华民国另建。"),
    "ch37-polity-1089": ("丹麦王国（Kingdom of Denmark）", "Kingdom of Denmark", ""),
    "ch14-polity-501": ("加拿大自治领（Dominion of Canada）", "Dominion of Canada", ""),
    "ch11-polity-190": ("匈牙利王国（Kingdom of Hungary）", "Kingdom of Hungary", ""),
    "ch37-polity-1093": ("南斯拉夫王国（Kingdom of Yugoslavia）", "Kingdom of Yugoslavia", ""),
    "ch16-polity-290": ("英属印度（British India）", "British India", ""),
    "ch36-polity-605": ("日据台湾（Taiwan under Japanese rule）", "Taiwan under Japanese rule", ""),
    "ch15-polity-388": ("奥斯曼帝国（Ottoman Empire）", "Ottoman Empire", ""),
    "ch15-polity-389": ("英占埃及（British-occupied Egypt）", "British-occupied Egypt", "原文兼涉穆罕默德·阿里时期埃及。"),
    "ch15-polity-381": ("墨西哥共和国（Mexican Republic）", "Mexican Republic", ""),
    "ch37-polity-1102": ("墨西哥共和国（Mexican Republic）", "Mexican Republic", ""),
    "ch11-polity-189": ("奥地利帝国（Austrian Empire）", "Austrian Empire", ""),
    "ch37-polity-1091": ("奥地利共和国（Republic of Austria）", "Republic of Austria", ""),
    "ch15-polity-382": ("巴西帝国（Empire of Brazil）", "Empire of Brazil", ""),
    "ch19-polity-207": ("希腊王国（Kingdom of Greece）", "Kingdom of Greece", ""),
    "ch37-polity-1092": ("希腊王国（Kingdom of Greece）", "Kingdom of Greece", ""),
    "ch11-polity-187": ("德意志帝国（German Empire）", "German Empire", ""),
    "ch37-polity-1088": ("挪威王国（Kingdom of Norway）", "Kingdom of Norway", ""),
    "ch11-polity-173": ("捷克斯洛伐克共和国（Czechoslovak Republic）", "Czechoslovak Republic", ""),
    "ch37-polity-1090": ("捷克斯洛伐克共和国（Czechoslovak Republic）", "Czechoslovak Republic", ""),
    "ch14-polity-503": ("新西兰殖民地（Colony of New Zealand）", "Colony of New Zealand", ""),
    "ch37-polity-1096": ("新西兰自治领（Dominion of New Zealand）", "Dominion of New Zealand", ""),
    "2018-zhu-shuai-century-chinese-design-research-polity-428": ("日本帝国（Empire of Japan）", "Empire of Japan", ""),
    "ch15-polity-385": ("明治日本（Meiji Japan）", "Meiji Japan", "原文兼涉德川幕府；本卡以明治日本为主。"),
    "ch36-polity-601": ("日本帝国（Empire of Japan）", "Empire of Japan", ""),
    "ch19-polity-208": ("比利时王国（Kingdom of Belgium）", "Kingdom of Belgium", ""),
    "ch37-polity-1086": ("比利时王国（Kingdom of Belgium）", "Kingdom of Belgium", ""),
    "ch19-polity-198": ("法兰西共和国（French Republic）", "French Republic", ""),
    "ch37-polity-1082": ("法兰西共和国（French Republic）", "French Republic", ""),
    "ch37-polity-1084": ("波兰共和国（Republic of Poland）", "Republic of Poland", ""),
    "ch14-polity-502": ("澳大利亚联邦（Commonwealth of Australia）", "Commonwealth of Australia", ""),
    "ch19-polity-206": ("罗马尼亚王国（Kingdom of Romania）", "Kingdom of Romania", ""),
    "ch14-polity-504": ("大英帝国（British Empire）", "British Empire", ""),
    "ch19-polity-203": ("联合王国（United Kingdom）", "United Kingdom", ""),
    "ch37-polity-1081": ("联合王国（United Kingdom）", "United Kingdom", ""),
    "ch15-polity-383": ("阿根廷共和国（Argentine Republic）", "Argentine Republic", ""),
    "ch15-polity-390": ("英属香港（British Hong Kong）", "British Hong Kong", ""),
}

MERGES = [
    ("ch37-polity-1102", "ch15-polity-381"),
    ("ch37-polity-1092", "ch19-polity-207"),
    ("ch37-polity-1090", "ch11-polity-173"),
    ("ch36-polity-601", "2018-zhu-shuai-century-chinese-design-research-polity-428"),
    ("ch37-polity-1086", "ch19-polity-208"),
    ("ch37-polity-1082", "ch19-polity-198"),
    ("ch37-polity-1081", "ch19-polity-203"),
    ("bengal", "ch16-polity-291"),
    ("latin-america", "ch29-polity-398"),
]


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


def set_card(path: Path, title: str, name_en: str, note: str) -> None:
    fm, body = load(path)
    fm["aliases"] = list(dict.fromkeys(list(fm.get("aliases") or []) + [fm.get("title")]))
    fm["title"] = title
    fm["name_en"] = name_en
    if note:
        fm["disambiguation"] = note
    fm["updated"] = "2026-11-27"
    fm["version"] = int(fm.get("version", 1)) + 1
    path.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=240) + "---\n" + body, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    print(f"renames={len(RENAMES)} merges={len(MERGES)}")
    if not args.apply:
        return 0
    helpers = merge_helpers()
    remap = {}
    for keep_slug, drop_slug in MERGES:
        keep_path = next(UNITS.glob(f"*/{keep_slug}.md"))
        drop_path = next(UNITS.glob(f"*/{drop_slug}.md"))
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
    for _, drop_slug in MERGES:
        drop_path = next(UNITS.glob(f"*/{drop_slug}.md"), None)
        if drop_path and drop_path.exists():
            drop_path.unlink()

    renamed = []
    for slug, (title, en, note) in RENAMES.items():
        path = next(UNITS.glob(f"*/{slug}.md"), None)
        if not path:
            continue
        set_card(path, title, en, note)
        renamed.append({"slug": slug, "title": title})
    OUT.write_text(json.dumps({"renamed": renamed, "merges": [{"keep": k, "drop": d} for k, d in MERGES]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("renamed", len(renamed), "merged", len(MERGES))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
