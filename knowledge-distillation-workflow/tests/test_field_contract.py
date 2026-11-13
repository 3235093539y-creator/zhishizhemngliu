import tempfile
from pathlib import Path

from scripts.audit_repo import REQUIRED_FIELDS, field_contract_issues, load_field_schema
from scripts.migrate_ku_fields import migrate_text

BASE = Path(__file__).resolve().parents[1]


def _write_unit(root: Path, relative: str, frontmatter: str, body: str = "body\n") -> Path:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{frontmatter}---\n{body}", encoding="utf-8")
    return path


def test_schema_required_fields_match_audit_repo():
    schema = load_field_schema(BASE)
    assert schema["required"] == REQUIRED_FIELDS


def test_deprecated_field_is_reported_with_replacement():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = _write_unit(
            root,
            "03-knowledge/units/works/example.md",
            "title: 示例（Example）\n"
            "name_en: Example\n"
            "type: work\n"
            "title_zh: 示例\n",
        )
        issues = field_contract_issues([path], root)

    assert issues["error_count"] == 1
    assert issues["deprecated_fields"] == [{
        "file": "03-knowledge/units/works/example.md",
        "field": "title_zh",
        "replacement": "name_zh",
    }]


def test_source_count_mismatch_is_reported():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = _write_unit(
            root,
            "03-knowledge/units/works/example.md",
            "title: 示例（Example）\n"
            "name_en: Example\n"
            "type: work\n"
            "sources: []\n"
            "source_count: 1\n",
        )
        issues = field_contract_issues([path], root)

    assert issues["source_count_mismatch"] == [{
        "file": "03-knowledge/units/works/example.md",
        "declared": 1,
        "actual": 0,
    }]


def test_invalid_date_format_is_reported():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = _write_unit(
            root,
            "03-knowledge/units/works/example.md",
            "title: 示例（Example）\n"
            "name_en: Example\n"
            "type: work\n"
            "created: 2026/01/01\n",
        )
        issues = field_contract_issues([path], root)

    assert issues["invalid_dates"] == [{
        "file": "03-knowledge/units/works/example.md",
        "field": "created",
        "value": "2026/01/01",
    }]


def test_migration_unifies_names_and_is_idempotent():
    text = (
        "---\n"
        "name_original_language: English\n"
        "title_zh: 示例\n"
        "academic_translation_status: source_established\n"
        "---\n"
        "- **term_zh**: 术语\n"
    )
    migrated, changes = migrate_text(text)

    assert "language_original: en" in migrated
    assert "name_zh: 示例" in migrated
    assert "translation_status: source_established" in migrated
    assert "- **name_zh**: 术语" in migrated
    assert len(changes) == 4

    second, second_changes = migrate_text(migrated)
    assert second == migrated
    assert second_changes == []
