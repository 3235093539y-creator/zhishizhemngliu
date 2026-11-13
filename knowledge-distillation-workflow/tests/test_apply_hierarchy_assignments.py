import tempfile
from pathlib import Path

import pytest
import yaml

from scripts.apply_hierarchy_assignments import (
    PlanError,
    build_assignments,
    load_plan,
)


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _fixture(root: Path) -> None:
    _write(root / "03-knowledge/structure/themes/a1-writing.md",
           "---\nnode_type: theme\ntheme_code: A.1\ntitle: 书写\nprimary_dimension: A\n---\n")
    _write(root / "03-knowledge/structure/topics/a1-topic.md",
           "---\nnode_type: topic\ntitle: 主题\nprimary_domain: world-design-history\nprimary_dimension: A\nparent_theme: A.1\n---\n")
    _write(root / "03-knowledge/units/terms/example.md",
           "---\ntitle: 示例（Example）\nname_en: Example\ntype: term\nsub_type: concept\n"
           "primary_domain: world-design-history\nupdated: '2026-01-01'\nversion: 1\n---\n\n## 描述\n\n示例。\n")


def _plan(unit: str = "03-knowledge/units/terms/example.md") -> dict:
    return {
        "schema_version": "hierarchy-assignment-plan-v1",
        "reviewed_by": "Test",
        "reviewed_at": "2026-11-13",
        "existing_hierarchy_policy": "reject",
        "assignments": [{
            "unit": unit,
            "primary_theme": "A.1",
            "role_in_theme": "term_anchor",
            "memberships": [
                {"topic": "topics/a1-topic.md", "role": "term_anchor", "primary": True},
            ],
            "scope_note": "测试主挂载。",
        }],
    }


def _load_plan_from(root: Path, plan: dict) -> dict:
    path = root / "plan.yml"
    path.write_text(yaml.safe_dump(plan, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return load_plan(path)


def test_valid_assignment_writes_hierarchy_fields():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root)
        plan = _load_plan_from(root, _plan())
        changes = build_assignments(plan, root)

    assert len(changes) == 1
    after = changes[0].after
    assert "primary_domain: world-design-history" in after
    assert "primary_theme: A.1" in after
    assert "topic: topics/a1-topic.md" in after
    assert "updated: '2026-11-13'" in after
    assert "version: 2" in after


def test_dry_run_does_not_modify_unit():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root)
        path = root / "03-knowledge/units/terms/example.md"
        before = path.read_text(encoding="utf-8")
        plan = _load_plan_from(root, _plan())
        build_assignments(plan, root)
        assert path.read_text(encoding="utf-8") == before


def test_unknown_topic_is_rejected():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root)
        plan_data = _plan()
        plan_data["assignments"][0]["memberships"][0]["topic"] = "topics/missing.md"
        plan = _load_plan_from(root, plan_data)
        with pytest.raises(PlanError, match="Topic 不存在"):
            build_assignments(plan, root)


def test_primary_theme_mismatch_is_rejected():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root)
        plan_data = _plan()
        plan_data["assignments"][0]["primary_theme"] = "B.1"
        plan = _load_plan_from(root, plan_data)
        with pytest.raises(PlanError):
            build_assignments(plan, root)


def test_invalid_role_is_rejected():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root)
        plan_data = _plan()
        plan_data["assignments"][0]["role_in_theme"] = "not_a_role"
        plan = _load_plan_from(root, plan_data)
        with pytest.raises(PlanError, match="role_in_theme"):
            build_assignments(plan, root)


def test_existing_hierarchy_fields_are_rejected():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _fixture(root)
        path = root / "03-knowledge/units/terms/example.md"
        path.write_text(
            path.read_text(encoding="utf-8").replace(
                "primary_domain: world-design-history\n",
                "primary_domain: world-design-history\nprimary_theme: A.1\n",
            ),
            encoding="utf-8",
        )
        plan = _load_plan_from(root, _plan())
        with pytest.raises(PlanError, match="已有层级字段"):
            build_assignments(plan, root)
