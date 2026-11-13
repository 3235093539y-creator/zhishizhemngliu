#!/usr/bin/env python3
"""Generate Batch H1 hierarchy assignments (reviewed table -> plan YAML)."""
from __future__ import annotations

import csv
import json
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DOSSIERS = {row["unit"]: row for row in map(json.loads, (HERE / "dossiers.jsonl").read_text(encoding="utf-8").splitlines())}

T = {
    "humanity": "topics/humanity-civilization-and-culture.md",
    "definition": "topics/design-definition-boundary.md",
    "materials": "topics/materials-tools-and-techniques.md",
    "production": "topics/production-organization-and-standardization.md",
    "craft": "topics/industrial-production-and-craft.md",
    "print": "topics/print-and-exhibition-culture.md",
    "brands": "topics/brands-trademarks-and-mass-consumption.md",
    "empires": "topics/empires-colonies-and-nation-states.md",
    "war": "topics/war-revolution-and-political-symbols.md",
    "political": "topics/design-under-political-economy.md",
}

ROWS = [
    # unit, primary_theme, topic, role, secondary_theme, secondary_topic, confidence
    ("carriers/clay-tablet.md", "C.1", T["materials"], "representative_work", "", "", "medium"),
    ("carriers/oracle-bone-fragment.md", "C.1", T["materials"], "representative_work", "", "", "medium"),
    ("carriers/papyrus-scroll.md", "C.1", T["materials"], "representative_work", "", "", "medium"),
    ("devices/plow.md", "C.1", T["materials"], "representative_work", "", "", "high"),
    ("devices/potters-wheel.md", "C.1", T["materials"], "representative_work", "", "", "high"),
    ("devices/printing-press.md", "C.1", T["materials"], "representative_work", "D.1", T["print"], "high"),
    ("devices/teotihuacan-clay-molds.md", "C.1", T["materials"], "representative_work", "", "", "high"),
    ("events/may-fourth-movement.md", "E.1", T["war"], "evidence_event", "", "", "high"),
    ("events/meiji-restoration.md", "E.1", T["war"], "evidence_event", "", "", "high"),
    ("events/treaty-of-versailles-signing.md", "E.1", T["war"], "evidence_event", "", "", "high"),
    ("infrastructures/canadian-pacific-line.md", "E.1", T["empires"], "historical_context", "C.1", T["production"], "high"),
    ("infrastructures/london-underground-lines.md", "E.1", T["political"], "historical_context", "C.1", T["production"], "high"),
    ("institutions/british-east-india-company.md", "E.1", T["empires"], "key_institution", "", "", "high"),
    ("institutions/canadian-pacific-railway.md", "E.1", T["empires"], "key_institution", "C.1", T["production"], "high"),
    ("institutions/dada-club.md", "D.1", T["print"], "key_institution", "", "", "high"),
    ("institutions/domus-nova.md", "C.1", T["craft"], "key_institution", "", "", "low"),
    ("institutions/exhibition-organizing-committee.md", "D.1", T["print"], "key_institution", "", "", "medium"),
    ("institutions/haw-par-brothers.md", "D.1", T["brands"], "key_institution", "E.1", T["political"], "high"),
    ("institutions/kuomintang.md", "E.1", T["war"], "key_institution", "", "", "high"),
    ("institutions/london-underground.md", "E.1", T["political"], "key_institution", "C.1", T["production"], "high"),
    ("institutions/museum-of-modern-art.md", "D.1", T["print"], "key_institution", "", "", "high"),
    ("institutions/nazi-party.md", "E.1", T["war"], "key_institution", "", "", "high"),
    ("institutions/peoples-commissariat-of-enlightenment.md", "E.1", T["war"], "key_institution", "", "", "high"),
    ("institutions/vienna-secession.md", "D.1", T["print"], "key_institution", "", "", "high"),
    ("movements/bauhaus-style.md", "C.1", T["craft"], "term_anchor", "E.1", T["political"], "high"),
    ("movements/dada.md", "D.1", T["print"], "term_anchor", "E.1", T["war"], "high"),
    ("movements/de-stijl.md", "C.1", T["craft"], "term_anchor", "D.1", T["print"], "high"),
    ("movements/modernism.md", "C.1", T["craft"], "term_anchor", "E.1", T["political"], "medium"),
    ("periods/bronze-age.md", "C.1", T["materials"], "historical_context", "", "", "high"),
    ("periods/industrial-revolution.md", "C.1", T["production"], "historical_context", "E.1", T["political"], "high"),
    ("periods/interwar-period.md", "E.1", T["political"], "historical_context", "", "", "medium"),
    ("periods/war-communism.md", "E.1", T["war"], "historical_context", "", "", "high"),
    ("persons/king-minos.md", "B.1", T["humanity"], "civilization_context", "", "", "low"),
    # places: all countries/regions as geographic context of polity/economy
    *[(f"places/{slug}.md", "E.1", T["empires"], "geographical_context", "", "", "high") for slug in (
        "austria", "belgium", "china", "czechoslovakia", "denmark", "egypt", "france",
        "germany", "india", "japan", "mesopotamia", "mexico", "netherlands", "new-zealand",
        "norway", "poland", "united-kingdom", "united-states",
    )],
    ("polities/british-india.md", "E.1", T["empires"], "historical_context", "", "", "high"),
    ("polities/empire-of-japan.md", "E.1", T["empires"], "historical_context", "", "", "high"),
    ("polities/french-third-republic.md", "E.1", T["empires"], "historical_context", "", "", "high"),
    ("polities/nationalist-government.md", "E.1", T["empires"], "historical_context", "", "", "high"),
    ("polities/nazi-germany.md", "E.1", T["war"], "historical_context", "", "", "high"),
    ("polities/qing-empire.md", "E.1", T["empires"], "historical_context", "", "", "high"),
    ("polities/republic-of-china.md", "E.1", T["empires"], "historical_context", "", "", "high"),
    ("procedures/bronze-piece-mold-casting.md", "C.1", T["materials"], "procedure", "", "", "high"),
    ("procedures/cuneiform-writing.md", "C.1", T["materials"], "procedure", "", "", "high"),
    ("procedures/exhibition-design.md", "D.1", T["print"], "procedure", "", "", "high"),
    ("procedures/intaglio-printing.md", "D.1", T["print"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/interior-design.md", "C.1", T["craft"], "procedure", "", "", "high"),
    ("procedures/iron-smelting.md", "C.1", T["materials"], "procedure", "", "", "high"),
    ("procedures/letterpress-printing.md", "D.1", T["print"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/lithography.md", "D.1", T["print"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/packaging-design.md", "D.1", T["brands"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/photography.md", "D.1", T["print"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/plowing.md", "C.1", T["materials"], "procedure", "", "", "high"),
    ("procedures/printing.md", "D.1", T["print"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/screen-printing.md", "D.1", T["print"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/standardized-production.md", "C.1", T["production"], "procedure", "E.1", T["political"], "high"),
    ("procedures/type-design.md", "D.1", T["print"], "procedure", "C.1", T["materials"], "high"),
    ("procedures/wheel-throwing.md", "C.1", T["materials"], "procedure", "", "", "high"),
    ("publications/book-of-the-dead.md", "D.1", T["print"], "key_publication", "C.1", T["materials"], "medium"),
    ("publications/de-stijl-magazine.md", "D.1", T["print"], "key_publication", "C.1", T["materials"], "high"),
    ("publications/five-year-plan.md", "E.1", T["political"], "key_publication", "", "", "high"),
    ("publications/grammar-of-ornament.md", "D.1", T["print"], "key_publication", "C.1", T["craft"], "high"),
    ("publications/kaogongji.md", "C.1", T["materials"], "key_publication", "D.1", T["print"], "high"),
    ("publications/new-youth.md", "D.1", T["print"], "key_publication", "", "", "high"),
    ("publications/treaty-of-nanking.md", "E.1", T["empires"], "evidence_event", "", "", "high"),
    ("series/milan-triennale.md", "D.1", T["print"], "evidence_event", "", "", "high"),
    ("series/salon-exhibition.md", "D.1", T["print"], "evidence_event", "", "", "high"),
    ("series/worlds-fair.md", "D.1", T["print"], "evidence_event", "E.1", T["political"], "high"),
    ("symbols/hammer-and-sickle.md", "E.1", T["war"], "representative_work", "D.1", T["print"], "high"),
    ("symbols/his-masters-voice-logo.md", "D.1", T["brands"], "representative_work", "", "", "high"),
    ("symbols/meili-cigarettes.md", "D.1", T["brands"], "representative_work", "E.1", T["political"], "high"),
    ("symbols/swastika.md", "E.1", T["war"], "representative_work", "D.1", T["print"], "high"),
    ("symbols/tiger-balm-leaping-tiger-logo.md", "D.1", T["brands"], "representative_work", "", "", "high"),
    ("symbols/tiger-balm.md", "D.1", T["brands"], "representative_work", "E.1", T["political"], "high"),
    ("terms/automobile.md", "C.1", T["production"], "term_anchor", "D.1", T["brands"], "high"),
    ("terms/civilization-concept.md", "B.1", T["humanity"], "term_anchor", "", "", "medium"),
    ("terms/clay-mold.md", "C.1", T["materials"], "term_anchor", "", "", "high"),
    ("terms/craftsman.md", "C.1", T["craft"], "term_anchor", "", "", "high"),
    ("terms/culture-concept.md", "B.1", T["humanity"], "term_anchor", "", "", "medium"),
    ("terms/cuneiform.md", "C.1", T["materials"], "term_anchor", "", "", "high"),
    ("terms/cylinder-seal.md", "C.1", T["materials"], "term_anchor", "", "", "high"),
    ("terms/ding-vessel.md", "C.1", T["materials"], "term_anchor", "", "", "high"),
    ("terms/grammar-of-ornament-principle.md", "B.1", T["definition"], "term_anchor", "", "", "high"),
    ("terms/homo-habilis.md", "B.1", T["humanity"], "term_anchor", "", "", "high"),
    ("terms/homo-sapiens.md", "B.1", T["humanity"], "term_anchor", "", "", "high"),
    ("terms/new-life-movement.md", "E.1", T["war"], "term_anchor", "", "", "high"),
    ("terms/pharaoh.md", "E.1", T["empires"], "term_anchor", "", "", "high"),
    ("terms/poster.md", "D.1", T["print"], "term_anchor", "", "", "high"),
    ("terms/printing-technology.md", "D.1", T["print"], "term_anchor", "C.1", T["materials"], "high"),
    ("terms/qing-dynasty.md", "E.1", T["empires"], "term_anchor", "", "", "high"),
    ("terms/qipao.md", "C.1", T["materials"], "term_anchor", "D.1", T["brands"], "medium"),
    ("terms/standardization.md", "C.1", T["production"], "term_anchor", "E.1", T["political"], "high"),
    ("terms/sumerians.md", "B.1", T["humanity"], "term_anchor", "", "", "medium"),
    ("terms/trireme.md", "C.1", T["materials"], "term_anchor", "", "", "high"),
    ("works/bronze-square-ding.md", "C.1", T["materials"], "key_work", "", "", "high"),
    ("works/crystal-palace.md", "D.1", T["print"], "key_work", "C.1", T["production"], "high"),
    ("works/first-argentine-silent-film.md", "D.1", T["print"], "key_work", "", "", "high"),
    ("works/ford-model-t.md", "C.1", T["production"], "key_work", "D.1", T["brands"], "high"),
    ("works/jedermann-sein-eigner-fussball-cover.md", "D.1", T["print"], "key_work", "", "", "high"),
    ("works/new-york-crystal-palace.md", "D.1", T["print"], "key_work", "C.1", T["production"], "high"),
    ("works/parthenon.md", "C.1", T["craft"], "key_work", "", "", "high"),
    ("works/tiger-balm-hexagonal-tin.md", "D.1", T["brands"], "key_work", "C.1", T["materials"], "high"),
    ("works/xie-zhiguang-meili-cigarette-ad.md", "D.1", T["brands"], "key_work", "", "", "high"),
]

TOPIC_TITLES = {
    T["humanity"]: "人类、文明与文化概念",
    T["definition"]: "设计的定义与学科划界",
    T["materials"]: "材料、工具与制作技术",
    T["production"]: "生产组织、标准化与工业化",
    T["craft"]: "手工艺理想与工业生产",
    T["print"]: "印刷与展览文化中的设计改良",
    T["brands"]: "品牌、商标与大众消费",
    T["empires"]: "帝国、殖民与民族国家",
    T["war"]: "战争、革命与政治符号",
    T["political"]: "经济体系与帝国框架中的设计",
}


KEEP_SECONDARY = {
    "devices/printing-press.md",
    "works/crystal-palace.md",
    "works/new-york-crystal-palace.md",
    "works/ford-model-t.md",
    "symbols/hammer-and-sickle.md",
    "symbols/swastika.md",
    "symbols/tiger-balm.md",
    "symbols/meili-cigarettes.md",
    "movements/bauhaus-style.md",
    "movements/de-stijl.md",
    "movements/modernism.md",
    "terms/standardization.md",
    "procedures/standardized-production.md",
    "infrastructures/canadian-pacific-line.md",
    "infrastructures/london-underground-lines.md",
    "publications/kaogongji.md",
    "publications/de-stijl-magazine.md",
    "series/worlds-fair.md",
    "institutions/haw-par-brothers.md",
    "periods/industrial-revolution.md",
}


def basis(unit: str, topic: str) -> str:
    row = DOSSIERS.get(f"03-knowledge/units/{unit}", {})
    chapters = ", ".join(row.get("chapters") or []) or "章节未载"
    description = (row.get("description") or "").replace("\n", " ")[:90]
    return f"来源 {chapters}；正文线索：{description}；Topic「{TOPIC_TITLES[topic]}」研究边界匹配。"


def build() -> dict:
    assignments = []
    for unit, theme, topic, role, sec_theme, sec_topic, confidence in ROWS:
        memberships = [{"topic": topic, "role": role, "primary": True}]
        secondary_themes = []
        if sec_theme and unit in KEEP_SECONDARY:
            secondary_themes.append(sec_theme)
            memberships.append({"topic": sec_topic, "role": role, "primary": False})
        scope = f"主挂载 {theme}（{TOPIC_TITLES[topic]}）。"
        if sec_theme:
            scope += f" {sec_theme}（{TOPIC_TITLES[sec_topic]}）为次要分析轴。"
        else:
            scope += " 跨切面关系与未决项见该批次 rationale。"
        assignments.append({
            "unit": f"03-knowledge/units/{unit}",
            "primary_theme": theme,
            "role_in_theme": role,
            "secondary_themes": secondary_themes,
            "memberships": memberships,
            "scope_note": scope,
            "basis": basis(unit, topic),
            "confidence": confidence,
        })
    return {
        "schema_version": "hierarchy-assignment-plan-v1",
        "reviewed_by": "Claude",
        "reviewed_at": "2026-11-13",
        "existing_hierarchy_policy": "reject",
        "assignments": assignments,
    }


def main() -> None:
    plan = build()
    (HERE / "assignments.yml").write_text(
        yaml.safe_dump(plan, allow_unicode=True, sort_keys=False, width=200),
        encoding="utf-8",
    )
    with (HERE / "rationale.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["unit", "primary_theme", "topic", "role", "secondary_themes", "confidence", "basis"])
        for item in plan["assignments"]:
            writer.writerow([
                item["unit"], item["primary_theme"], item["memberships"][0]["topic"],
                item["role_in_theme"], ";".join(item["secondary_themes"]),
                item["confidence"], item["basis"],
            ])
    print(f"assignments={len(plan['assignments'])} secondary={sum(1 for x in plan['assignments'] if x['secondary_themes'])}")


if __name__ == "__main__":
    main()
