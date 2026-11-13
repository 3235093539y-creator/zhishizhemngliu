#!/usr/bin/env python3
"""build_structure_index.py — 重建 03-knowledge/structure/_index.json。"""
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
STRUCTURE = BASE / "03-knowledge" / "structure"
OUT = STRUCTURE / "_index.json"
DIRS = ["domains", "dimensions", "themes", "civilizations", "cultures", "topics"]


def build_index(base: Path = BASE) -> dict:
    structure = base / "03-knowledge" / "structure"
    counts: dict[str, int] = {}
    nodes: list[dict] = []
    for dir_name in DIRS:
        directory = structure / dir_name
        files = sorted(directory.glob("*.md")) if directory.exists() else []
        files = [path for path in files if path.name != "README.md"]
        counts[dir_name] = len(files)
        for path in files:
            nodes.append({
                "slug": path.stem,
                "path": f"structure/{dir_name}/{path.name}",
                "node_type": dir_name,
            })
    return {"generated": date.today().isoformat(), "counts": counts, "nodes": nodes}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-path", default=str(BASE), help="项目根目录")
    args = parser.parse_args()
    base = Path(args.base_path).resolve()
    index = build_index(base)
    out = base / "03-knowledge" / "structure" / "_index.json"
    out.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"written: {out} ({index['counts']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
