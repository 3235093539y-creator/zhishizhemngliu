#!/usr/bin/env python3
"""collect_lcnaf_relations.py — 从 LCNAF MADS 记录提取机构地点/前身关系候选。"""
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
SUGGEST = "https://id.loc.gov/authorities/names/suggest2/"
HEADERS = {"Accept": "application/json", "User-Agent": "Knowledge-Distillation/1.0"}
MADS = "http://www.loc.gov/mads/rdf/v1#"


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) or {}


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[^\w一-鿿]+", "", value)


def label_of(uri: str) -> str:
    try:
        data = requests.get(uri + ".json", timeout=20, headers=HEADERS).json()
    except Exception:
        return ""
    labels = []
    for node in data:
        for key in (MADS + "authoritativeLabel", "http://www.w3.org/2004/02/skos/core#prefLabel", "http://www.w3.org/2000/01/rdf-schema#label"):
            values = node.get(key) or []
            for item in values:
                if isinstance(item, dict) and item.get("@value"):
                    labels.append(item["@value"])
    if not labels:
        return ""
    # RWO 记录常混入 "eurovocen" 等词表代码；取最长的可读标签
    return max(labels, key=len)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--new-yaml", nargs="*", type=Path, default=[])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()

    new = set()
    if args.all:
        rels = yaml.safe_load((BASE / "03-knowledge" / "quality" / "relation-index.yml").read_text(encoding="utf-8")) or []
        linked = {Path(r.get("source", "")).stem for r in rels if r.get("relation_type") != "member_of"}
        linked |= {Path(r.get("target", "")).stem for r in rels if r.get("relation_type") != "member_of"}
        new = None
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
    rows = []
    targets = [
        slug for slug in sorted(new or [])
        if slug in units and units[slug]["type"] in {"person", "institution"} and units[slug]["en"] and units[slug]["en"].strip().lower() != slug.lower()
    ]
    if args.limit:
        targets = targets[: args.limit]
    for slug in targets:
        unit = units.get(slug)
        if not unit or unit["type"] not in {"person", "institution"} or not unit["en"]:
            continue
        try:
            hits = requests.get(SUGGEST, params={"q": unit["en"], "count": 5}, timeout=20, headers=HEADERS).json().get("hits", [])
        except Exception:
            continue
        hit = None
        def key(label):
            parts = [x.strip() for x in str(label).split(",")]
            text = (parts[1] + " " + parts[0]) if len(parts) >= 2 else str(label)
            text = re.sub(r"\d{4}.*$", "", text).strip()
            return norm(text)
        for item in hits:
            if key(item.get("suggestLabel", "")) in {norm(unit["en"]), norm(re.split(r"（|\(", unit["en"])[0])}:
                hit = item
                break
        if not hit:
            continue
        uri = hit.get("uri")
        try:
            data = requests.get(uri + ".json", timeout=20, headers=HEADERS).json()
        except Exception:
            continue
        for node in data:
            for predicate, relation_type in ((MADS + "associatedLocale", "located_at"), (MADS + "hasEarlierEstablishedForm", "renamed_from")):
                for item in node.get(predicate) or []:
                    target_uri = item.get("@id") if isinstance(item, dict) else ""
                    if not target_uri or target_uri.startswith("_:"):
                        continue
                    label = label_of(target_uri)
                    if not label:
                        continue
                    base = re.split(r"（|\(", label)[0].strip()
                    target_type = "place" if relation_type == "located_at" else None
                    target = ""
                    for key in {norm(label), norm(base)}:
                        if target_type:
                            target = index.get((target_type, key), "")
                        else:
                            target = index.get(("institution", key), "") or index.get(("person", key), "") or index.get(("place", key), "")
                        if target:
                            break
                    if not target or target == slug:
                        continue
                    rows.append({
                        "source_slug": slug, "target_slug": target, "relation_type": relation_type,
                        "tier": "authority", "note": f"LCNAF: {label}", "evidence_quote": f"LCNAF {uri} → {predicate.split('#')[-1]} → {target_uri}（{label}）",
                        "evidence_ref": uri, "source_doc": "lcnaf", "source_type": unit["type"],
                        "target_type": units[target]["type"], "method": f"lcnaf:{predicate.split('#')[-1]}",
                    })
        time.sleep(0.2)

    seen = set()
    unique = []
    for row in rows:
        key = (row["source_slug"], row["target_slug"], row["relation_type"])
        if key not in seen:
            seen.add(key); unique.append(row)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in unique) + ("\n" if unique else ""), encoding="utf-8")
    print(json.dumps({"new_units": len(new), "candidates": len(unique)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
