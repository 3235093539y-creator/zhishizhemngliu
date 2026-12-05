#!/usr/bin/env python3
"""collect_wikidata_relations.py — 从 Wikidata claims 提取 KU 关系候选。"""
from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path

import requests
import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
API = "https://www.wikidata.org/w/api.php"
HEADERS = {"User-Agent": "Knowledge-Distillation/1.0"}

# property -> (target_type, relation_type)
PROPS = {
    "P108": ("institution", "associated_institution"),
    "P69": ("institution", "associated_institution"),
    "P50": ("person", "authored_by"),
    "P170": ("person", "created_by"),
    "P276": ("place", "located_at"),
    "P361": (None, "part_of"),
    "P155": (None, "predecessor_of"),
    "P156": (None, "successor_of"),
}


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) or {}


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[^\w一-鿿]+", "", value)


def api(params):
    params = {**params, "format": "json"}
    for attempt in range(3):
        try:
            response = requests.get(API, params=params, timeout=30, headers=HEADERS)
            if response.status_code == 200:
                return response.json()
        except Exception:
            pass
        time.sleep(1 + attempt)
    return {}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--new-yaml", nargs="*", type=Path, default=[])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=100)
    args = parser.parse_args()

    new = set()
    if args.all:
        rels = yaml.safe_load((BASE / "03-knowledge" / "quality" / "relation-index.yml").read_text(encoding="utf-8")) or []
        linked = {Path(r.get("source", "")).stem for r in rels if r.get("relation_type") != "member_of"}
        linked |= {Path(r.get("target", "")).stem for r in rels if r.get("relation_type") != "member_of"}
        new = None  # filled after units loaded
    for path in ([] if args.all else args.new_yaml):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for ku in data.get("kus") or []:
            new.add(ku.get("slug"))

    units = {}
    index = {}
    for path in UNITS.glob("*/*.md"):
        if path.name == "README.md":
            continue
        fm = load(path)
        units[path.stem] = {"type": fm.get("type"), "title": fm.get("title", ""), "en": fm.get("name_en", "")}
        for value in [fm.get("title"), fm.get("name_en")] + list(fm.get("aliases") or []):
            if value:
                base = re.split(r"（|\(", str(value))[0].strip()
                for key in {norm(value), norm(base)}:
                    if key:
                        index.setdefault((fm.get("type"), key), path.stem)

    if args.all:
        linked = {Path(r.get("source", "")).stem for r in rels if r.get("relation_type") != "member_of"}
        linked |= {Path(r.get("target", "")).stem for r in rels if r.get("relation_type") != "member_of"}
        new = {slug for slug in units if slug not in linked}
    targets = [
        slug for slug in sorted(new or [])
        if slug in units and units[slug]["type"] in {"person", "institution", "publication", "work"} and units[slug]["en"] and units[slug]["en"].strip().lower() != slug.lower()
    ]
    targets.sort(key=lambda s: ({"person": 0, "publication": 1, "work": 2, "institution": 3}[units[s]["type"]], s))
    targets = targets[: args.limit]

    rows = []
    for slug in targets:
        unit = units[slug]
        search = api({"action": "wbsearchentities", "search": unit["en"], "language": "en", "limit": 3})
        hit = None
        for item in search.get("search") or []:
            label = item.get("label") or ""
            if norm(label) == norm(unit["en"]) or norm(label) == norm(re.split(r"（|\(", unit["en"])[0]):
                hit = item; break
        if not hit:
            continue
        qid = hit["id"]
        entity = api({"action": "wbgetentities", "ids": qid, "props": "claims|labels", "languages": "en"})
        claims = (entity.get("entities", {}).get(qid, {}) or {}).get("claims", {})
        for prop, (target_type, relation_type) in PROPS.items():
            for claim in claims.get(prop) or []:
                value = ((claim.get("mainsnak") or {}).get("datavalue") or {}).get("value") or {}
                target_qid = value.get("id") if isinstance(value, dict) else None
                if not target_qid:
                    continue
                target_entity = api({"action": "wbgetentities", "ids": target_qid, "props": "labels", "languages": "en"})
                labels = ((target_entity.get("entities", {}).get(target_qid, {}) or {}).get("labels") or {}).get("en") or {}
                label = labels.get("value") or ""
                if not label:
                    continue
                base = re.split(r"（|\(", label)[0].strip()
                target = ""
                for key in {norm(label), norm(base)}:
                    if target_type:
                        target = index.get((target_type, key), "")
                    else:
                        target = index.get(("institution", key), "") or index.get(("person", key), "") or index.get(("place", key), "") or index.get(("work", key), "") or index.get(("publication", key), "")
                    if target:
                        break
                if not target or target == slug:
                    continue
                rows.append({
                    "source_slug": slug, "target_slug": target, "relation_type": relation_type,
                    "tier": "authority", "note": f"Wikidata {qid} {prop} {target_qid}（{label}）",
                    "evidence_quote": f"Wikidata {qid} claim {prop} → {target_qid}（{label}）",
                    "evidence_ref": f"https://www.wikidata.org/wiki/{qid}#{prop}",
                    "source_doc": "wikidata", "source_type": unit["type"],
                    "target_type": units[target]["type"], "method": f"wikidata:{prop}",
                })
        time.sleep(0.1)

    seen = set()
    unique = []
    for row in rows:
        key = (row["source_slug"], row["target_slug"], row["relation_type"])
        if key not in seen:
            seen.add(key); unique.append(row)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in unique) + ("\n" if unique else ""), encoding="utf-8")
    print(json.dumps({"scanned": len(targets), "candidates": len(unique)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
