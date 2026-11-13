#!/usr/bin/env python3
"""migrate_ku_fields.py — 将 253 个 KU 的旧字段名迁移到字段规范 v2.1。

用法：
    python 05-scripts/migrate_ku_fields.py            # dry-run，只报告
    python 05-scripts/migrate_ku_fields.py --apply    # 写入并生成变更集

迁移内容：
- frontmatter 顶层键与正文 bullet 的字段名替换；
- language_original 的值 English -> en、中文 -> zh；
- 逐行替换，保持字段顺序与文件格式，不整体 dump YAML。

脚本幂等：第二次运行应报告 0 变更。
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
REPORT = BASE / "04-processing" / "reports" / "field-migration-v2.1.json"

RENAMES = {
    "name_original_language": "language_original",
    "title_original_language": "language_original",
    "title_zh": "name_zh",
    "term_zh": "name_zh",
    "academic_translation_status": "translation_status",
}

LANGUAGE_VALUES = {
    "English": "en",
    "english": "en",
    "中文": "zh",
    "Chinese": "zh",
    "chinese": "zh",
}

FRONTMATTER_KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)(\s*:\s*)(.*?)(\r?\n)?$")
BODY_BULLET_RE = re.compile(r"^(\s*-\s*\*\*)([A-Za-z_][A-Za-z0-9_]*)(\*\*\s*:\s*)(.*?)(\r?\n)?$")


def migrate_text(text: str) -> tuple[str, list[dict]]:
    lines = text.splitlines(keepends=True)
    changes: list[dict] = []
    in_frontmatter = False
    frontmatter_closed = False

    for index, line in enumerate(lines):
        stripped = line.strip()
        if not frontmatter_closed:
            if stripped == "---":
                if in_frontmatter:
                    frontmatter_closed = True
                else:
                    in_frontmatter = True
                continue
            if not in_frontmatter:
                continue
            match = FRONTMATTER_KEY_RE.match(line)
            if not match:
                continue
            key, separator, value, newline = match.groups()
            original_key = key
            new_value = value
            if key in RENAMES:
                key = RENAMES[key]
            if key == "language_original":
                plain = new_value.strip().strip("'\"")
                if plain in LANGUAGE_VALUES:
                    new_value = LANGUAGE_VALUES[plain]
            if key != original_key or new_value != value:
                lines[index] = f"{key}{separator}{new_value}{newline or ''}"
                changes.append({
                    "line": index + 1,
                    "from": f"{original_key}: {value}",
                    "to": f"{key}: {new_value}",
                    "kind": "frontmatter",
                })
            continue

        match = BODY_BULLET_RE.match(line)
        if match:
            prefix, key, separator, value, newline = match.groups()
            if key in RENAMES:
                new_key = RENAMES[key]
                lines[index] = f"{prefix}{new_key}{separator}{value}{newline or ''}"
                changes.append({
                    "line": index + 1,
                    "from": f"**{key}**:",
                    "to": f"**{new_key}**:",
                    "kind": "body",
                })

    return "".join(lines), changes


def iter_unit_files() -> list[Path]:
    return sorted(UNITS.glob("*/*.md"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="实际写入文件")
    args = parser.parse_args()

    files = [path for path in iter_unit_files() if path.name != "README.md"]
    report_files: list[dict] = []
    totals: dict[str, int] = {}

    for path in files:
        original = path.read_text(encoding="utf-8")
        migrated, changes = migrate_text(original)
        if not changes:
            continue
        report_files.append({
            "file": path.relative_to(BASE).as_posix(),
            "changes": changes,
        })
        for change in changes:
            totals[change["kind"]] = totals.get(change["kind"], 0) + 1
        if args.apply:
            path.write_text(migrated, encoding="utf-8")

    summary = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "dry_run": not args.apply,
        "schema_version": "2.1",
        "files_scanned": len(files),
        "files_changed": len(report_files),
        "changes": totals,
        "renames": RENAMES,
        "language_values": LANGUAGE_VALUES,
        "files": report_files,
    }

    if args.apply:
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"applied: {len(report_files)} files, {sum(totals.values())} changes")
        print(f"report: {REPORT}")
    else:
        print(f"dry-run: {len(report_files)} files, {sum(totals.values())} changes")
        for kind, count in sorted(totals.items()):
            print(f"  {kind}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
