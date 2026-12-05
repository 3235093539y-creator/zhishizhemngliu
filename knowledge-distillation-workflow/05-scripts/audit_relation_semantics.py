#!/usr/bin/env python3
"""audit_relation_semantics.py — 关系网语义审计（重复边/多类型/端点类型/证据/枢纽）。"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
INDEX = BASE / "03-knowledge" / "quality" / "relation-index.yml"
SCHEMA = BASE / ".agents" / "skills" / "01-intake" / "ingest" / "references" / "relation-types.yml"
OUT_MD = BASE / "04-processing" / "reports" / "relation-semantics-audit-2026-12-05.md"
OUT_JSON = BASE / "04-processing" / "reports" / "relation-semantics-audit-2026-12-05.json"

DOMAIN = {
    "authored_by": ({"publication"}, {"person"}),
    "author_of": ({"person"}, {"publication"}),
    "published_by": ({"publication"}, {"institution", "person"}),
    "publisher_of": ({"institution", "person"}, {"publication"}),
    "created_by": ({"work", "institution", "term", "procedure", "movement", "publication", "device", "genre", "series"}, {"person", "institution"}),
    "creator_of": ({"person", "institution"}, {"work", "institution", "term", "procedure", "movement", "publication", "device", "genre", "series"}),
    "located_at": ({"institution", "person", "work", "term", "publication", "event", "place", "polity"}, {"place", "polity"}),
    "location_of": ({"place", "polity"}, {"institution", "person", "work", "term", "publication", "event", "place", "polity"}),
    "occurred_at": ({"event"}, {"place", "polity", "period"}),
    "scene_of": ({"place", "polity", "period"}, {"event"}),
    "associated_institution": ({"person"}, {"institution", "polity"}),
    "influenced": ({"person", "movement", "institution", "term"}, {"person", "movement", "institution", "term"}),
    "introduced_by": ({"term", "procedure", "device", "institution", "publication"}, {"person"}),
    "introducer_of": ({"person"}, {"term", "procedure", "device", "institution", "publication"}),
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    rows = yaml.safe_load(INDEX.read_text(encoding="utf-8")) or []
    schema = yaml.safe_load(SCHEMA.read_text(encoding="utf-8")) or {}
    inverse = schema.get("inverse") or {}

    triples = Counter((r.get("source"), r.get("target"), r.get("relation_type")) for r in rows)
    duplicates = [{"source": k[0], "target": k[1], "relation_type": k[2], "count": v} for k, v in triples.items() if v > 1]

    pair_types = defaultdict(list)
    for r in rows:
        pair_types[(r.get("source"), r.get("target"))].append(r)
    multi = []
    for (source, target), items in pair_types.items():
        types = sorted({x.get("relation_type") for x in items})
        if len(types) < 2:
            continue
        inverse_same_direction = any(inverse.get(a) == b for a in types for b in types if a != b)
        multi.append({
            "source": source, "target": target, "types": types,
            "inverse_same_direction": inverse_same_direction,
            "sources": sorted({x.get("relation_source") for x in items}),
        })

    mismatches = []
    for r in rows:
        expected = DOMAIN.get(r.get("relation_type"))
        if not expected:
            continue
        st, tt = r.get("source_type"), r.get("target_type")
        if st not in expected[0] or tt not in expected[1]:
            mismatches.append({
                "source": r.get("source"), "target": r.get("target"),
                "relation_type": r.get("relation_type"),
                "source_type": st, "target_type": tt,
                "expected": [sorted(expected[0]), sorted(expected[1])],
                "relation_source": r.get("relation_source"),
            })

    missing_evidence = []
    for r in rows:
        if r.get("relation_source") != "explicit":
            continue
        if not (r.get("evidence_ref") or r.get("claim_id") or r.get("review_status") == "needs_evidence"):
            missing_evidence.append({
                "source": r.get("source"), "target": r.get("target"),
                "relation_type": r.get("relation_type"),
                "evidence": r.get("evidence"), "note": r.get("note"),
            })

    degree = Counter()
    for r in rows:
        degree[r.get("source")] += 1
        degree[r.get("target")] += 1
    hubs = [{"node": n, "degree": d} for n, d in degree.most_common(30) if d > 50]

    summary = {
        "edges": len(rows),
        "explicit": sum(1 for r in rows if r.get("relation_source") == "explicit"),
        "duplicate_triples": len(duplicates),
        "multi_type_pairs": len(multi),
        "inverse_same_direction": sum(1 for x in multi if x["inverse_same_direction"]),
        "type_mismatches": len(mismatches),
        "explicit_without_ref": len(missing_evidence),
        "hubs_gt50": len(hubs),
    }
    OUT_JSON.write_text(json.dumps({"summary": summary, "duplicates": duplicates, "multi_type": multi, "type_mismatches": mismatches, "explicit_without_ref": missing_evidence, "hubs": hubs}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# 关系网语义审计（2026-12-05）", "",
        "> 只读审计；不改关系。", "",
        "## 摘要", "",
        f"- 总边：{summary['edges']}；explicit：{summary['explicit']}",
        f"- 重复三元组：{summary['duplicate_triples']}",
        f"- 同对多关系：{summary['multi_type_pairs']}（其中同向 inverse：{summary['inverse_same_direction']}）",
        f"- 端点类型不匹配：{summary['type_mismatches']}",
        f"- explicit 缺 evidence_ref/claim_id：{summary['explicit_without_ref']}",
        f"- 高度 >50 节点：{summary['hubs_gt50']}", "",
        "## 重复三元组", "",
        "| source | target | relation | count |", "|---|---|---|---:|",
    ]
    for x in duplicates:
        lines.append(f"| {x['source']} | {x['target']} | {x['relation_type']} | {x['count']} |")
    lines += ["", "## 同对多关系（前 100）", "", "| source | target | types | same-direction inverse |", "|---|---|---|---|"]
    for x in multi[:100]:
        lines.append(f"| {x['source']} | {x['target']} | {'/'.join(x['types'])} | {'是' if x['inverse_same_direction'] else '否'} |")
    lines += ["", "## 端点类型不匹配（前 100）", "", "| source | target | relation | 实际类型 | 期望 |", "|---|---|---|---|---|"]
    for x in mismatches[:100]:
        lines.append(f"| {x['source']} | {x['target']} | {x['relation_type']} | {x['source_type']}→{x['target_type']} | {x['expected'][0]}→{x['expected'][1]} |")
    lines += ["", "## explicit 缺证据引用（前 100）", "", "| source | target | relation | evidence |", "|---|---|---|---|"]
    for x in missing_evidence[:100]:
        lines.append(f"| {x['source']} | {x['target']} | {x['relation_type']} | {x['evidence'] or ''} |")
    lines += ["", "## 高节点", "", "| node | degree |", "|---|---:|"]
    for x in hubs:
        lines.append(f"| {x['node']} | {x['degree']} |")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
