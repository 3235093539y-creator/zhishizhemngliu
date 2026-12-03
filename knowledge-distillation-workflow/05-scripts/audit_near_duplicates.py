#!/usr/bin/env python3
"""audit_near_duplicates.py — 全库同类型近义/跨类型别名重叠候选。"""
from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
OUT_MD = BASE / "04-processing" / "reports" / "near-duplicate-audit-2026-12-03.md"
OUT_JSON = BASE / "04-processing" / "reports" / "near-duplicate-audit-2026-12-03.json"
CJK = re.compile(r"[一-鿿]")
TOKEN = re.compile(r"[a-z0-9]+")


def norm(value: str) -> str:
    value = str(value or "").lower()
    return re.sub(r"[《》“”\"'（）()\[\]【】、，,。.:：;；\-_/\\\s]", "", value)


def tokens(value: str) -> list[str]:
    return TOKEN.findall(str(value or "").lower())


def load(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(match.group(1)) or {} if match else {}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    args = parser.parse_args()
    units = []
    for path in sorted(UNITS.glob("*/*.md")):
        if path.name == "README.md":
            continue
        fm = load(path)
        keys = [fm.get("title", ""), fm.get("name_en", "")] + list(fm.get("aliases") or [])
        units.append({
            "slug": path.stem, "type": fm.get("type", ""), "title": fm.get("title", ""),
            "en": fm.get("name_en", ""), "aliases": list(fm.get("aliases") or []),
            "dis": fm.get("disambiguation", ""), "keys": [k for k in keys if k],
        })

    pairs = {}

    def add(a, b, reason):
        if a["slug"] == b["slug"]:
            return
        if a["slug"] > b["slug"]:
            a, b = b, a
        key = (a["slug"], b["slug"])
        pairs.setdefault(key, {"a": a, "b": b, "reasons": set()})
        pairs[key]["reasons"].add(reason)

    # A. 同类型精确键（title/name_en/aliases）
    by_key = defaultdict(list)
    for u in units:
        for k in {norm(x) for x in u["keys"] if norm(x)}:
            by_key[(u["type"], k)].append(u)
    for (typ, k), group in by_key.items():
        if len(group) < 2:
            continue
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                add(group[i], group[j], f"同类型同键:{k}")

    # B. 同类型中文包含
    for i, a in enumerate(units):
        na = norm(a["title"])
        if len(na) < 2 or not CJK.search(na):
            continue
        for b in units:
            if a["slug"] >= b["slug"] or a["type"] != b["type"]:
                continue
            nb = norm(b["title"])
            if len(nb) < 2 or not CJK.search(nb):
                continue
            short, long = (na, nb) if len(na) <= len(nb) else (nb, na)
            if len(short) >= 2 and short in long and len(short) / len(long) >= 0.5:
                add(a, b, f"同类型中文包含:{short}⊂{long}")

    # C. 同类型英文 token 近似
    for i, a in enumerate(units):
        if not a["en"] or a["slug"] in a["en"]:
            continue
        ta = tokens(a["en"])
        if len(ta) < 3:
            continue
        sa = set(ta)
        for b in units:
            if a["slug"] >= b["slug"] or a["type"] != b["type"]:
                continue
            if not b["en"] or b["slug"] in b["en"]:
                continue
            tb = tokens(b["en"])
            if len(tb) < 3 or (ta[0] != tb[0]):
                continue
            sb = set(tb)
            diff = len(sa ^ sb)
            jac = len(sa & sb) / len(sa | sb)
            if diff <= 1 and jac >= 0.8:
                add(a, b, f"同类型英文近似:{jac:.2f}")

    # D. 任一方 alias 命中另一方 title/name_en（跨类型也收）
    for a in units:
        akeys = {norm(x) for k in a["keys"] for x in (k,)}
        for b in units:
            if a["slug"] >= b["slug"]:
                continue
            bkeys = {norm(x) for k in b["keys"] for x in (k,)}
            hit = akeys & bkeys
            if hit:
                add(a, b, f"别名重叠:{sorted(hit)[0]}")

    rows = []
    for key, item in pairs.items():
        a, b = item["a"], item["b"]
        rows.append({
            "a": a["slug"], "b": b["slug"], "type_a": a["type"], "type_b": b["type"],
            "title_a": a["title"], "title_b": b["title"],
            "en_a": a["en"], "en_b": b["en"],
            "same_type": a["type"] == b["type"],
            "has_dis": bool(a["dis"] and b["dis"]),
            "reasons": sorted(item["reasons"]),
        })
    rows.sort(key=lambda x: (not x["same_type"], x["type_a"], x["a"], x["b"]))
    summary = {
        "units": len(units),
        "candidate_pairs": len(rows),
        "same_type_pairs": sum(1 for r in rows if r["same_type"]),
        "cross_type_pairs": sum(1 for r in rows if not r["same_type"]),
        "without_disambiguation": sum(1 for r in rows if not r["has_dis"]),
    }
    OUT_JSON.write_text(json.dumps({"summary": summary, "pairs": rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# 全库近义/别名重叠候选（2026-12-03）", "",
        "> 只读候选；不合并、不删除。",
        f"> 范围：{summary['units']} 个 KU；候选对 {summary['candidate_pairs']}。", "",
        "## 摘要", "",
        f"- 同类型候选对：{summary['same_type_pairs']}",
        f"- 跨类型候选对：{summary['cross_type_pairs']}",
        f"- 缺消歧：{summary['without_disambiguation']}", "",
        "## 同类型候选", "",
        "| A | B | 类型 | 标题 | 原因 |", "|---|---|---|---|---|",
    ]
    for r in rows:
        if not r["same_type"]:
            continue
        lines.append(f"| {r['a']} | {r['b']} | {r['type_a']} | {r['title_a']} / {r['title_b']} | {'；'.join(r['reasons'])} |")
    lines += ["", "## 跨类型候选", "", "| A | B | 类型 | 标题 | 原因 |", "|---|---|---|---|---|"]
    for r in rows:
        if r["same_type"]:
            continue
        lines.append(f"| {r['a']} | {r['b']} | {r['type_a']}/{r['type_b']} | {r['title_a']} / {r['title_b']} | {'；'.join(r['reasons'])} |")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
