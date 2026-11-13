#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""257 KU → v7.0 17 类迁移。

用法：
  python3 -I migrate_ku_17.py --dry-run
  python3 -I migrate_ku_17.py --apply

只读扫描 + 写 ledger；--apply 才移动/改写 KU 与归档重复项。
"""
import csv
import json
import os
import re
import shutil
import sys

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
UNITS = os.path.join(BASE, "03-knowledge/units")
WP = os.path.join(BASE, "06-runtime/automation/ku-migration-17")
ARCHIVE = os.path.join(BASE, "06-runtime/archive/ku-duplicates")
TODAY = "2026-11-11"

DIR_OF = {
    "person": "persons", "institution": "institutions", "place": "places",
    "polity": "polities", "work": "works", "publication": "publications",
    "term": "terms", "procedure": "procedures", "event": "events",
    "carrier": "carriers", "device": "devices", "period": "periods",
    "movement": "movements", "genre": "genres", "symbol": "symbols",
    "series": "series", "infrastructure": "infrastructures",
}

DUP = {
    "events/great-exhibition-1851.md": "events/1851-crystal-palace-exhibition.md",
    "events/bauhaus-exhibition-1923.md": "events/bauhaus-1923-exhibition.md",
    "events/weissenhof-estate-exhibition-1927.md": "events/weissenhof-exhibition-1927.md",
    "events/great-depression.md": "events/1929-great-depression.md",
}

PERSON = {
    "legendary": "other", "公务员与设计改革者": "official", "包豪斯基础课程导师": "educator",
    "包豪斯家具工作室导师": "educator", "包豪斯广告与印刷工作室导师": "educator",
    "包豪斯教员": "educator", "包豪斯末任校长、建筑师": "architect", "包豪斯第二任校长": "architect",
    "包豪斯金属工作室设计师": "designer", "字体设计师": "designer", "平面设计史学者": "scholar",
    "平面设计师": "designer", "平面设计师、政治蒙太奇艺术家": "designer", "年鉴学派历史学家": "scholar",
    "建筑与设计史学者": "scholar", "建筑师、包豪斯首任校长": "architect", "建筑师、城市规划师": "architect",
    "建筑师、法兰克福厨房设计者": "architect", "建筑师、设计师": "architect",
    "技术史与文化批评家": "theorist", "构成主义艺术家、版式革新者": "artist", "柏林达达艺术家": "artist",
    "独裁者": "politician", "美国总统": "politician", "航空工程师": "engineer",
    "艺术史与设计史学者": "scholar", "艺术家、'墨茨'创立者": "artist", "艺术批评家": "critic",
    "设计史学者": "scholar", "设计史家": "scholar", "设计学者": "scholar",
    "设计师与社会活动家": "designer", "设计文化学者": "scholar", "设计理论家": "theorist",
    "译者": "scholar", "革命家": "politician",
}
INSTITUTION = {
    "出版公司": "publisher", "出版社": "publisher", "左翼出版社": "publisher", "博物馆": "museum",
    "国际学术组织": "international_body", "国际组织": "international_body", "大学": "university",
    "高等院校": "university", "学术组织": "association", "行业组织": "association",
    "设计改良组织": "association", "家具制造商": "manufacturer", "电器制造商": "manufacturer",
    "陶瓷制造商": "manufacturer", "标准化机构": "research_body", "研究机构": "research_body",
    "艺术设计学校": "design_school", "设计学校": "design_school", "市政设计计划": "government_body",
    "government_body/company": "government_body",
}
PLACE = {"城市": "city"}
POLITY = {"帝国": "empire", "战间期德国政体": "regime", "社会主义联邦国家": "federation"}
PUBLICATION = {
    "专著": "monograph", "设计理论专著": "monograph", "通史专著": "monograph",
    "跨学科历史著作": "monograph", "学术期刊": "journal", "先锋派杂志": "periodical",
    "商业艺术杂志": "periodical", "左翼画报": "periodical", "画报周刊": "periodical",
    "期刊文章": "article", "教材": "textbook", "文献合集": "edited_volume",
    "编著": "edited_volume", "论文集": "edited_volume",
}
TERM = {
    "先锋艺术运动": "design_movement", "设计运动": "design_movement", "编史运动": "design_movement",
    "艺术与设计运动谱系": "design_movement", "设计风格": "style", "理性审美观念": "style",
    "历史概念": "concept", "政治经济概念": "concept", "生产组织概念": "concept",
    "经济概念": "concept", "被拒绝的术语": "concept", "设计概念": "concept",
    "设计现代性概念": "concept", "设计研究概念": "concept", "现代图形设计准则": "principle",
    "视觉技术": "technology", "series/concept": "concept",
}
EVENT = {
    "万国博览会": "exhibition", "展览事件": "exhibition", "学科建制事件": "founding",
    "战争事件": "war", "战争事件序列": "war", "政治革命事件": "revolution",
    "经济事件": "crisis", "经济危机事件": "crisis",
}
WORK = {
    "博览会展馆": "exhibition_design", "工业建筑": "architecture", "教育建筑": "architecture",
    "示范住宅": "architecture", "悬臂钢管家具": "furniture", "钢管家具": "furniture",
    "无衬线字体": "typeface", "标准化厨房": "interior", "灯具": "product",
    "装饰手抄本": "image", "宣言文献": "manifesto",
}


def norm(typ, sub, slug):
    m = {"person": PERSON, "institution": INSTITUTION, "place": PLACE, "polity": POLITY,
         "publication": PUBLICATION, "term": TERM, "event": EVENT, "work": WORK}.get(typ, {})
    return m.get(sub, sub or "other")


def target(typ, sub, slug):
    """返回 (target_type, target_sub_type, action, reason)。"""
    rel = f"{DIR_OF[typ]}/{slug}.md"
    if rel in DUP:
        return "", "", "archive", f"duplicate of {DUP[rel]}"
    if typ == "work":
        if slug == "bauhaus-manifest-1919":
            return "publication", "manifesto", "move", "文本/宣言归 publication"
        if slug == "book-of-kells":
            return "carrier", "manuscript", "move", "手抄本实物归 carrier"
        if sub == "carrier":
            sm = {"oracle-bone-fragment": "oracle_bone", "clay-tablet": "tablet",
                  "papyrus-scroll": "scroll"}.get(slug, "other")
            return "carrier", sm, "move", "文本载体归 carrier"
        if sub in ("machine", "tool"):
            return "device", "machine" if sub == "machine" else "tool", "move", "装置/工具归 device"
        if sub == "infrastructure":
            return "infrastructure", "transport", "move", "基础设施归 infrastructure"
        if sub == "logo":
            return "symbol", "logo", "move", "具体标志归 symbol"
    if typ == "term":
        if sub == "design_movement" or sub in ("先锋艺术运动", "设计运动", "编史运动", "艺术与设计运动谱系"):
            return "movement", "design_movement", "move", "运动本体归 movement"
        if sub in ("style", "设计风格", "理性审美观念"):
            return "movement", "style", "move", "风格归 movement.style"
        if sub == "period":
            sm = {"interwar-period": "interwar", "bronze-age": "age",
                  "industrial-revolution": "era"}.get(slug, "other")
            return "period", sm, "move", "时期归 period"
        if sub in ("brand", "symbol_type"):
            return "symbol", "brand" if sub == "brand" else "symbol", "move", "品牌/符号归 symbol"
        if slug in ("worlds-fair", "milan-triennale", "salon-exhibition"):
            return "series", "exhibition_series", "move", "系列展归 series"
    if typ == "event":
        if slug == "dawes-plan-1924":
            return "publication", "plan", "move", "计划文本归 publication"
        if slug == "japanese-expansionism-1931-1941":
            return "series", "event_series", "move", "事件序列归 series"
    return typ, norm(typ, sub, slug), "stay", "type 不变，sub_type 归一"


def parse(path):
    text = open(path, encoding="utf-8").read()
    fm = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not fm:
        return text, {}
    data = {}
    for key in ("title", "name_en", "type", "sub_type", "created"):
        m = re.search(rf"^{key}:\s*(.+)$", fm.group(1), re.M)
        if m:
            data[key] = m.group(1).strip().strip("'\"")
    return text, data


def set_field(text, key, value):
    line = f'{key}: "{value}"' if key == "sub_type" else f"{key}: {value}"
    if re.search(rf"^{key}:.*$", text, re.M):
        return re.sub(rf"^{key}:.*$", line, text, count=1, flags=re.M)
    # 插到 type 行后
    return re.sub(r"^(type:.*)$", rf"\1\n{line}", text, count=1, flags=re.M)


def aliases(text):
    m = re.search(r"^aliases:\s*\[(.*?)\]", text, re.M)
    if m:
        return [x.strip().strip("'\"") for x in m.group(1).split(",") if x.strip()]
    return []


def add_aliases(text, vals):
    cur = aliases(text)
    for v in vals:
        if v and v not in cur:
            cur.append(v)
    if not cur:
        return text
    line = "aliases: [" + ", ".join(json.dumps(x, ensure_ascii=False) for x in cur) + "]"
    if re.search(r"^aliases:.*$", text, re.M):
        return re.sub(r"^aliases:.*$", line, text, count=1, flags=re.M)
    return re.sub(r"^(name_en:.*)$", rf"\1\n{line}", text, count=1, flags=re.M)


def main():
    apply = "--apply" in sys.argv
    os.makedirs(WP, exist_ok=True)
    rows = []
    for root, _, files in os.walk(UNITS):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            path = os.path.join(root, fn)
            typ = os.path.basename(root).rstrip("s")
            # 目录名到单数 type 的映射
            inv = {v: k for k, v in DIR_OF.items()}
            typ = inv.get(os.path.basename(root), typ)
            slug = os.path.splitext(fn)[0]
            text, data = parse(path)
            t, s, action, reason = target(typ, data.get("sub_type", ""), slug)
            rows.append({
                "old_path": os.path.relpath(path, BASE),
                "old_type": typ, "old_sub_type": data.get("sub_type", ""),
                "target_type": t, "target_sub_type": s,
                "action": action, "reason": reason,
                "title": data.get("title", ""), "slug": slug,
            })
    # ledger
    ledger = os.path.join(WP, "ledger.csv")
    with open(ledger, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print("rows", len(rows), "actions", Counter(r["action"] for r in rows))
    print("targets", Counter(r["target_type"] for r in rows))
    if not apply:
        print("dry-run; ledger:", ledger)
        return 0

    # 1) 合并重复：把归档条目的 aliases 并入保留条目，再移动归档
    for dup_rel, keep_rel in DUP.items():
        dup_path = os.path.join(BASE, "03-knowledge/units", dup_rel)
        keep_path = os.path.join(BASE, "03-knowledge/units", keep_rel)
        if not os.path.exists(dup_path):
            continue
        _, d = parse(dup_path)
        keep_text = open(keep_path, encoding="utf-8").read()
        vals = [d.get("title", ""), d.get("name_en", "")]
        keep_text = add_aliases(keep_text, vals)
        open(keep_path, "w", encoding="utf-8").write(keep_text)
        dest = os.path.join(ARCHIVE, dup_rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.move(dup_path, dest)

    # 2) 移动 type 改变的条目
    move_map = {}
    for r in rows:
        if r["action"] != "move":
            continue
        old = os.path.join(BASE, "03-knowledge/units", os.path.relpath(r["old_path"], "03-knowledge/units"))
        # old_path 是相对 BASE 的 03-knowledge/units/...
        old = os.path.join(BASE, r["old_path"])
        new_dir = os.path.join(UNITS, DIR_OF[r["target_type"]])
        os.makedirs(new_dir, exist_ok=True)
        new = os.path.join(new_dir, r["slug"] + ".md")
        if os.path.exists(old) and not os.path.exists(new):
            shutil.move(old, new)
        move_map[f'{DIR_OF[r["old_type"]]}/{r["slug"]}.md'] = f'{DIR_OF[r["target_type"]]}/{r["slug"]}.md'

    # 3) 全量改 type/sub_type
    for r in rows:
        if r["action"] == "archive":
            continue
        p = os.path.join(UNITS, DIR_OF[r["target_type"]], r["slug"] + ".md")
        if not os.path.exists(p):
            p = os.path.join(BASE, r["old_path"])
        if not os.path.exists(p):
            continue
        text = open(p, encoding="utf-8").read()
        text = set_field(text, "type", r["target_type"])
        text = set_field(text, "sub_type", r["target_sub_type"])
        open(p, "w", encoding="utf-8").write(text)

    # 4) 关系 target 路径替换
    for rel, new_rel in move_map.items():
        for root, _, files in os.walk(UNITS):
            for fn in files:
                if not fn.endswith(".md"):
                    continue
                p = os.path.join(root, fn)
                text = open(p, encoding="utf-8").read()
                if rel in text:
                    text = text.replace(rel, new_rel)
                    open(p, "w", encoding="utf-8").write(text)

    print("applied; moves", len(move_map), "archived", len(DUP))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
