#!/usr/bin/env python3
"""Dump existing KU registry (path/type/title/name_en) for batch dedup reference."""
import json
import pathlib

import yaml

BASE = pathlib.Path(__file__).resolve().parents[3]
root = BASE / "03-knowledge" / "units"
reg = []
for p in sorted(root.rglob("*.md")):
    if p.name in {".gitkeep", "README.md"}:
        continue
    text = p.read_text(encoding="utf-8")
    fm = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
    reg.append({
        "path": p.relative_to(root).as_posix(),
        "type": fm.get("type"),
        "title": fm.get("title"),
        "name_en": fm.get("name_en"),
    })
out = pathlib.Path(__file__).resolve().parent / "existing-ku-registry.json"
out.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(reg), "entries ->", out)
