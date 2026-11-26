#!/usr/bin/env python3
"""merge_duplicate_units.py — 合并同义 KU、修正截断 name_en（一次性）。默认 dry-run。"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"

# (keep_slug, drop_slug)
MERGES = [
    ("dupont", "du-pont"),
    ("icdhds", "international-committee-for-design-history-and-design-studies"),
    ("frederick-winslow-taylor", "frederick-taylor"),
    ("alison-j-clarke", "alison-clarke"),
    ("fernand-braudel", "ferdinand-braudel"),
    ("herbert-simon", "herbert-a-simon"),
    ("j-christopher-jones", "jones"),
    ("jeffrey-l-meikle", "meikle"),
    ("john-a-walker", "walker"),
    ("philip-b-meggs", "philip-meggs"),
    ("bruno-mathsson", "bruno-matthson"),
    ("buckminster-fuller", "r-buckminster-fuller"),
    ("charles-t-coiner", "charles-coiner"),
    ("cyrus-mccormick-jr", "cyrus-mccormick"),
    ("kawai-kanjiro", "kawai-kanjir"),
    ("lord-beaverbrook", "beaverbrook"),
    ("designerly-ways-of-knowing", "designerly-ways-of-knowing-2"),
    ("sustainable-design", "sustainable-design-2"),
    ("culture-concept", "culture"),
    ("system-of-objects", "system-of-objects-2"),
    # 跨类型：保留主类型
    ("corporate-literature-2", "corporate-literature"),
    ("magazine-2", "magazine"),
    ("newspaper-2", "newspaper"),
    ("cultural-studies-3", "cultural-studies-2"),
    ("marxism-2", "marxism"),
    ("post-structuralism", "poststructuralism"),
]

NAME_EN_FIXES = {
    "dc-2": "Douglas DC-3", "dc": "Douglas DC-2",
    "la-2": "La-7", "la": "La-5",
    "mig-2": "MiG-3", "mig": "MiG-1",
    "mxy-2": "MXY-7", "mxy": "MXY-7 service entry",
    "scr-3": "SCR-536", "scr-4": "SCR-300", "scr-5": "SCR-625",
    "scr-2": "SCR-584", "scr": "SCR-720",
    "tb-2": "TB-3", "tb": "TB-1",
    "ki-2": "Kawasaki Ki-48", "ki": "Kawasaki Ki-45",
    "sm-2": "SM.93", "sm": "SM.79",
    "me-2": "Me 262 prototype manufacture", "me": "Messerschmitt Me 262",
    "gaz-2": "GAZ-64", "gaz-3": "GAZ-67",
    "hp-2": "75 HP", "hp": "75 HP cover",
    "rea-2": "Beall REA rural electrification poster",
    "a-c": "Cross A. C. 1984 paper", "a-c-2": "Cross A. C. 1986 paper",
}

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def find_unit(slug: str) -> Path:
    matches = list(UNITS.glob(f"*/{slug}.md"))
    if len(matches) != 1:
        raise SystemExit(f"slug {slug}: expected 1 file, found {len(matches)}")
    return matches[0]


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise SystemExit(f"no frontmatter: {path}")
    data = yaml.safe_load(match.group(1)) or {}
    body = text[match.end():]
    return data, body


def squash(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def merge_frontmatter(keep: dict, drop: dict, drop_rel: str, keep_rel: str) -> dict:
    out = dict(keep)
    for key, value in drop.items():
        if key not in out or out[key] in (None, "", [], {}):
            out[key] = value
    sources = list(keep.get("sources") or [])
    seen = {squash(x) for x in sources}
    for item in drop.get("sources") or []:
        if squash(item) not in seen:
            sources.append(item); seen.add(squash(item))
    out["sources"] = sources
    out["source_count"] = len(sources)
    relations = list(keep.get("relations") or [])
    seen_rel = {(x.get("target"), x.get("relation_type")) for x in relations if isinstance(x, dict)}
    for item in drop.get("relations") or []:
        if not isinstance(item, dict):
            continue
        item = dict(item)
        if item.get("target") == drop_rel:
            item["target"] = keep_rel
        key = (item.get("target"), item.get("relation_type"))
        if key not in seen_rel:
            relations.append(item); seen_rel.add(key)
    out["relations"] = relations
    for key in ("tags", "aliases"):
        merged = list(keep.get(key) or [])
        for value in drop.get(key) or []:
            if value not in merged:
                merged.append(value)
        out[key] = merged
    for extra in (drop.get("title"), drop.get("name_en")):
        if extra and extra != out.get("title") and extra not in out["aliases"]:
            out["aliases"].append(str(extra).strip('"'))
    out["updated"] = "2026-11-26"
    out["version"] = int(out.get("version", 1)) + 1
    return out


def merge_body(keep_body: str, drop_body: str) -> str:
    keep_desc = re.search(r"## 描述\n+(.*?)(?=\n## |\Z)", keep_body, re.S)
    drop_desc = re.search(r"## 描述\n+(.*?)(?=\n## |\Z)", drop_body, re.S)
    if drop_desc and (not keep_desc or len(keep_desc.group(1).strip()) < 40 or "按边界例举" in keep_desc.group(1)):
        if keep_desc:
            keep_body = keep_body[:keep_desc.start(1)] + drop_desc.group(1).strip() + "\n" + keep_body[keep_desc.end(1):]
        else:
            keep_body = "## 描述\n\n" + drop_desc.group(1).strip() + "\n\n" + keep_body
    keep_core = re.search(r"## 核心内容\n+(.*?)(?=\n## |\Z)", keep_body, re.S)
    drop_core = re.search(r"## 核心内容\n+(.*?)(?=\n## |\Z)", drop_body, re.S)
    if drop_core:
        bullets = [line for line in drop_core.group(1).splitlines() if line.strip().startswith("- **")]
        if keep_core:
            existing = keep_core.group(1)
            add = "\n".join(b for b in bullets if b not in existing)
            if add:
                keep_body = keep_body[:keep_core.end(1)] + existing.rstrip() + "\n" + add + "\n" + keep_body[keep_core.end(1):]
        else:
            keep_body = keep_body.rstrip() + "\n\n## 核心内容\n\n" + "\n".join(bullets) + "\n"
    return keep_body


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    changes = []
    for keep_slug, drop_slug in MERGES:
        keep_path, drop_path = find_unit(keep_slug), find_unit(drop_slug)
        keep_data, keep_body = load(keep_path)
        drop_data, drop_body = load(drop_path)
        keep_rel = f"{keep_path.parent.name}/{keep_path.name}"
        drop_rel = f"{drop_path.parent.name}/{drop_path.name}"
        merged = merge_frontmatter(keep_data, drop_data, drop_rel, keep_rel)
        body = merge_body(keep_body, drop_body)
        new_text = "---\n" + yaml.safe_dump(merged, allow_unicode=True, sort_keys=False, width=240) + "---\n" + body
        changes.append({"keep": keep_rel, "drop": drop_rel, "new_text": new_text})
    # D fixes
    fixes = []
    for slug, name_en in NAME_EN_FIXES.items():
        path = find_unit(slug)
        text = path.read_text(encoding="utf-8")
        new_text = re.sub(r"^name_en:.*$", f"name_en: {json.dumps(name_en, ensure_ascii=False)}", text, count=1, flags=re.M)
        if new_text != text:
            fixes.append({"slug": slug, "old": text.splitlines()[0], "new_name_en": name_en, "path": path, "new_text": new_text})

    print(f"merge groups: {len(changes)}, name_en fixes: {len(fixes)}")
    if not args.apply:
        print("dry-run; use --apply to write")
        return 0
    # write keepers, remap references, delete drops
    remap = {c["drop"]: c["keep"] for c in changes}
    for change in changes:
        (BASE / "03-knowledge" / "units" / change["keep"]).write_text(change["new_text"], encoding="utf-8")
    for path in UNITS.glob("*/*.md"):
        text = path.read_text(encoding="utf-8")
        new = text
        for drop, keep in remap.items():
            new = new.replace(drop, keep)
            new = new.replace("../" + drop, "../" + keep)
        if new != text:
            path.write_text(new, encoding="utf-8")
    for change in changes:
        drop_path = BASE / "03-knowledge" / "units" / change["drop"]
        if drop_path.exists():
            drop_path.unlink()
    for fix in fixes:
        fix["path"].write_text(fix["new_text"], encoding="utf-8")
    report = {"merges": [{"keep": c["keep"], "drop": c["drop"]} for c in changes], "name_en_fixes": {f["slug"]: f["new_name_en"] for f in fixes}}
    out = BASE / "04-processing" / "reports" / "duplicate-cleanup-2026-11-26.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("applied; report", out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
