#!/usr/bin/env python3
"""audit_four_paper_duplicates.py — 四篇包豪斯文献候选与现有库的重复清单。"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
REPORT = BASE / "04-processing" / "reports" / "12-四篇包豪斯相关新文献-十七类知识元分类.md"
UNITS = BASE / "03-knowledge" / "units"
OUT_MD = BASE / "04-processing" / "reports" / "14-四篇包豪斯文献-重复候选清单.md"
OUT_JSON = BASE / "04-processing" / "reports" / "14-四篇包豪斯文献-重复候选清单.json"
TYPES = {"person","institution","place","polity","work","publication","term","procedure","event","carrier","device","period","movement","genre","symbol","series","infrastructure"}


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,.:：;；\-_/\\\s]", "", value)


def english(value: str) -> str:
    match = re.search(r"[A-Za-z][A-Za-z'’.\- ]{2,}", str(value or ""))
    return match.group(0).strip(" .-") if match else ""


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) or {}


def parse_report():
    rows = []
    paper = 0
    type_name = None
    for line in REPORT.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## 第\s*(\d+)\s*篇", line)
        if m:
            paper = int(m.group(1)); type_name = None; continue
        m = re.match(r"^###\s+(?:\d+\.\s*)?([a-z_]+)", line)
        if m and m.group(1) in TYPES:
            type_name = m.group(1); continue
        if line.startswith("### "):
            type_name = None; continue
        if not paper or not type_name or not line.startswith("|"):
            continue
        if re.match(r"^\|\s*-", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 6 or cells[0] in ("标准名", "名称", "—"):
            continue
        rows.append({"paper": paper, "type": type_name, "standard": cells[0], "alias": cells[1], "source": cells[4], "row": cells})
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    existing = {}
    units = []
    for path in UNITS.glob("*/*.md"):
        if path.name == "README.md":
            continue
        fm = load(path)
        units.append({"slug": path.stem, "type": fm.get("type"), "title": fm.get("title", ""), "en": fm.get("name_en", ""), "aliases": fm.get("aliases") or []})
        for value in [fm.get("title"), fm.get("name_en")] + list(fm.get("aliases") or []):
            if value:
                existing.setdefault((fm.get("type"), norm(value)), path.stem)

    rows = parse_report()
    groups = defaultdict(list)
    for row in rows:
        key = (row["type"], norm(row["standard"]))
        groups[key].append(row)
        en = english(row["alias"]) or english(row["standard"])
        if en:
            groups[(row["type"], norm(en))].append(row)

    output = []
    for row in rows:
        keys = {(row["type"], norm(row["standard"]))}
        en = english(row["alias"]) or english(row["standard"])
        if en:
            keys.add((row["type"], norm(en)))
        existing_slug = next((existing[k] for k in keys if k in existing), "")
        papers = sorted({x["paper"] for k in keys for x in groups.get(k, [])})
        duplicate_in_report = len(papers) > 1
        if existing_slug:
            action = "已有 KU：蒸馏时合并到此卡，不新建"
        elif duplicate_in_report:
            action = "跨篇重复：保留首次出现，其余候选行删除或合并来源"
        else:
            action = "保留"
        output.append({"standard": row["standard"], "type": row["type"], "papers": papers, "existing": existing_slug, "action": action, "source": row["source"]})

    seen = set(); unique = []
    for item in output:
        key = (item["type"], norm(item["standard"]))
        if key not in seen:
            seen.add(key); unique.append(item)
    summary = {
        "candidate_rows": len(rows),
        "unique_candidates": len(unique),
        "exists_in_library": sum(1 for x in unique if x["existing"]),
        "cross_paper_duplicates": sum(1 for x in unique if len(x["papers"]) > 1 and not x["existing"]),
        "new": sum(1 for x in unique if not x["existing"] and len(x["papers"]) == 1),
    }
    lines = ["# 四篇包豪斯文献：重复候选清单", "", "> 只读审计；不删除报告行、不删除 KU。", "",
             "## 摘要", "",
             f"- 候选行：{summary['candidate_rows']}",
             f"- 去重后候选：{summary['unique_candidates']}",
             f"- 已有 KU 可合并：{summary['exists_in_library']}",
             f"- 跨篇重复：{summary['cross_paper_duplicates']}",
             f"- 真正新增：{summary['new']}", "",
             "## 清单", "",
             "| 标准名 | 类型 | 出现篇 | 已有 KU | 建议 |", "|---|---|---|---|---|"]
    for item in sorted(unique, key=lambda x: (x["type"], x["standard"])):
        lines.append(f"| {item['standard']} | {item['type']} | {'、'.join(map(str, item['papers']))} | {item['existing'] or '—'} | {item['action']} |")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    OUT_JSON.write_text(json.dumps({"summary": summary, "items": unique}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
