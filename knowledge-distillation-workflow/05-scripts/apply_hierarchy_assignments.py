#!/usr/bin/env python3
"""按已审 assignment 计划写回 KU 的层级字段（不依赖 Git）。

计划 schema: hierarchy-assignment-plan-v1
默认 dry-run；--apply 原子写回；--diff-output 与 --result 可选。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

try:
    from scripts._hierarchy_schema import ALLOWED_ROLES, DEFAULT_ROLE_BY_TYPE, HIERARCHY_KEYS
    from scripts.apply_topic_memberships import (
        PlanError,
        PlannedChange,
        atomic_apply,
        mutate_frontmatter,
        normalize_topic_path,
        normalize_unit_path,
        parse_frontmatter,
        render_hierarchy_block,
        resolve_topic_parent_theme,
        sha256_path,
        write_diff,
    )
except ModuleNotFoundError:
    from _hierarchy_schema import ALLOWED_ROLES, DEFAULT_ROLE_BY_TYPE, HIERARCHY_KEYS
    from apply_topic_memberships import (
        PlanError,
        PlannedChange,
        atomic_apply,
        mutate_frontmatter,
        normalize_topic_path,
        normalize_unit_path,
        parse_frontmatter,
        render_hierarchy_block,
        resolve_topic_parent_theme,
        sha256_path,
        write_diff,
    )

SCHEMA_VERSION = "hierarchy-assignment-plan-v1"
RESULT_VERSION = "hierarchy-assignment-result-v1"
THEME_CODE_RE = re.compile(r"^[A-Z]\.\d+$")


def load_plan(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise PlanError("计划必须是 YAML mapping")
    if data.get("schema_version") != SCHEMA_VERSION:
        raise PlanError(f"不支持的 schema_version: {data.get('schema_version')!r}")
    if not str(data.get("reviewed_by") or "").strip():
        raise PlanError("reviewed_by 不能为空")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(data.get("reviewed_at") or "")):
        raise PlanError("reviewed_at 必须是 YYYY-MM-DD")
    if data.get("existing_hierarchy_policy", "reject") != "reject":
        raise PlanError("本执行器只接受 existing_hierarchy_policy: reject")
    assignments = data.get("assignments")
    if not isinstance(assignments, list) or not assignments:
        raise PlanError("assignments 必须是非空 list")
    return data


def resolve_theme(base: Path, theme: str) -> dict:
    if not THEME_CODE_RE.fullmatch(theme):
        raise PlanError(f"Theme 代码无效：{theme!r}")
    directory = base / "03-knowledge" / "structure" / "themes"
    for path in directory.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        match = re.search(r"^theme_code:\s*(\S+)", text, re.MULTILINE)
        if match and match.group(1).strip() == theme:
            data, _, _ = parse_frontmatter(path)
            return data
    raise PlanError(f"Theme 不存在：{theme}")


def resolve_topic(base: Path, value: str) -> tuple[dict, str]:
    normalized = normalize_topic_path(value)
    directory = base / "03-knowledge" / "structure" / "topics"
    path = directory / Path(normalized).name
    if not path.exists():
        raise PlanError(f"Topic 不存在：{value}")
    data, _, _ = parse_frontmatter(path)
    parent_theme = resolve_topic_parent_theme(data)
    if not parent_theme:
        raise PlanError(f"Topic 缺少 parent_theme：{value}")
    return data, parent_theme


def normalize_memberships(base: Path, raw: list, primary_theme: str, role_in_theme: str) -> list[dict]:
    if not isinstance(raw, list) or not raw:
        raise PlanError("memberships 必须是非空 list")
    memberships: list[dict] = []
    seen: set[str] = set()
    for item in raw:
        if not isinstance(item, dict):
            raise PlanError("memberships[] 必须是 mapping")
        topic_value = str(item.get("topic") or "").strip()
        topic_ref = f"topics/{Path(normalize_topic_path(topic_value)).name}"
        if topic_ref in seen:
            raise PlanError(f"membership Topic 重复：{topic_ref}")
        seen.add(topic_ref)
        _, parent_theme = resolve_topic(base, topic_value)
        role = str(item.get("role") or role_in_theme).strip()
        if role not in ALLOWED_ROLES:
            raise PlanError(f"role 不在受控词表：{role}")
        primary = item.get("primary")
        if not isinstance(primary, bool):
            raise PlanError(f"membership primary 必须是 bool：{topic_ref}")
        membership = {"topic": topic_ref, "role": role, "primary": primary}
        if item.get("scope_note"):
            membership["scope_note"] = str(item["scope_note"]).strip()
        membership["_parent_theme"] = parent_theme
        memberships.append(membership)

    primaries = [item for item in memberships if item["primary"]]
    if len(primaries) != 1:
        raise PlanError("memberships 必须且只能有一个 primary")
    primary = primaries[0]
    if primary["role"] != role_in_theme:
        raise PlanError("primary membership role 必须等于 role_in_theme")
    if primary["_parent_theme"] != primary_theme:
        raise PlanError(
            f"primary membership 的 Topic 属于 {primary['_parent_theme']}，与 primary_theme {primary_theme} 不一致"
        )
    return memberships


def build_assignments(plan: dict, base: Path) -> list[PlannedChange]:
    changes: list[PlannedChange] = []
    seen_units: set[str] = set()
    for raw in plan["assignments"]:
        if not isinstance(raw, dict):
            raise PlanError("assignments[] 必须是 mapping")
        unit_value = str(raw.get("unit") or "").strip()
        unit = normalize_unit_path(unit_value)
        if unit in seen_units:
            raise PlanError(f"unit 重复：{unit}")
        seen_units.add(unit)
        path = base / unit
        if not path.exists():
            raise PlanError(f"unit 不存在：{unit}")

        data, _, _ = parse_frontmatter(path)
        present = sorted(HIERARCHY_KEYS.intersection(data) - {"primary_domain"})
        if present:
            raise PlanError(f"目标已有层级字段：{unit}: {present}")
        unit_type = str(data.get("type") or "").strip()
        if unit_type not in DEFAULT_ROLE_BY_TYPE:
            raise PlanError(f"unit type 无效：{unit}: {unit_type!r}")

        primary_theme = str(raw.get("primary_theme") or "").strip()
        theme_data = resolve_theme(base, primary_theme)
        dimension = primary_theme.split(".", 1)[0]
        if str(theme_data.get("primary_dimension") or "").strip() != dimension:
            raise PlanError(f"Theme {primary_theme} 的 dimension 不一致")
        role_in_theme = str(raw.get("role_in_theme") or DEFAULT_ROLE_BY_TYPE[unit_type]).strip()
        if role_in_theme not in ALLOWED_ROLES:
            raise PlanError(f"role_in_theme 不在受控词表：{role_in_theme}")

        memberships = normalize_memberships(
            base, raw.get("memberships") or [], primary_theme, role_in_theme
        )
        secondary_themes = sorted({
            item["_parent_theme"] for item in memberships
            if not item["primary"] and item["_parent_theme"] != primary_theme
        })
        declared_secondary = sorted(str(value) for value in (raw.get("secondary_themes") or []))
        if declared_secondary != secondary_themes:
            raise PlanError(
                f"secondary_themes 与次 membership 不一致：{unit}: "
                f"declared={declared_secondary}, derived={secondary_themes}"
            )

        clean_memberships = [
            {key: value for key, value in item.items() if not key.startswith("_")}
            for item in memberships
        ]
        scope_note = str(raw.get("scope_note") or "").strip()
        if not scope_note:
            scope_note = f"主挂载 {primary_theme}；跨切面关系与未决项见 assignment rationale。"
        block = render_hierarchy_block(
            domain="world-design-history",
            secondary_domains=[],
            primary_theme=primary_theme,
            secondary_themes=secondary_themes,
            role_in_theme=role_in_theme,
            memberships=clean_memberships,
            scope_note=scope_note,
        )
        before, after = mutate_frontmatter(
            path, block, f"'{plan['reviewed_at']}'", allow_existing=True
        )
        changes.append(PlannedChange(
            path=path,
            relative_path=unit,
            before=before,
            after=after,
        ))
    return changes


def build_result(plan: dict, changes: list[PlannedChange], base: Path, outcome: str) -> dict:
    return {
        "schema_version": RESULT_VERSION,
        "outcome": outcome,
        "reviewed_by": plan.get("reviewed_by"),
        "reviewed_at": plan.get("reviewed_at"),
        "assignments": len(plan["assignments"]),
        "changed": len(changes),
        "units": [
            {
                "unit": change.relative_path,
                "before_sha256": hashlib.sha256(change.before.encode("utf-8")).hexdigest().upper(),
                "after_sha256": hashlib.sha256(change.after.encode("utf-8")).hexdigest().upper(),
            }
            for change in changes
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--base-path", default=str(ROOT))
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--diff-output", type=Path)
    parser.add_argument("--result", type=Path)
    args = parser.parse_args()
    base = Path(args.base_path).resolve()

    try:
        plan = load_plan(args.plan)
        changes = build_assignments(plan, base)
    except PlanError as error:
        print(f"REJECTED: {error}")
        return 2

    print(f"assignments={len(plan['assignments'])} changed={len(changes)}")
    if args.diff_output:
        write_diff(changes, args.diff_output)
        print(f"diff: {args.diff_output}")
    if args.apply:
        atomic_apply(changes)
        print("applied")
    result = build_result(plan, changes, base, "applied" if args.apply else "dry_run")
    if args.result:
        args.result.parent.mkdir(parents=True, exist_ok=True)
        args.result.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"result: {args.result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
