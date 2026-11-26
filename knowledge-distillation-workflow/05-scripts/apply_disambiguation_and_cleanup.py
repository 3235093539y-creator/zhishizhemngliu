#!/usr/bin/env python3
"""apply_disambiguation_and_cleanup.py — C/D 级收尾：补 disambiguation、清理垃圾卡、修正占位字段。"""
from __future__ import annotations

import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "03-knowledge" / "units"
AUDIT = BASE / "04-processing" / "reports" / "duplicate-audit-2026-11-26.json"
REPORT = BASE / "04-processing" / "reports" / "duplicate-cleanup-2026-11-26.json"

JUNK = [
    "institutions/term-6.md",
    "persons/term.md",
    "polities/lm-2.md",
    "institutions/lm.md",
]

TITLE_FIXES = {
    "periods/the.md": ("1920 年代（1920s）", "1920s"),
    "periods/the-2.md": ("1960 年代（1960s）", "1960s"),
    "periods/the-3.md": ("1970 年代（1970s）", "1970s"),
    "periods/the-4.md": ("1980 年代（1980s）", "1980s"),
    "periods/the-5.md": ("1990 年代（1990s）", "1990s"),
    "periods/the-6.md": ("2000 年代（2000s）", "2000s"),
}
NAME_FIXES = {
    "periods/late.md": "late 19th century",
    "periods/late-2.md": "late 1980s",
    "persons/fran.md": "François Boucher",
    "persons/fran-2.md": "Francis Didot",
    "persons/fran-3.md": "Francis Ambrose Didot",
}

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def find(slug: str) -> Path:
    matches = list(UNITS.glob(f"*/{slug}.md"))
    return matches[0] if len(matches) == 1 else None


def add_disambiguation(path: Path, reason: str) -> bool:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        return False
    fm = match.group(1)
    line = f"disambiguation: {json.dumps(reason, ensure_ascii=False)}"
    if re.search(r"^disambiguation:\s*.*$", fm, re.M):
        fm = re.sub(r"^disambiguation:\s*.*$", line, fm, count=1, flags=re.M)
    else:
        fm = fm.rstrip() + "\n" + line
    path.write_text("---\n" + fm + "\n---\n" + text[match.end():], encoding="utf-8")
    return True


def fix_title(path: Path, title: str | None, name_en: str) -> None:
    text = path.read_text(encoding="utf-8")
    if title:
        text = re.sub(r"^title:.*$", f"title: {json.dumps(title, ensure_ascii=False)}", text, count=1, flags=re.M)
    text = re.sub(r"^name_en:.*$", f"name_en: {json.dumps(name_en, ensure_ascii=False)}", text, count=1, flags=re.M)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    data = json.loads(AUDIT.read_text(encoding="utf-8"))
    changed = []
    for group in data["groups"]:
        if group["tier"] not in {"C", "D"}:
            continue
        items = [x for x in group["items"] if find(x["slug"])]
        if len(items) < 2:
            continue
        for item in items:
            others = "；".join(f"{x['slug']}（{x['title']}）" for x in items if x["slug"] != item["slug"])
            if item["slug"] in {p.stem for p in (UNITS / item["path"]).parent.glob("*.md")}:
                reason = f"同名异指：本卡为 {item['title']}；同组另有 {others}，不是同一对象。"
                if group["tier"] == "D":
                    reason = f"同名缩写/字段相近：本卡为 {item['title']}；与同组 {others} 不是同一对象。"
                path = UNITS / item["path"]
                if add_disambiguation(path, reason):
                    changed.append(item["path"])
    for rel in JUNK:
        path = UNITS / rel
        if path.exists():
            path.unlink()
    for rel, (title, name_en) in TITLE_FIXES.items():
        path = UNITS / rel
        if path.exists():
            fix_title(path, title, name_en)
    for rel, name_en in NAME_FIXES.items():
        path = UNITS / rel
        if path.exists():
            fix_title(path, None, name_en)
    print(f"disambiguated {len(changed)} files; removed {len(JUNK)} junk; fixed {len(TITLE_FIXES)+len(NAME_FIXES)} fields")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
