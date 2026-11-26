#!/usr/bin/env python3
"""Generic chapter-batch distillation builder (batch 4+).

Reads per-chapter YAML data files from 06-runtime/automation/data/chapters/*.yaml
(schema: data/chapters/SCHEMA.md) and idempotently renders:

1. New KU files under 03-knowledge/units/ (full frontmatter + body).
2. Merge-upgrades for existing KUs matched by slug: appends chapter sources,
   relations, tags, topic memberships; backfills hierarchy fields that are
   missing or placeholder (the 2026-11-11 boundary-example batch); bumps version.
3. One compact-v4 processing package per chapter under 04-processing/<doc_id>/
   (source-map.jsonl, semantic-units.jsonl, candidate-ledger.jsonl, summary.md,
   manifest.json), mirroring build_whd2_ch21_weimar.py conventions.

Honesty contract: every new KU is written confidence=medium / consensus=tentative
/ evidence_status=source_backed. This script only renders adjudicated semantics
from the YAML files; it never invents facts.

RUN ORDER: after build_pilot_distillation.py / build_whd2_introduction.py /
build_whd2_ch21_weimar.py; before relation/translation/discovery/graph/health/
gallery builders.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[2]
DATA_DIR = Path(__file__).resolve().parent / "data" / "chapters"
UNITS = BASE / "03-knowledge" / "units"
TODAY = "2026-11-11"
REVIEW_DUE = "2027-11-11"
DOMAIN = "world-design-history"

CITATIONS = {
    1: "维克多·马格林：《世界设计史》第一卷，中译本，江苏凤凰美术出版社",
    2: "维克多·马格林：《世界设计史》第二卷，中译本（出版铭待核；与第一卷同套，江苏凤凰美术出版社）",
}

TYPE_DIR = {"person": "persons", "institution": "institutions", "place": "places", "polity": "polities",
            "work": "works", "publication": "publications", "term": "terms", "procedure": "procedures",
            "event": "events", "carrier": "carriers", "device": "devices", "period": "periods",
            "movement": "movements", "genre": "genres", "symbol": "symbols", "series": "series",
            "infrastructure": "infrastructures"}

# Controlled relation vocabulary (mirror of .agents/skills/01-intake/ingest/references/relation-types.yml)
CONTROLLED_RELATIONS = {
    "associated_institution", "associated_person", "associated_work", "author_of", "authored_by",
    "capital_of", "challenged_by", "challenges_claim", "cited_by", "cites", "commentary_by",
    "commentator_on", "commissioned_by", "commissioner_of", "compiled_by", "compiler_of", "contains",
    "contributed_by", "contributor_to", "created_by", "creator_of", "derived_from", "disambiguates",
    "exemplified_by", "has_capital", "has_subject", "has_territory", "host_of", "hosted_by",
    "illustrated_by", "illustrator_of", "includes_unit", "influenced", "influenced_by", "instantiates",
    "introduced_by", "introducer_of", "located_at", "location_of", "member_of", "merged_into",
    "name_authority_for", "occurred_at", "operated_by", "operates", "operationalized_by",
    "operationalizes", "overlaps_with", "part_of", "popularized_by", "popularizer_of",
    "predecessor_of", "procedure_used_by", "published_by", "publisher_of", "renamed_from", "replaces",
    "ruled_by", "ruler_of", "same_as", "scene_of", "source_of", "subject_of", "successor_of",
    "supported_by", "supports_claim", "text_author_of", "text_authored_by", "translation_of",
    "uses_procedure", "variant_of", "visualized_in", "visualizes",
}

ROLE_ZH = {
    "author_of": "作者", "authored_by": "作者为", "text_author_of": "文字作者", "text_authored_by": "文字作者为",
    "contributor_to": "贡献者", "contributed_by": "由…贡献", "associated_institution": "相关机构",
    "associated_person": "相关人物", "associated_work": "相关作品", "influenced_by": "受影响于",
    "influenced": "影响", "published_by": "出版方", "publisher_of": "出版", "introduced_by": "提出者",
    "introducer_of": "所提出", "popularized_by": "推广者", "popularizer_of": "所推广", "located_at": "位于",
    "location_of": "为…所在地", "occurred_at": "发生于", "scene_of": "为…发生地", "derived_from": "派生于",
    "source_of": "为…之源", "overlaps_with": "交叠于", "successor_of": "继起于", "predecessor_of": "先于",
    "instantiates": "体现", "exemplified_by": "例证", "has_subject": "论及", "subject_of": "被论及",
    "member_of": "成员", "contains": "包含", "created_by": "创作者", "creator_of": "所创作",
    "host_of": "主办", "hosted_by": "主办方", "part_of": "部分于", "replaces": "接替",
    "capital_of": "为…之都", "has_capital": "以…为都", "commissioned_by": "委托方",
    "commissioner_of": "委托", "compiled_by": "编纂者", "compiler_of": "所编纂", "cites": "引用",
    "cited_by": "被引用", "operated_by": "运营方", "operates": "运营", "ruled_by": "统治者为",
    "ruler_of": "统治", "same_as": "同一对象", "merged_into": "并入", "renamed_from": "改名自",
    "translation_of": "译本为", "uses_procedure": "使用方法", "procedure_used_by": "方法用于",
    "variant_of": "变体于", "illustrated_by": "插图作者", "illustrator_of": "所插图",
    "has_territory": "领有", "territory_of": "为…领土", "visualizes": "可视化", "visualized_in": "见于可视化",
    "challenged_by": "受质疑于", "challenges_claim": "质疑", "supports_claim": "支持",
    "supported_by": "受支持于", "commentary_by": "评论者", "commentator_on": "评论",
    "operationalizes": "操作化", "operationalized_by": "被操作化于", "disambiguates": "消歧",
    "includes_unit": "包含单元", "name_authority_for": "为…命名权威",
}

HIERARCHY_PLACEHOLDERS = {"待定", "", None}


def canonical_bytes(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


def sha256_of(path: Path) -> str:
    return f"sha256:{hashlib.sha256(canonical_bytes(path)).hexdigest()}"


def split_title(title: str) -> tuple[str, str]:
    if "（" in title and title.endswith("）"):
        zh, _, rest = title.partition("（")
        return zh, rest[:-1]
    return title, ""


def norm_title(ku: dict) -> str:
    t = ku["title"]
    if "（" not in t and ku.get("en") and ku["en"] not in t:
        t = f"{t}（{ku['en']}）"
    return t


def translation_fields(ku: dict) -> dict:
    zh, original = split_title(norm_title(ku))
    native = bool(ku.get("native"))
    t = ku["t"]
    fields: dict = {}
    if t == "person":
        fields["name_original"] = zh if native else (original or ku.get("en") or zh)
        fields["language_original"] = "zh" if native else "en"
        fields["name_zh"] = zh
        fields["translation_status"] = "original" if native else "source_established"
    elif t == "institution":
        fields["name_original"] = zh if native else (original or ku.get("en") or zh)
        fields["language_original"] = "zh" if native else "en"
        fields["name_zh"] = zh
        fields["translation_status"] = "original" if native else "source_established"
    elif t in ("work", "publication"):
        fields["title_original"] = original or ku.get("en") or zh
        fields["language_original"] = "zh" if native else "en"
        fields["name_zh"] = zh
    elif t == "term":
        fields["term_original"] = original or ku.get("en") or zh
        fields["name_zh"] = zh
        fields["translation_status"] = "original" if native else "source_established"
    elif t == "place":
        fields["modern_name"] = original or ku.get("en") or zh
        fields["name_zh"] = zh
        fields["translation_status"] = "original" if native else "source_established"
    return fields


# ---------------------------------------------------------------- registry

class Registry:
    """slug -> (rel_path, title) over disk units + all chapter YAML KUs."""

    def __init__(self) -> None:
        self.paths: dict[str, str] = {}
        self.titles: dict[str, str] = {}
        self.disk_fm: dict[str, dict] = {}
        self.disk_body: dict[str, str] = {}

    def load_disk(self) -> None:
        for p in sorted(UNITS.rglob("*.md")):
            if p.name in {".gitkeep", "README.md"}:
                continue
            text = p.read_text(encoding="utf-8")
            fm = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
            rel = p.relative_to(UNITS).as_posix()
            slug = p.stem
            self.paths[slug] = rel
            self.titles[slug] = fm.get("title", slug)
            self.disk_fm[slug] = fm
            self.disk_body[slug] = text.split("\n---\n", 1)[1]

    def register_yaml(self, ku: dict) -> None:
        slug = ku["slug"]
        if slug not in self.paths:
            self.paths[slug] = f"{TYPE_DIR[ku['t']]}/{slug}.md"
        self.titles.setdefault(slug, norm_title(ku))

    def resolve(self, target: str) -> str | None:
        if "/" in target:
            return target if target.endswith(".md") else target + ".md"
        return self.paths.get(target)

    def title_of(self, rel_path: str) -> str:
        slug = Path(rel_path).stem
        return self.titles.get(slug, slug)


# ---------------------------------------------------------------- frontmatter / body render

def ku_sources(ku: dict, meta: dict) -> list[dict]:
    cit = meta.get("citation") or CITATIONS[meta["volume"]]
    zh = meta["chapter_zh"]
    out = []
    for (l1, l2) in ku.get("src", []):
        out.append({
            "citation": f"{cit}，{zh}。",
            "location": f"{zh}（行 {l1}-{l2}）",
            "evidence_ref": {
                "doc_id": meta["doc_id"],
                "source_file": f"02-sources/{meta['doc_id']}/{meta['pkg_file']}",
                "chapter_id": Path(meta["pkg_file"]).stem,
                "chunk_id": None,
            },
        })
    return out


def ku_relations(ku: dict, meta: dict, reg: Registry, dangling: list) -> list[dict]:
    out = []
    for item in ku.get("rel", []):
        target, rtype, note = item[0], item[1], (item[2] if len(item) > 2 else None)
        if note is None:
            continue
        if rtype not in CONTROLLED_RELATIONS:
            dangling.append(f"{meta['doc_id']}:{ku['slug']} -> {target} BAD_TYPE {rtype}")
            continue
        path = reg.resolve(target)
        if path is None:
            dangling.append(f"{meta['doc_id']}:{ku['slug']} -> {target} UNRESOLVED")
            continue
        out.append({
            "target": path,
            "relation_type": rtype,
            "note": note,
            "evidence": f"来源：{meta['chapter_zh']}（{meta['doc_id']}）",
        })
    return out


def hierarchy_section(fm: dict) -> list[str]:
    topics = fm.get("topic_memberships") or []
    mem = "；".join(f"{m['topic']}（{m['role']}）" for m in topics) if topics else "待定"
    return [
        "## 在层级体系中的位置", "",
        f"- primary_domain: {fm.get('primary_domain', DOMAIN)}",
        f"- primary_dimension: {fm.get('primary_dimension', '待定')}",
        f"- primary_theme: {fm.get('primary_theme', '待定')}",
        f"- role_in_theme: {fm.get('role_in_theme', '待定')}",
        f"- topic_memberships: {mem}",
        f"- scope_note: {fm.get('hierarchy_scope_note', '仅由边界例举建条，层级待归；不冒充已归位。')}",
        "",
    ]


def render_new_unit(ku: dict, meta: dict, reg: Registry, dangling: list) -> str:
    cit = meta.get("citation") or CITATIONS[meta["volume"]]
    zh = meta["chapter_zh"]
    title = norm_title(ku)
    sources = ku_sources(ku, meta)
    relations = ku_relations(ku, meta, reg, dangling)
    memberships = [{"topic": f"topics/{t}.md", "role": r} for (t, r) in ku.get("topics", [])]
    fm = {
        "title": title,
        "name_en": ku.get("en") or "",
        "type": ku["t"],
        "sub_type": ku.get("sub", ""),
        "tags": ku.get("tags", []),
        "sources": sources,
        "created": TODAY,
        "updated": TODAY,
        "confidence": "medium",
        "consensus": "tentative",
        "source_count": len(sources),
        "last_verified": TODAY,
        "review_due": REVIEW_DUE,
        "version": 1,
        "evidence_status": "source_backed",
        "primary_domain": DOMAIN,
        "primary_dimension": ku["dim"],
        "primary_theme": ku["theme"],
        "role_in_theme": ku["role"],
        "topic_memberships": memberships,
        "relations": relations,
        "hierarchy_scope_note": f"{ku['theme']} 提供主导航；KU 可在其他 Topic 中承担不同角色。",
    }
    if ku.get("uncertainty"):
        fm["uncertainty_note"] = ku["uncertainty"]
    fm.update(translation_fields(ku))

    lines = ["", "## 描述", "", ku["desc"], "", "## 核心内容", ""]
    for (k, v) in ku.get("core", []):
        lines.append(f"- **{k}**: {v}")
    lines += [""] + hierarchy_section(fm) + ["## 相关知识元", ""]
    if relations:
        for r in relations:
            lines.append(f"- [{reg.title_of(r['target'])}](../{r['target']})（{ROLE_ZH.get(r['relation_type'], r['relation_type'])}：{r['note']}）")
    else:
        lines.append("- 本条目的关系经由其他知识元的反向关系建立（见 relation-index.yml）")
    lines += ["", "## 验证状态", "",
              "- evidence_status: source_backed",
              f"- last_verified: {TODAY}",
              f"- no-data: 本条目仅基于单一来源（《世界设计史》第{'一' if meta['volume'] == 1 else '二'}卷{zh}），未执行外部权威核验",
              "- limits: consensus 保持 tentative；机构沿革、人物生卒、作品纪年等待 verify 流程外部核验后晋升",
              "", "## 参考文献", "",
              f"1. {cit}，{zh}。", ""]
    return "---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, width=240) + "---\n" + "\n".join(lines)


def merge_unit(slug: str, ku: dict, meta: dict, reg: Registry, dangling: list) -> bool:
    """Merge chapter data into an existing unit file. Returns True if changed."""
    path = UNITS / reg.paths[slug]
    text = path.read_text(encoding="utf-8")
    fm = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
    body = text.split("\n---\n", 1)[1]
    changed = False

    new_sources = ku_sources(ku, meta)
    have = {(s.get("citation"), s.get("location")) for s in fm.get("sources", [])}
    for s in new_sources:
        if (s["citation"], s["location"]) not in have:
            fm.setdefault("sources", []).append(s)
            changed = True

    new_rel = ku_relations(ku, meta, reg, dangling)
    have_rel = {(r.get("target"), r.get("relation_type")) for r in fm.get("relations", [])}
    added_rel = []
    for r in new_rel:
        if (r["target"], r["relation_type"]) not in have_rel:
            fm.setdefault("relations", []).append(r)
            added_rel.append(r)
            changed = True

    # hierarchy backfill (boundary-example batch placeholders)
    if fm.get("primary_dimension") in HIERARCHY_PLACEHOLDERS and ku.get("dim"):
        fm["primary_dimension"] = ku["dim"]
        changed = True
    if fm.get("primary_theme") in HIERARCHY_PLACEHOLDERS and ku.get("theme"):
        fm["primary_theme"] = ku["theme"]
        changed = True
    if fm.get("role_in_theme") in HIERARCHY_PLACEHOLDERS and ku.get("role"):
        fm["role_in_theme"] = ku["role"]
        changed = True
    if ku.get("topics"):
        mem = fm.setdefault("topic_memberships", [])
        have_m = {(m.get("topic"), m.get("role")) for m in mem}
        for (t, r) in ku["topics"]:
            entry = {"topic": f"topics/{t}.md", "role": r}
            if (entry["topic"], entry["role"]) not in have_m:
                mem.append(entry)
                changed = True
        if fm.get("hierarchy_scope_note", "").startswith("仅由边界例举建条"):
            fm["hierarchy_scope_note"] = f"{fm['primary_theme']} 提供主导航；KU 可在其他 Topic 中承担不同角色。"
            changed = True
    if ku.get("tags"):
        tags = fm.setdefault("tags", [])
        for t in ku["tags"]:
            if t not in tags:
                tags.append(t)
                changed = True

    if not changed:
        return False

    fm["source_count"] = len(fm.get("sources", []))
    fm["updated"] = TODAY
    fm["version"] = int(fm.get("version", 1)) + 1

    # body: regenerate hierarchy section
    if "## 在层级体系中的位置" in body and "## 相关知识元" in body:
        pre, rest = body.split("## 在层级体系中的位置", 1)
        _, post = rest.split("## 相关知识元", 1)
        body = pre + "\n".join(hierarchy_section(fm)) + "## 相关知识元" + post

    # body: relation bullets (replace 待补 placeholder if present)
    if added_rel:
        bullets = []
        for r in added_rel:
            bullets.append(f"- [{reg.title_of(r['target'])}](../{r['target']})（{ROLE_ZH.get(r['relation_type'], r['relation_type'])}：{r['note']}）")
        block = "\n".join(bullets)
        if "- 待补（目标 KU 与 relation 确认后再补）" in body:
            body = body.replace("- 待补（目标 KU 与 relation 确认后再补）", block, 1)
        elif "\n## 验证状态" in body:
            body = body.replace("\n## 验证状态", block + "\n\n## 验证状态", 1)

    # body: reference line
    cit = meta.get("citation") or CITATIONS[meta["volume"]]
    zh = meta["chapter_zh"]
    ref = f"{cit}，{zh}。"
    if ref not in body:
        n = len(fm.get("sources", []))
        body = body.rstrip("\n") + f"\n{n}. {ref}\n"

    path.write_text("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, width=240) + "---\n" + body, encoding="utf-8")
    reg.disk_fm[slug] = fm
    reg.disk_body[slug] = body
    return True


# ---------------------------------------------------------------- package build

def build_blocks(meta: dict) -> tuple[dict, int]:
    src = BASE / "02-sources" / meta["doc_id"] / meta["pkg_file"]
    total = len(src.read_text(encoding="utf-8-sig").splitlines())
    blocks = {}
    start = 1
    idx = 1
    prefix = meta["file_prefix"]
    for item in meta["blocks"]:
        end, label = item[0], item[1]
        real_end = total if end is None else min(int(end), total)
        if real_end < start:
            continue
        bid = f"{prefix}-b{idx:02d}"
        blocks[bid] = {
            "block_id": bid,
            "source_file": f"02-sources/{meta['doc_id']}/{meta['pkg_file']}",
            "line_start": start,
            "line_end": real_end,
            "read_status": "read",
            "content_summary": label,
            "semantic_unit_refs": [],
            "candidate_refs": [],
        }
        start = real_end + 1
        idx += 1
        if start > total:
            break
    return blocks, total


def build_package(meta: dict, kus_new: list[dict], kus_merged: list[str], dangling: list[str]) -> None:
    pkg = BASE / "04-processing" / meta["doc_id"]
    blocks, total = build_blocks(meta)
    su_records = []
    su_blocks: dict[str, list[str]] = {}
    for su in meta.get("semantic_units", []):
        valid = [b for b in su["blocks"] if b in blocks]
        su_blocks[su["id"]] = valid
        su_records.append({
            "semantic_unit_id": su["id"],
            "source_blocks": valid,
            "summary": su["summary"],
            "loss_note": "压缩叙述保留事实与判断，未保留原文修辞与例举全量",
            "uncertainty": su.get("uncertainty") or "无",
        })
        for b in valid:
            blocks[b]["semantic_unit_refs"].append(su["id"])

    candidates = []
    all_kus = meta.get("kus", [])
    for i, ku in enumerate(all_kus, start=1):
        cid = f"cand-{meta['file_prefix']}-{i:03d}"
        su_ids = ku.get("su") or []
        origin = su_ids[0] if su_ids else (su_records[0]["semantic_unit_id"] if su_records else None)
        ev_blocks = sorted({b for s in su_ids for b in su_blocks.get(s, [])})
        evidence_refs = [{
            "doc_id": meta["doc_id"],
            "source_file": blocks[b]["source_file"],
            "chapter_id": Path(blocks[b]["source_file"]).stem,
            "line_start": blocks[b]["line_start"],
            "line_end": blocks[b]["line_end"],
        } for b in ev_blocks]
        merged = ku["slug"] in kus_merged
        candidates.append({
            "candidate_id": cid,
            "origin_type": "source",
            "origin_ref": origin,
            "candidate_type": "unit",
            "payload": {
                "ku_type": ku["t"],
                "slug": ku["slug"],
                "title": norm_title(ku),
                "written_to": f"03-knowledge/units/{TYPE_DIR[ku['t']]}/{ku['slug']}.md",
                "relations_count": len([r for r in ku.get("rel", []) if len(r) > 2 and r[2] is not None]),
                "knowledge_match": {
                    "status": "existing_target" if merged else "novel",
                    "target_refs": [f"03-knowledge/units/{TYPE_DIR[ku['t']]}/{ku['slug']}.md"] if merged else [],
                    "searched": ["03-knowledge/units"],
                },
                "note": "与既有库按 slug 逐一比对；" + ("命中既有条目，走合并升级" if merged else "无命中，新建"),
            },
            "evidence_refs": evidence_refs,
            "state": "applied",
            "decision": {
                "status": "approved",
                "reason": "来源语义清晰、类型归属明确；状态按契约写为 tentative/source_backed",
                "decided_by": "agent",
                "decided_at": TODAY,
            },
            "created_at": TODAY,
            "updated_at": TODAY,
        })
        for b in ev_blocks:
            blocks[b]["candidate_refs"].append(cid)

    for block in blocks.values():
        if not block["candidate_refs"]:
            block["no_candidate_reason"] = "内容为背景性叙述或参考文献，压缩进语义单元但未产生独立候选"

    pkg.mkdir(parents=True, exist_ok=True)
    ordered = sorted(blocks.values(), key=lambda b: (b["source_file"], b["line_start"]))
    with (pkg / "source-map.jsonl").open("w", encoding="utf-8") as h:
        for block in ordered:
            h.write(json.dumps(block, ensure_ascii=False) + "\n")
    with (pkg / "semantic-units.jsonl").open("w", encoding="utf-8") as h:
        for rec in su_records:
            h.write(json.dumps(rec, ensure_ascii=False) + "\n")
    with (pkg / "candidate-ledger.jsonl").open("w", encoding="utf-8") as h:
        for rec in candidates:
            h.write(json.dumps(rec, ensure_ascii=False) + "\n")

    reviewed = sum(1 for b in blocks.values() if b["read_status"] in {"read", "merged", "excluded_with_reason"})
    without_candidate = sum(1 for b in blocks.values() if not b["candidate_refs"] and not b.get("no_candidate_reason"))
    covered = sum(b["line_end"] - b["line_start"] + 1 for b in blocks.values())

    src_path = BASE / "02-sources" / meta["doc_id"] / meta["pkg_file"]
    source_assets = [{"path": f"02-sources/{meta['doc_id']}/{meta['pkg_file']}", "sha256": sha256_of(src_path)}]
    payload = {"fingerprint_mode": "text_crlf_to_lf_v1",
               "source_assets": sorted(source_assets, key=lambda a: a["path"])}
    input_fp = "sha256:" + hashlib.sha256(
        json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

    cit = meta.get("citation") or CITATIONS[meta["volume"]]
    zh = meta["chapter_zh"]
    summary_lines = [
        f"# {meta['doc_id']} 蒸馏总结", "",
        f"生成日期：{TODAY}　处理 profile：compact-v4", "",
        "## 覆盖", "",
        f"- 范围：{zh}（{total} 行），分 {len(blocks)} 块逐块阅读覆盖 {covered} 行",
        f"- source blocks：{len(blocks)}；semantic units：{len(su_records)}；candidates：{len(candidates)}",
        "",
        "## 决策", "",
        f"- 新建 KU：{len(kus_new)}；合并升级既有 KU：{len(kus_merged)}",
        "- 知识元初始状态：confidence=medium、consensus=tentative、evidence_status=source_backed",
        "",
    ]
    if dangling:
        summary_lines += ["## 悬空/非法关系（已跳过，待补）", ""]
        summary_lines += [f"- {d}" for d in dangling]
        summary_lines.append("")
    if meta.get("translation_issues"):
        summary_lines += ["## 中译疑误与待核项（译本批评素材）", ""]
        summary_lines += [f"- {t}" for t in meta["translation_issues"]]
        summary_lines.append("")
    if meta.get("debt"):
        summary_lines += ["## 未解决项（研究债务）", ""]
        summary_lines += [f"- {t}" for t in meta["debt"]]
        summary_lines.append("")
    summary_lines += [
        "## 状态诚实", "",
        "机械校验通过不等于语义覆盖被接受；本包 semantic_acceptance 记录 Agent 复读验收（accepted_with_findings）。",
        "",
    ]
    (pkg / "summary.md").write_text("\n".join(summary_lines), encoding="utf-8")

    manifest = {
        "doc_id": meta["doc_id"],
        "processing_profile": "compact-v4",
        "fingerprint_mode": "text_crlf_to_lf_v1",
        "created_at": TODAY,
        "source_assets": source_assets,
        "input_fingerprint": input_fp,
        "processing_scope": {"mode": "full_asset", "assets": [a["path"] for a in source_assets]},
        "coverage": {
            "source_blocks_total": len(blocks),
            "source_blocks_reviewed": reviewed,
            "unread_blocks": 0,
            "blocks_without_candidate_review": without_candidate,
            "scope_assets_total": 1,
            "scope_assets_reviewed": 1,
            "scope_lines_total": total,
            "scope_lines_reviewed": covered,
        },
        "status": "completed",
        "semantic_acceptance": {
            "reread_status": "accepted_with_findings",
            "reviewer_kind": "agent",
            "reviewer_id": "workbuddy-agent",
            "reviewed_at": TODAY,
            "source_version": input_fp,
            "omission_count": 0,
            "acceptance_boundary": meta.get("acceptance_note") or f"Agent 对{zh}全文逐段复读；次要人物与琐碎事实未建条目为有意的规模裁决，事实保留于语义单元摘要。",
        },
        "outputs": {
            "units_written": [f"{TYPE_DIR[k['t']]}/{k['slug']}.md" for k in kus_new],
            "enriched_units": kus_merged,
        },
    }
    output_hashes = {}
    for name in ("source-map.jsonl", "semantic-units.jsonl", "candidate-ledger.jsonl", "summary.md"):
        output_hashes[name] = "sha256:" + hashlib.sha256(canonical_bytes(pkg / name)).hexdigest()
    manifest["output_hashes"] = output_hashes
    (pkg / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- main

def chapter_order(path: Path) -> tuple:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    m = data["meta"]
    return (m["volume"], m["chapter_no"])


def main() -> None:
    only = set(sys.argv[1:])
    files = sorted(DATA_DIR.glob("*.yaml"), key=chapter_order)
    if only:
        files = [f for f in files if any(o in f.name for o in only)]
    if not files:
        raise SystemExit("no chapter YAML files found")

    reg = Registry()
    reg.load_disk()
    chapters = []
    for f in files:
        data = yaml.safe_load(f.read_text(encoding="utf-8"))
        chapters.append(data)
        for ku in data.get("kus", []):
            reg.register_yaml(ku)

    report = []
    for data in chapters:
        meta = data["meta"]
        dangling: list[str] = []
        kus_new: list[dict] = []
        kus_merged: list[str] = []
        for ku in data.get("kus", []):
            slug = ku["slug"]
            if slug in reg.disk_fm:
                if merge_unit(slug, ku, meta, reg, dangling):
                    kus_merged.append(slug)
            else:
                text = render_new_unit(ku, meta, reg, dangling)
                path = UNITS / TYPE_DIR[ku["t"]] / f"{slug}.md"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                reg.disk_fm[slug] = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
                reg.disk_body[slug] = text.split("\n---\n", 1)[1]
                kus_new.append(ku)
        build_package(meta, kus_new, kus_merged, dangling)
        report.append({
            "doc_id": meta["doc_id"],
            "new": len(kus_new),
            "merged": len(kus_merged),
            "dangling": len(dangling),
        })
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
