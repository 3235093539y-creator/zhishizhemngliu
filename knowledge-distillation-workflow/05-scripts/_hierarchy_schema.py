"""Shared hierarchy constants for KU mount scripts."""
from __future__ import annotations

HIERARCHY_KEYS = {
    "primary_domain",
    "secondary_domains",
    "primary_dimension",
    "secondary_dimensions",
    "primary_theme",
    "secondary_themes",
    "primary_civilization",
    "primary_culture",
    "role_in_theme",
    "topic_memberships",
    "hierarchy_scope_note",
}

ALLOWED_ROLES = {
    "term_anchor",
    "representative_work",
    "key_person",
    "key_institution",
    "geographical_context",
    "civilization_context",
    "culture_context",
    "source_publication",
    "key_work",
    "key_publication",
    "procedure",
    "evidence_event",
    "historical_context",
    "counterexample",
    "boundary_case",
    "supporting_source",
    "contested_claim",
}

DEFAULT_ROLE_BY_TYPE = {
    "person": "key_person",
    "institution": "key_institution",
    "place": "geographical_context",
    "polity": "historical_context",
    "work": "key_work",
    "publication": "key_publication",
    "term": "term_anchor",
    "procedure": "procedure",
    "event": "evidence_event",
    "carrier": "representative_work",
    "device": "representative_work",
    "period": "historical_context",
    "movement": "term_anchor",
    "genre": "term_anchor",
    "symbol": "representative_work",
    "series": "evidence_event",
    "infrastructure": "historical_context",
}
