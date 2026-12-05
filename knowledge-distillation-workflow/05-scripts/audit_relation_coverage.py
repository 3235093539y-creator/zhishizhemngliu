#!/usr/bin/env python3
"""audit_relation_coverage.py — 语义关系覆盖率与孤岛清单。"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
INDEX = BASE / "03-knowledge" / "quality" / "relation-index.yml"
OUT_MD = BASE / "04-processing" / "reports" / "relation-coverage-2026-12-05.md"
OUT_JSON = BASE / "04-processing" / "reports" / "relation-coverage-2026-12-05.json"


def load(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) or {} if match else {}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    relations = yaml.safe_load(INDEX.read_text(encoding="utf-8")) or []
    degree = Counter()
    semantic = Counter()
    for rel in relations:
        src, tgt = rel.get("source"), rel.get("target")
        degree[src] += 1; degree[tgt] += 1
        if rel.get("relation_type") != "member_of":
            semantic[src] += 1; semantic[tgt] += 1

    rows = []
    by_type = Counter()
    by_type_isolated = Counter()
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm = load(path)
        typ = fm.get("type", "unknown")
        ref = f"{path.parent.name}/{path.name}"
        by_type[typ] += 1
        item = {
            "slug": path.stem, "ref": ref, "type": typ, "title": fm.get("title", path.stem),
            "semantic_degree": semantic[ref], "total_degree": degree[ref],
            "has_description": bool(fm.get("description") or "## 描述" in path.read_text(encoding="utf-8")),
            "sources": len(fm.get("sources") or []),
        }
        if item["semantic_degree"] == 0:
            by_type_isolated[typ] += 1
        rows.append(item)

    isolated = [r for r in rows if r["semantic_degree"] == 0]
    isolated.sort(key=lambda x: (-x["sources"], x["type"], x["slug"]))
    summary = {
        "units": len(rows),
        "total_edges": len(relations),
        "semantic_edges": sum(1 for x in relations if x.get("relation_type") != "member_of"),
        "semantic_isolated": len(isolated),
        "by_type": dict(sorted(by_type.items())),
        "isolated_by_type": dict(sorted(by_type_isolated.items())),
        "isolated_with_sources": sum(1 for r in isolated if r["sources"] > 0),
    }
    OUT_JSON.write_text(json.dumps({"summary": summary, "isolated": isolated}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# 关系覆盖率审计（2026-12-05）", "",
        "> 语义关系 = 排除 `member_of` 的关系。只读审计。", "",
        "## 摘要", "",
        f"- KU：{summary['units']}",
        f"- 总边：{summary['total_edges']}；语义边：{summary['semantic_edges']}",
        f"- 语义度为 0：**{summary['semantic_isolated']}**",
        f"- 其中有 sources：{summary['isolated_with_sources']}", "",
        "## 按类型", "", "| 类型 | 总数 | 语义孤岛 |", "|---|---:|---:|",
    ]
    for typ in sorted(summary["by_type"]):
        lines.append(f"| {typ} | {summary['by_type'][typ]} | {summary['isolated_by_type'].get(typ, 0)} |")
    lines += ["", "## 语义孤岛（有来源，前 200）", "", "| 类型 | 标题 | slug | sources |", "|---|---|---|---:|"]
    for r in [x for x in isolated if x["sources"] > 0][:200]:
        lines.append(f"| {r['type']} | {r['title']} | {r['slug']} | {r['sources']} |")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
