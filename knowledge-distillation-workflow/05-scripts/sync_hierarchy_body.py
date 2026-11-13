#!/usr/bin/env python3
"""sync_hierarchy_body.py — 把 frontmatter 层级字段同步到正文 ## 在层级体系中的位置。"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
SECTION = "## 在层级体系中的位置"
FRONTMATTER_RE = re.compile(r"\A(?:﻿)?---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)


def render_section(data: dict) -> str:
    memberships = data.get("topic_memberships") or []
    rendered = "；".join(
        f"{item.get('topic')}（{item.get('role')}）"
        for item in memberships
        if isinstance(item, dict)
    ) or "待补"
    return "\n".join([
        SECTION,
        "",
        f"- primary_domain: {data.get('primary_domain', '')}",
        f"- primary_dimension: {data.get('primary_dimension', '')}",
        f"- primary_theme: {data.get('primary_theme', '')}",
        f"- topic_memberships: {rendered}",
        f"- role_in_theme: {data.get('role_in_theme', '')}",
        f"- scope_note: {data.get('hierarchy_scope_note', '')}",
        "",
        "",
    ])


def sync_text(text: str, *, only_placeholder: bool = True) -> tuple[str, bool]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return text, False
    data = yaml.safe_load(match.group(1)) or {}
    if not data.get("primary_dimension"):
        return text, False
    body = text[match.end():]
    section_match = re.search(rf"^{re.escape(SECTION)}\n(.*?)(?=^## |\Z)", body, re.MULTILINE | re.DOTALL)
    if not section_match:
        return text, False
    if only_placeholder and "待定" not in section_match.group(1):
        return text, False
    replacement = render_section(data)
    new_body = body[:section_match.start()] + replacement + body[section_match.end():]
    return text[:match.end()] + new_body, True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--all", action="store_true", help="同步所有 KU，不只占位符")
    args = parser.parse_args()

    changed = []
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        new_text, did = sync_text(text, only_placeholder=not args.all)
        if did:
            changed.append(path)
            if args.apply:
                path.write_text(new_text, encoding="utf-8")
    print(f"{'applied' if args.apply else 'dry-run'}: {len(changed)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
