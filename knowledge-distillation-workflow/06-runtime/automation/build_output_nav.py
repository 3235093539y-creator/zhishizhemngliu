#!/usr/bin/env python3
"""Build output-layer auxiliary artifacts for the stringing batch (2026-11-10).

1. Frozen 2D graph archive: knowledge-graph-2d.{html,json,js} + manifest
   (required by .agents/skills/09-display/knowledge-graph/references/data-schema.md
   and 05-scripts/audit_rule_drift.py check_knowledge_graph_version_contract).
2. Browse-navigation type index pages: 06-ui-preview/index/{persons,places,
   publications,works}.md (required by index-layering-contract.md; navigation
   layer only, never an authority).

Idempotent; run after build_knowledge_graph_data.py.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "06-ui-preview"
TODAY = "2026-11-10"

TYPE_DIRS = {"persons": "人物", "places": "地点", "publications": "出版物", "works": "作品"}


def canonical_bytes(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


def sha(path: Path) -> str:
    return "sha256:" + hashlib.sha256(canonical_bytes(path)).hexdigest()


def build_2d_archive() -> None:
    data = json.loads((OUT / "knowledge-graph-data.json").read_text(encoding="utf-8"))
    (OUT / "knowledge-graph-2d-data.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT / "knowledge-graph-2d-data.js").write_text(
        "window.KNOWLEDGE_GRAPH_2D_DATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8")

    stats = data.get("stats", {})
    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>世界设计史知识图谱 · 2D 归档版</title>
<script src="vendor/d3.v7.9.0.min.js"></script>
<style>
 body{margin:0;font:14px/1.5 -apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#f3f4f6;color:#111827}
 header{padding:10px 16px;background:#1e293b;color:#fff}
 header small{color:#94a3b8;margin-left:8px}
 #graph{width:100vw;height:calc(100vh - 46px);background:#f8fafc;cursor:grab}
 .node{stroke:#fff;stroke-width:1.5}
 .lbl{font-size:11px;fill:#111827}
 .link{stroke:#cbd5e1;stroke-width:1.2}
 footer{position:fixed;bottom:0;left:0;right:0;background:#e2e8f0;color:#334155;font-size:12px;padding:2px 12px}
</style>
</head>
<body>
<header><b>世界设计史知识图谱 · 2D 归档版</b><small>frozen archive — 主入口为 knowledge-graph.html</small></header>
<svg id="graph" xmlns="http://www.w3.org/2000/svg"></svg>
<footer>归档快照 __STATS__ · 生成于 __DATE__ · 全部知识元 tentative/source_backed，外部核验前不得视为确认事实</footer>
<script>
const DATA = window.KNOWLEDGE_GRAPH_2D_DATA || {nodes:[],links:[]};
const svg = d3.select('#graph');
const W = window.innerWidth, H = window.innerHeight - 46;
svg.attr('viewBox', [0,0,W,H]);
const g = svg.append('g');
svg.call(d3.zoom().scaleExtent([0.2,6]).on('zoom', e => g.attr('transform', e.transform)));
const nodes = DATA.nodes.map(n => Object.assign({}, n));
const links = (DATA.links||[]).map(l => Object.assign({}, l));
const sim = d3.forceSimulation(nodes)
  .force('link', d3.forceLink(links).id(d=>d.id).distance(80).strength(.3))
  .force('charge', d3.forceManyBody().strength(-260))
  .force('center', d3.forceCenter(W/2, H/2))
  .force('collide', d3.forceCollide(18));
g.append('g').selectAll('line').data(links).join('line').attr('class','link');
g.append('g').selectAll('circle').data(nodes).join('circle')
  .attr('class','node').attr('r', d => 5 + Math.min(10, (d.degree||1)))
  .attr('fill', d => d.color || '#94a3b8')
  .call(d3.drag().on('start',(e,d)=>{if(!e.active)sim.alphaTarget(.3).restart();d.fx=d.x;d.fy=d.y;})
               .on('drag',(e,d)=>{d.fx=e.x;d.fy=e.y;})
               .on('end',(e,d)=>{if(!e.active)sim.alphaTarget(0);d.fx=null;d.fy=null;}));
g.append('g').selectAll('text').data(nodes.filter(n=>(n.degree||0)>=3)).join('text')
  .attr('class','lbl').attr('dx',10).attr('dy',4).text(d=>d.title.split('（')[0]);
sim.on('tick', () => {
  g.selectAll('line').attr('x1',l=>l.source.x).attr('y1',l=>l.source.y).attr('x2',l=>l.target.x).attr('y2',l=>l.target.y);
  g.selectAll('circle').attr('cx',d=>d.x).attr('cy',d=>d.y);
  g.selectAll('text').attr('x',d=>d.x).attr('y',d=>d.y);
});
</script>
</body>
</html>
"""
    html = html.replace("__STATS__", f"{stats.get('total_nodes', 0)} 节点 / {stats.get('total_links', 0)} 关系")
    html = html.replace("__DATE__", TODAY)
    (OUT / "knowledge-graph-2d.html").write_text(html, encoding="utf-8")

    manifest = {
        "hash_mode": "sha256-lf-normalized-v1",
        "generated_at": TODAY,
        "note": "frozen 2D archive of the world-design-history graph; main entry is knowledge-graph.html",
        "sha256": {
            "knowledge-graph-2d.html": sha(OUT / "knowledge-graph-2d.html"),
            "knowledge-graph-2d-data.json": sha(OUT / "knowledge-graph-2d-data.json"),
            "knowledge-graph-2d-data.js": sha(OUT / "knowledge-graph-2d-data.js"),
        },
    }
    (OUT / "knowledge-graph-2d-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}
    try:
        import yaml
        return yaml.safe_load(m.group(1)) or {}
    except Exception:
        return {}


def build_type_nav() -> None:
    units = BASE / "03-knowledge" / "units"
    for dirname, zh in TYPE_DIRS.items():
        d = units / dirname
        entries = []
        if d.exists():
            for f in sorted(d.glob("*.md")):
                fm = parse_frontmatter(f.read_text(encoding="utf-8"))
                title = fm.get("title", f.stem)
                theme = fm.get("primary_theme", "")
                sub = fm.get("sub_type", "")
                rel_count = len(fm.get("relations") or [])
                entries.append((title, f"{dirname}/{f.name}", theme, sub, rel_count))
        lines = [
            f"# {zh}导航（{dirname}）", "",
            "> 浏览导航层：仅提供入口与概览，不承担事实裁决；权威状态以 `03-knowledge/units/` 与 `03-knowledge/quality/` 为准。",
            f"> 快照日期：{TODAY}；共 {len(entries)} 条。", "",
            "| 名称 | 层级主题 | 子类 | 关系数 | 文件 |",
            "|---|---|---|---:|---|",
        ]
        for (title, rel, theme, sub, rel_count) in entries:
            lines.append(f"| {title} | {theme} | {sub} | {rel_count} | [`{rel}`](../../03-knowledge/units/{rel}) |")
        lines.append("")
        (OUT / "index" / f"{dirname}.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    build_2d_archive()
    build_type_nav()
    print(json.dumps({
        "2d_archive": ["knowledge-graph-2d.html", "knowledge-graph-2d-data.json",
                       "knowledge-graph-2d-data.js", "knowledge-graph-2d-manifest.json"],
        "nav_pages": [f"{d}.md" for d in TYPE_DIRS],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
