#!/usr/bin/env python3
"""apply_unit_candidates.py — 消费已审章节 YAML，写回 KU 并生成 compact-v4 包。

默认 --check 只校验；--apply 才写文件。
复用 06-runtime/automation/build_chapters_batch.py 的渲染与合并逻辑，
但增加 role 词表、必填字段、Topic 与关系目标校验。
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

import yaml

try:
    from scripts._relation_schema import RELATION_TYPES
except ModuleNotFoundError:
    from _relation_schema import RELATION_TYPES

BASE = Path(__file__).resolve().parents[1]
BUILDER_PATH = BASE / "06-runtime" / "automation" / "build_chapters_batch.py"
TODAY = "2026-11-17"
REVIEW_DUE = "2027-11-17"

ALLOWED_ROLES = {
    "term_anchor", "representative_work", "key_person", "key_institution",
    "geographical_context", "civilization_context", "culture_context",
    "source_publication", "key_work", "key_publication", "procedure",
    "evidence_event", "historical_context", "counterexample", "boundary_case",
    "supporting_source", "contested_claim",
}
VALID_THEMES = {"A.1", "B.1", "C.1", "D.1", "E.1"}


def load_builder():
    spec = importlib.util.spec_from_file_location("chapter_builder", BUILDER_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    module.TODAY = TODAY
    module.REVIEW_DUE = REVIEW_DUE
    return module


def validate_chapter(data: dict, root: Path, disk_slugs: set[str], batch_slugs: set[str]) -> list[str]:
    errors: list[str] = []
    meta = data["meta"]
    topic_dir = root / "03-knowledge" / "structure" / "topics"
    for ku in data.get("kus") or []:
        slug = ku.get("slug")
        is_new = slug not in disk_slugs
        label = f"{meta['doc_id']}:{slug}"
        if not ku.get("t"):
            errors.append(f"{label}: missing type")
        if not ku.get("title"):
            errors.append(f"{label}: missing title")
        if is_new:
            for field in ("en", "sub", "desc"):
                if not str(ku.get(field) or "").strip():
                    errors.append(f"{label}: new KU missing {field}")
            if not ku.get("src"):
                errors.append(f"{label}: new KU missing src")
        role = ku.get("role")
        if role not in ALLOWED_ROLES:
            errors.append(f"{label}: invalid role {role!r}")
        dim, theme = ku.get("dim"), ku.get("theme")
        if dim not in {"A", "B", "C", "D", "E"} or theme not in VALID_THEMES:
            errors.append(f"{label}: invalid dim/theme {dim}/{theme}")
        if theme and dim and not str(theme).startswith(str(dim)):
            errors.append(f"{label}: theme {theme} does not match dim {dim}")
        topics = ku.get("topics") or []
        if is_new and not topics:
            errors.append(f"{label}: new KU missing topics")
        for pair in topics:
            if not isinstance(pair, list) or len(pair) < 2:
                errors.append(f"{label}: invalid topic entry {pair!r}")
                continue
            topic_slug, topic_role = pair[0], pair[1]
            if not (topic_dir / f"{topic_slug}.md").exists():
                errors.append(f"{label}: unknown topic {topic_slug}")
            if topic_role not in ALLOWED_ROLES:
                errors.append(f"{label}: invalid topic role {topic_role!r}")
        for item in ku.get("rel") or []:
            if not isinstance(item, list) or len(item) < 2:
                errors.append(f"{label}: invalid relation {item!r}")
                continue
            target, relation_type = item[0], item[1]
            if relation_type not in RELATION_TYPES:
                errors.append(f"{label}: invalid relation type {relation_type!r}")
            if target not in disk_slugs and target not in batch_slugs:
                errors.append(f"{label}: unresolved relation target {target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("yaml", nargs="+", type=Path)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--result", type=Path)
    args = parser.parse_args()

    builder = load_builder()
    reg = builder.Registry()
    reg.load_disk()
    disk_slugs = set(reg.disk_fm)

    chapters = []
    batch_slugs = set()
    for path in args.yaml:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        chapters.append(data)
        batch_slugs.update(ku["slug"] for ku in data.get("kus") or [])

    errors = []
    for data in chapters:
        errors.extend(validate_chapter(data, BASE, disk_slugs, batch_slugs))
    if errors:
        print(json.dumps({"status": "rejected", "errors": errors}, ensure_ascii=False, indent=2))
        return 2

    for data in chapters:
        for ku in data.get("kus") or []:
            reg.register_yaml(ku)

    report = []
    for data in chapters:
        meta = data["meta"]
        dangling: list[str] = []
        kus_new: list[dict] = []
        kus_merged: list[str] = []
        for ku in data.get("kus") or []:
            slug = ku["slug"]
            if slug in reg.disk_fm:
                if args.apply:
                    if builder.merge_unit(slug, ku, meta, reg, dangling):
                        kus_merged.append(slug)
                else:
                    kus_merged.append(slug)
            else:
                text = builder.render_new_unit(ku, meta, reg, dangling)
                rel = f"03-knowledge/units/{builder.TYPE_DIR[ku['t']]}/{slug}.md"
                if args.apply:
                    path = BASE / rel
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text, encoding="utf-8")
                    reg.disk_fm[slug] = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
                    reg.disk_body[slug] = text.split("\n---\n", 1)[1]
                kus_new.append(ku)
        if args.apply:
            package_meta = {
                **meta,
                "blocks": data.get("blocks") or [],
                "semantic_units": data.get("semantic_units") or [],
                "kus": data.get("kus") or [],
            }
            builder.build_package(package_meta, kus_new, kus_merged, dangling)
        report.append({
            "doc_id": meta["doc_id"],
            "records": len(data.get("kus") or []),
            "new": len(kus_new),
            "merged": len(kus_merged),
            "dangling": dangling,
        })

    result = {"status": "applied" if args.apply else "checked", "chapters": report}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.result:
        args.result.parent.mkdir(parents=True, exist_ok=True)
        args.result.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
