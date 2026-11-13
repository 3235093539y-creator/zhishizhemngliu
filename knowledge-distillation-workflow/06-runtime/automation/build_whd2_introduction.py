#!/usr/bin/env python3
"""Second distillation batch: World History of Design vol II introduction.

Source: 02-sources/2020-margolin-whd2-introduction/introduction.md (27 lines).
Renders (idempotently):
1. 20 new KU files under 03-knowledge/units/ (events/persons/institution/terms/place)
2. 04-processing/2020-margolin-whd2-introduction/ compact-v4 package

This is the 2026-11-10 "stringing" batch: the vol II introduction supplies the
political-economy narrative spine (1917 Russian Revolution -> 1929 Depression ->
1936 Spanish Civil War -> 1939 WWII) and the design-modernity chain (Art Nouveau
-> Weimar modern design -> US streamlining). Run together with
build_pilot_distillation.py BEFORE building relation indexes: cross-package
relations resolve only when both unit sets exist.

Semantic content was decided by the agent's full reading of the introduction;
this script only renders the adjudicated semantics. It never invents facts.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[2]
SRC_DIR = BASE / "02-sources" / "2020-margolin-whd2-introduction"
PKG = BASE / "04-processing" / "2020-margolin-whd2-introduction"
UNITS = BASE / "03-knowledge" / "units"
TODAY = "2026-11-10"
DOC_ID = "2020-margolin-whd2-introduction"
# 卷二中译本出版铭未见于已摄入语料（目录/导论/正文均无版权页信息），据卷一同套书推定江苏凤凰美术出版社，待核。
CITATION = "维克多·马格林：《世界设计史》第二卷，中译本（出版铭待核；与第一卷同套，江苏凤凰美术出版社），导论"

DOMAIN = "world-design-history"

FILES = ["introduction.md"]
FILE_ZH = {"introduction.md": "导论"}

# import pilot batch units for cross-package title lookup
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_pilot_distillation import KUS as PILOT_KUS, TYPE_DIR  # noqa: E402

BLOCK_SPECS = {
    "introduction.md": [
        (2, "卷二起点：俄国革命与战败国德国"),
        (6, "战胜国、十四点与国际同盟"),
        (8, "德法英三种经济路线"),
        (12, "东欧新国家与不平衡发展"),
        (14, "北欧南欧：中产阶级文化与政治动乱"),
        (16, "现代性与德国设计范本"),
        (18, "1929大萧条与流线型"),
        (20, "殖民主义与奥斯曼解体"),
        (22, "亚洲：上海现代性与日本扩张"),
        (24, "拉丁美洲：进口替代"),
        (26, "法西斯、纳粹与欧洲危机"),
        (None, "二战爆发与结局"),
    ],
}

FILE_PREFIX = {"introduction.md": "intro"}

# ---------------------------------------------------------------- semantic units

SEMANTIC_UNITS = [
    ("su-i-1", ["intro-b01", "intro-b02"], "卷二从俄国革命开始；德国一战战败，美法英成最强力量；威尔逊'十四点和平原则'倡导国际机构维护集体安全，国际同盟最初形成于1919年巴黎和约，但美国国会未批准美国参与。", ""),
    ("su-i-2", ["intro-b03"], "战后经济路线三分：德国最积极发展批量生产并作为经济发展战略；法国政府持续支持奢侈品生产；英国在踌躇中安装复杂机器装备，形成产品设计的机器美学。", ""),
    ("su-i-3", ["intro-b04", "intro-b05"], "一战催生奥地利、匈牙利、捷克斯洛伐克等新国家，波兰1923年再独立，东欧中欧发展不平衡；1917年芬兰从俄国独立，北欧培育中产阶级消费文化；西班牙持续政治动乱导致1936年内战与弗朗哥专政；萨拉查1926年独裁统治葡萄牙。", ""),
    ("su-i-4", ["intro-b06"], "20世纪20-30年代现代性在欧洲参差不齐；战败国德国建立关于设计如何成就现代国家的范本：钢管家具制造、现代劳动阶级玻璃居住区设计、扬·奇肖尔德新印刷体；其他国家接受谨慎缓慢，影响有争议。", ""),
    ("su-i-5", ["intro-b07"], "1929年美国股市崩溃，大萧条重重一击；工业设计师寻求流线型产品语言形式，创造乐观主义氛围、鼓励大众消费。", ""),
    ("su-i-6", ["intro-b08"], "19世纪晚期殖民主义成为世界秩序形式，20世纪上半叶英法大型殖民展览加以庆祝；一战之后奥斯曼帝国崩溃，中东被英法殖民国家接管。", ""),
    ("su-i-7", ["intro-b09"], "中国向现代性文化迈进，上海是现代西方理念在亚洲地区被迫切接受的楷模之地；日本1931年入侵中国东北、1937年发动侵华战争、1941年底进攻美国发起太平洋战争。", ""),
    ("su-i-8", ["intro-b10"], "拉丁美洲与欧洲贸易被一战切断，出现进口替代；现代性对拉美只是经区域金融和文化精英趣味折射的形式。", ""),
    ("su-i-9", ["intro-b11"], "墨索里尼1922年当权；列宁早期向欧洲传播共产主义；纳粹崛起；30年代希特勒当权后不安定加剧；苏联参与西班牙内战；德国1938年占领奥地利和捷克斯洛伐克、1939年占领波兰。", ""),
    ("su-i-10", ["intro-b12"], "导论称'1929年希特勒与苏联签署了和平协定'（通行史实为1939年《苏德互不侵犯条约》，中译纪年疑误）；1941年德军入侵苏联；盟国对德宣战、二战爆发；1945年德国、意大利、日本战败。", "纪年疑误已按来源原样记录并标注。"),
]

# ---------------------------------------------------------------- KU specs

KUS = [
    # ---- events (narrative spine) ----
    dict(t="event", slug="first-world-war", title="第一次世界大战（First World War）", en="First World War", sub="战争事件",
         desc="卷一终点与卷二起点之间的总转折：德国战败，美法英成为最强大力量；一战后奥斯曼帝国崩溃、东欧新国家形成、国际同盟建立。导论以战败后果叙述，未给出起讫年份。",
         core=[("date", "导论未明示起讫年份（通行表述1914—1918，待外部核验）"), ("location", "欧洲及全球（导论叙述范围）"),
               ("result", "德奥战败；奥斯曼帝国解体；东欧新国家形成；国际同盟建立")],
         tags=["战争", "卷间转折"],
         src=[("introduction.md", 1, 6), ("introduction.md", 19, 20)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("polities/ottoman-empire.md", "source_of", "一战之后奥斯曼帝国崩溃，中东被英法殖民国家接管", "introduction.md")],
         su=["su-i-1", "su-i-6", "su-i-9"]),
    dict(t="event", slug="1917-russian-revolution", title="俄国革命（Russian Revolution 1917）", en="Russian Revolution", sub="政治革命事件",
         desc="将一个在沙皇与贵族压迫下的民族解放出来、转变为中央集权和共产党统治下新社会的革命；卷二叙述由此开始；1917年布尔什维克当政，芬兰同年从俄国独立。",
         core=[("date", "1917"), ("result", "苏联形成；革命理想席卷欧洲；芬兰独立")],
         tags=["革命", "卷二起点"],
         src=[("introduction.md", 1, 2), ("introduction.md", 13, 14)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("polities/soviet-union.md", "source_of", "革命产生的新社会即苏联", "introduction.md"),
              ("events/first-world-war.md", "overlaps_with", "1917年布尔什维克当政，处于一战期间", "introduction.md")],
         su=["su-i-1", "su-i-3"]),
    dict(t="event", slug="1929-great-depression", title="1929年经济大萧条（Great Depression 1929）", en="Great Depression", sub="经济危机事件",
         desc="1929年美国股票市场崩溃后接踵而来的经济大萧条，对美国重重一击，给资本主义经济造成极大破坏；20世纪30年代许多美国人过得很艰难。",
         core=[("date", "1929"), ("location", "美国（导论叙述重心）"), ("result", "资本主义经济大破坏；工业设计师转向流线型语言")],
         tags=["经济危机"],
         src=[("introduction.md", 17, 18)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[],
         su=["su-i-5"]),
    dict(t="event", slug="1936-spanish-civil-war", title="西班牙内战（Spanish Civil War 1936）", en="Spanish Civil War", sub="战争事件",
         desc="西班牙20世纪20-30年代持续政治动乱的产物，1936年爆发，结束于弗朗西斯科·弗朗哥的专政统治；导论称其成为二战前的一个衔接性阶段。",
         core=[("date", "1936年爆发"), ("location", "西班牙"), ("result", "弗朗哥专政；成为二战前的衔接性阶段")],
         tags=["战争", "战间期"],
         src=[("introduction.md", 13, 14)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("persons/francisco-franco.md", "associated_person", "内战结束于其专政统治", "introduction.md"),
              ("events/second-world-war.md", "predecessor_of", "成为二战前的一个衔接性阶段", "introduction.md")],
         su=["su-i-3"]),
    dict(t="event", slug="second-world-war", title="第二次世界大战（Second World War）", en="Second World War", sub="战争事件",
         desc="德国继侵占欧洲野心后攻打英国，1941年入侵苏联，盟国对德宣战，二战爆发；1945年德国、意大利、日本战败。战后殖民主义仍在一些地方存在，但许多国家首次表现出对全球统一状态和人权的渴望。",
         core=[("date", "导论叙述：德国1939年占领波兰、1941年入侵苏联后爆发；1945年结束"),
               ("participants", "德国、意大利、日本 vs 盟国"),
               ("result", "德意日战败；战后殖民主义残存与全球人权意识萌发")],
         tags=["战争", "卷二终点"],
         src=[("introduction.md", 25, 27)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("events/first-world-war.md", "successor_of", "继一战之后的全面战争", "introduction.md"),
              ("persons/adolf-hitler.md", "associated_person", "纳粹德国当权者，1945年战败方", "introduction.md"),
              ("persons/benito-mussolini.md", "associated_person", "意大利独裁者，同为1945年战败方", "introduction.md")],
         su=["su-i-9", "su-i-10"], uncertainty="导论称'1929年希特勒与苏联签署了和平协定'，通行史实为1939年《苏德互不侵犯条约》；中译纪年疑误，以来源为准并标注待核。"),
    dict(t="event", slug="japanese-expansionism-1931-1941", title="日本扩张主义与太平洋战争（Japanese Expansionism 1931-1941）", en="Japanese Expansionism", sub="战争事件序列",
         desc="日本显示其成为现代世俗社会和亚洲重要殖民国家力量的野心：1931年入侵中国东北开始实行扩张主义，1937年发动侵华战争，1941年底进攻美国发起太平洋战争。",
         core=[("date", "1931—1941（入侵东北、侵华战争、太平洋战争三阶段）"), ("location", "中国东北、中国、太平洋"),
               ("result", "接入第二次世界大战")],
         tags=["战争", "亚洲"],
         src=[("introduction.md", 21, 22)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("events/second-world-war.md", "overlaps_with", "1941年底发起太平洋战争，与二战重合", "introduction.md")],
         su=["su-i-7"]),
    # ---- persons ----
    dict(t="person", slug="jan-tschichold", title="扬·奇肖尔德（Jan Tschichold）", en="Jan Tschichold", sub="平面设计师",
         desc="德国设计师；其'新印刷体'被导论与钢管家具制造、现代劳动阶级玻璃居住区设计并列为德国设计现代性范本的三个方面之一，在欧洲其他国家接受谨慎缓慢。",
         core=[("name_original", "Jan Tschichold"), ("occupation", "平面设计师、印刷改革者"),
               ("contribution_scope", "新印刷体（德国设计现代性三方面之一）")],
         tags=["新印刷体", "德国现代设计"],
         src=[("introduction.md", 15, 16)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[],
         su=["su-i-4"]),
    dict(t="person", slug="woodrow-wilson", title="伍德罗·威尔逊（Woodrow Wilson）", en="Woodrow Wilson", sub="美国总统",
         desc="美国总统，'十四点和平原则'提出者，倡导由一个国际机构维护与实现集体安全以防止世界冲突；但美国国会未通过协定、不支持美国参与国际同盟。",
         core=[("name_original", "Woodrow Wilson"), ("occupation", "美国总统"),
               ("contribution_scope", "十四点和平原则与国际同盟构想")],
         tags=["战后秩序"],
         src=[("introduction.md", 5, 6)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "historical_context")],
         rel=[],
         su=["su-i-1"]),
    dict(t="person", slug="vladimir-lenin", title="弗拉基米尔·列宁（Vladimir Lenin）", en="Vladimir Lenin", sub="革命家",
         desc="布尔什维克领导人；导论称其早期将共产主义向欧洲其他国家传播。",
         core=[("name_original", "Vladimir Lenin"), ("occupation", "革命家、布尔什维克领导人")],
         tags=["革命"],
         src=[("introduction.md", 25, 26)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "historical_context")],
         rel=[("events/1917-russian-revolution.md", "associated_person", "布尔什维克革命领导人", "introduction.md")],
         su=["su-i-9"]),
    dict(t="person", slug="benito-mussolini", title="贝尼托·墨索里尼（Benito Mussolini）", en="Benito Mussolini", sub="独裁者",
         desc="1922年在意大利当权；导论将其独裁统治与俄国革命、纳粹崛起并列为国际联盟理想主义时代的不安定因素。",
         core=[("name_original", "Benito Mussolini"), ("occupation", "意大利独裁者"), ("date_in_power", "1922")],
         tags=["法西斯主义"],
         src=[("introduction.md", 25, 26)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "historical_context")],
         rel=[],
         su=["su-i-9"]),
    dict(t="person", slug="adolf-hitler", title="阿道夫·希特勒（Adolf Hitler）", en="Adolf Hitler", sub="独裁者",
         desc="纳粹德国领导人；20世纪30年代当权后欧洲不安定因素加剧；1938年占领奥地利和捷克斯洛伐克，1939年占领波兰并入侵苏联（1941），1945年战败。",
         core=[("name_original", "Adolf Hitler"), ("occupation", "纳粹德国领导人"),
               ("expansion", "1938年占奥地利、捷克斯洛伐克；1939年占波兰；1941年入侵苏联")],
         tags=["纳粹", "二战"],
         src=[("introduction.md", 25, 27)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "historical_context")],
         rel=[],
         su=["su-i-9", "su-i-10"]),
    dict(t="person", slug="francisco-franco", title="弗朗西斯科·弗朗哥（Francisco Franco）", en="Francisco Franco", sub="独裁者",
         desc="西班牙内战结束于其专政统治；西班牙内战成为二战前的衔接性阶段。",
         core=[("name_original", "Francisco Franco"), ("occupation", "西班牙独裁者")],
         tags=["西班牙内战"],
         src=[("introduction.md", 13, 14)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "historical_context")],
         rel=[],
         su=["su-i-3"]),
    # ---- institutions ----
    dict(t="institution", slug="league-of-nations", title="国际同盟（League of Nations）", en="League of Nations", sub="国际组织",
         desc="威尔逊'十四点和平原则'倡导的国际机构，旨在维护与实现集体安全、防止世界冲突；最初形成于1919年的巴黎和约；美国国会未通过协定，美国实际未参与。",
         core=[("institution_type", "国际组织"), ("date_founded", "1919（巴黎和约）"),
               ("proposer", "伍德罗·威尔逊（十四点和平原则）"), ("note", "美国国会未批准参与")],
         tags=["战后秩序", "国际建制"],
         src=[("introduction.md", 5, 6)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("persons/woodrow-wilson.md", "introduced_by", "'十四点和平原则'倡导的国际机构", "introduction.md"),
              ("events/first-world-war.md", "derived_from", "最初形成于1919年巴黎和约，一战后的世界秩序建设", "introduction.md")],
         su=["su-i-1"]),
    # ---- terms ----
    dict(t="term", slug="mass-production", title="批量生产（mass production）", en="Mass Production", sub="经济概念",
         desc="战后经济发展的核心战略：德国在欧洲最积极地发展批量生产并将其作为经济发展战略；欧洲其他国家较少发掘其经济潜力，仅有若干拥有机器和批量生产宗旨的杰出制造商。",
         core=[("term_original", "mass production"), ("name_zh", "批量生产"),
               ("definition", "以机器与标准化工序大量制造产品的生产组织方式")],
         tags=["生产体制"],
         src=[("introduction.md", 7, 8), ("introduction.md", 13, 14)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[],
         su=["su-i-2", "su-i-3"]),
    dict(t="term", slug="machine-aesthetics", title="机器美学（machine aesthetic）", en="Machine Aesthetic", sub="设计概念",
         desc="英国在被卷入批量生产世界时'在踌躇之中'形成的产品设计美学：安装复杂机器装备、提升生产效率与改进方法。",
         core=[("term_original", "machine aesthetic"), ("name_zh", "机器美学"),
               ("definition", "伴随机器装备与效率改进形成的产品设计美学")],
         tags=["设计语言", "英国"],
         src=[("introduction.md", 7, 8)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[("terms/mass-production.md", "overlaps_with", "与批量生产效率改进相伴的英国产品美学", "introduction.md")],
         su=["su-i-2"]),
    dict(t="term", slug="modernity", title="现代性（modernity）", en="Modernity", sub="历史概念",
         desc="20世纪20-30年代在欧洲体现为参差不齐的进程：战败国德国追求最热情进取；对拉丁美洲只是经区域金融和文化精英趣味折射的形式；上海是中国现代性文化的显现之地。",
         core=[("term_original", "modernity"), ("name_zh", "现代性"),
               ("definition", "20世纪的社会-文化转型状态，各地进程参差不齐")],
         tags=["现代性", "全球差异"],
         src=[("introduction.md", 15, 16), ("introduction.md", 23, 24)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[("places/shanghai.md", "exemplified_by", "上海是现代西方理念在亚洲地区被迫切接受的楷模之地", "introduction.md")],
         su=["su-i-4", "su-i-8"]),
    dict(t="term", slug="german-modern-design", title="德国现代设计范本（German modern design exemplar）", en="German Modern Design", sub="设计现代性概念",
         desc="战败国德国建立的'设计如何成就现代国家'的范本，三方面为：钢管家具制造、现代劳动阶级玻璃居住区设计、扬·奇肖尔德新印刷体；在欧洲其他国家接受谨慎缓慢、影响有争议，被一些人视为对传统价值的直接威胁。",
         core=[("term_original", "German design modernity（导论表述为'德国复兴的现代性'）"), ("name_zh", "德国现代设计范本"),
               ("definition", "以设计成就现代国家认同的德国20年代范式"),
               ("three_aspects", "钢管家具制造；玻璃居住区设计；奇肖尔德新印刷体")],
         tags=["现代主义", "魏玛德国"],
         src=[("introduction.md", 15, 16)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[("persons/jan-tschichold.md", "associated_person", "其新印刷体为范本三方面之一", "introduction.md"),
              ("terms/modernity.md", "instantiates", "设计如何成就现代国家的范本", "introduction.md"),
              ("events/first-world-war.md", "derived_from", "战败国德国比任何国家更热情追求现代性", "introduction.md"),
              ("terms/mass-production.md", "overlaps_with", "德国最积极以批量生产为经济发展战略", "introduction.md")],
         su=["su-i-4"]),
    dict(t="term", slug="streamlined-design", title="流线型设计（streamlining）", en="Streamlining", sub="设计风格",
         desc="1929年大萧条后美国工业设计师寻求的流线型产品语言形式：创造乐观主义氛围、鼓励大众更多消费，把美国大众从忧郁中带出来。",
         core=[("term_original", "streamlining / streamlined product language"), ("name_zh", "流线型设计"),
               ("definition", "以空气动力学意象营造乐观与消费欲望的产品语言"),
               ("context", "1929年股市崩溃与大萧条后的美国")],
         tags=["美国", "工业设计", "消费主义"],
         src=[("introduction.md", 17, 18)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[("events/1929-great-depression.md", "derived_from", "大萧条后美国工业设计师的应对语言", "introduction.md"),
              ("terms/modernity.md", "instantiates", "以乐观主义氛围体现美国式现代性", "introduction.md")],
         su=["su-i-5"]),
    dict(t="term", slug="colonialism", title="殖民主义（colonialism）", en="Colonialism", sub="政治经济概念",
         desc="19世纪晚期以来世界的秩序形式；20世纪上半叶英国和法国举办的大型殖民展览对其加以庆祝；一战后在非洲、印度、中东等地延续；导论末尾指出战后殖民主义仍在一些地方存在。",
         core=[("term_original", "colonialism"), ("name_zh", "殖民主义"),
               ("definition", "以殖民统治组织世界的秩序形式"), ("manifestation", "大型殖民展览（英法）")],
         tags=["殖民体系", "帝国"],
         src=[("introduction.md", 19, 20), ("introduction.md", 27, 27)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[("polities/ottoman-empire.md", "overlaps_with", "一战后奥斯曼领土被英法等殖民国家接管", "introduction.md")],
         su=["su-i-6"]),
    # ---- places ----
    dict(t="place", slug="shanghai", title="上海（Shanghai）", en="Shanghai", sub="城市",
         desc="中国逐步向现代性文化迈进的显现之地；导论称其为'现代西方理念在亚洲地区被迫切接受的楷模之地'。",
         core=[("modern_name", "Shanghai"), ("spatial_scope", "城市"), ("note", "民国时期'东方巴黎'式现代性据点（此通称未见于本语料，不作为事实）")],
         tags=["地理上下文", "中国现代性"],
         src=[("introduction.md", 21, 22)],
         dim="E", theme="E.1", role="geographical_context", topics=[("design-under-political-economy", "geographical_context")],
         rel=[],
         su=["su-i-7"]),
]

ZH_NATIVE_SLUGS: set[str] = set()


def _split_title(title: str) -> tuple[str, str]:
    if "（" in title and title.endswith("）"):
        zh, _, rest = title.partition("（")
        return zh, rest[:-1]
    return title, ""


def translation_fields(ku: dict) -> dict:
    zh, original = _split_title(ku["title"])
    native = ku["slug"] in ZH_NATIVE_SLUGS
    t = ku["t"]
    fields: dict = {}
    if t == "person":
        fields["name_original"] = zh if native else (original or ku["en"])
        fields["language_original"] = "zh" if native else "en"
        fields["name_zh"] = zh
        fields["translation_status"] = "original" if native else "source_established"
    elif t == "institution":
        fields["name_original"] = zh if native else (original or ku["en"])
        fields["language_original"] = "zh" if native else "en"
        fields["name_zh"] = zh
        fields["translation_status"] = "original" if native else "source_established"
    elif t in ("work", "publication"):
        fields["title_original"] = original or ku["en"]
        fields["language_original"] = "zh" if native else "en"
        fields["name_zh"] = zh
    elif t == "term":
        fields["term_original"] = original or ku["en"]
        fields["name_zh"] = zh
        fields["translation_status"] = "source_established"
    elif t == "place":
        fields["modern_name"] = original or ku["en"]
        fields["name_zh"] = zh
        fields["translation_status"] = "source_established"
    return fields


ROLE_ZH = {
    "author_of": "作者", "authored_by": "作者为", "contributor_to": "贡献者", "associated_institution": "相关机构",
    "associated_person": "相关人物", "influenced_by": "受影响于", "published_by": "出版方", "introduced_by": "提出者",
    "located_at": "位于", "occurred_at": "发生于", "derived_from": "派生于", "overlaps_with": "交叠于",
    "successor_of": "继起于", "predecessor_of": "先于", "source_of": "为…之源", "instantiates": "体现",
    "exemplified_by": "例证", "cited_by": "被引证", "has_subject": "论及", "subject_of": "被论及",
}


def canonical_bytes(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


def sha256_of(path: Path) -> str:
    return f"sha256:{hashlib.sha256(canonical_bytes(path)).hexdigest()}"


def norm_title(ku: dict) -> str:
    t = ku["title"]
    if "（" not in t and ku.get("en") and ku["en"] not in t:
        t = f"{t}（{ku['en']}）"
    return t


ALL_KUS = PILOT_KUS + KUS


def ku_frontmatter(ku: dict) -> str:
    ku = dict(ku, title=norm_title(ku))
    sources = []
    for (f, l1, l2) in ku["src"]:
        zh = FILE_ZH[f]
        sources.append({
            "citation": f"{CITATION}，{zh}。",
            "location": f"{zh}（行 {l1}-{l2}）",
            "evidence_ref": {
                "doc_id": DOC_ID,
                "source_file": f"02-sources/{DOC_ID}/{f}",
                "chapter_id": Path(f).stem,
                "chunk_id": None,
            },
        })
    relations = []
    for (target, rtype, note, ev_file) in ku.get("rel", []):
        relations.append({
            "target": target,
            "relation_type": rtype,
            "note": note,
            "evidence": f"来源：{FILE_ZH[ev_file]}（{DOC_ID}）",
        })
    memberships = [{"topic": f"topics/{t}.md", "role": r} for (t, r) in ku["topics"]]
    fm = {
        "title": ku["title"],
        "name_en": ku["en"],
        "type": ku["t"],
        "sub_type": ku.get("sub", ""),
        "tags": ku["tags"],
        "sources": sources,
        "created": TODAY,
        "updated": TODAY,
        "confidence": "medium",
        "consensus": "tentative",
        "source_count": len(sources),
        "last_verified": TODAY,
        "review_due": "2027-11-10",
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
    return yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, width=240)


def ku_body(ku: dict) -> str:
    lines = ["", "## 描述", "", ku["desc"], "", "## 核心内容", ""]
    for (k, v) in ku["core"]:
        lines.append(f"- **{k}**: {v}")
    lines += ["", "## 在层级体系中的位置", "",
              f"- primary_domain: {DOMAIN}",
              f"- primary_dimension: {ku['dim']}",
              f"- primary_theme: {ku['theme']}",
              f"- role_in_theme: {ku['role']}",
              "- topic_memberships: " + "；".join(f"topics/{t}.md（{r}）" for (t, r) in ku["topics"]),
              "- scope_note: 详见 frontmatter hierarchy_scope_note", "", "## 相关知识元", ""]
    related = [(t, rt, n) for (t, rt, n, _) in ku.get("rel", []) if t.split("/")[0] in TYPE_DIR.values()]
    if related:
        for (target, rtype, note) in related:
            title = next((k["title"] for k in ALL_KUS if f"{TYPE_DIR[k['t']]}/{k['slug']}.md" == target), target)
            lines.append(f"- [{title}](../{target})（{ROLE_ZH.get(rtype, rtype)}：{note}）")
    else:
        lines.append("- 本条目的关系经由其他知识元的反向关系建立（见 relation-index.yml）")
    lines += ["", "## 验证状态", "",
              "- evidence_status: source_backed",
              f"- last_verified: {TODAY}",
              "- no-data: 本条目仅基于单一来源（《世界设计史》第二卷导论），未执行外部权威核验",
              "- limits: consensus 保持 tentative；战争纪年、人物生卒等待 verify 流程外部核验后晋升",
              "- 卷二出版铭未见于本摄入语料，引用信息待核", "",
              "## 参考文献", "",
              f"1. {CITATION}。", ""]
    return "\n".join(lines)


def render_units() -> list[str]:
    written = []
    for ku in KUS:
        path = UNITS / TYPE_DIR[ku["t"]] / f"{ku['slug']}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        text = "---\n" + ku_frontmatter(ku) + "---\n" + ku_body(ku)
        path.write_text(text, encoding="utf-8")
        written.append(f"{TYPE_DIR[ku['t']]}/{ku['slug']}.md")
    return written


def build_blocks() -> tuple[dict, dict]:
    blocks = {}
    line_counts = {}
    for f in FILES:
        text = SRC_DIR.joinpath(f).read_text(encoding="utf-8-sig")
        total = len(text.splitlines())
        line_counts[f] = total
        start = 1
        idx = 1
        prefix = FILE_PREFIX[f]
        for (end, label) in BLOCK_SPECS[f]:
            real_end = total if end is None else min(end, total)
            if real_end < start:
                continue
            block_id = f"{prefix}-b{idx:02d}"
            blocks[block_id] = {
                "block_id": block_id,
                "source_file": f"02-sources/{DOC_ID}/{f}",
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
    return blocks, line_counts


def build_package(units_written: list[str]) -> None:
    blocks, line_counts = build_blocks()
    su_records = []
    su_blocks: dict[str, list[str]] = {}
    for (su_id, block_ids, summary, uncertainty) in SEMANTIC_UNITS:
        valid = [b for b in block_ids if b in blocks]
        su_blocks[su_id] = valid
        su_records.append({
            "semantic_unit_id": su_id,
            "source_blocks": valid,
            "summary": summary,
            "loss_note": "压缩叙述保留事实与判断，未保留原文修辞",
            "uncertainty": uncertainty or "无",
        })
        for b in valid:
            blocks[b]["semantic_unit_refs"].append(su_id)

    candidates = []
    for i, ku in enumerate(KUS, start=1):
        cid = f"cand-ku2-{i:03d}"
        origin = ku["su"][0] if ku["su"] else su_records[0]["semantic_unit_id"]
        ev_blocks = sorted({b for su in ku["su"] for b in su_blocks.get(su, [])})
        evidence_refs = []
        for b in ev_blocks:
            blk = blocks[b]
            evidence_refs.append({
                "doc_id": DOC_ID,
                "source_file": blk["source_file"],
                "chapter_id": Path(blk["source_file"]).stem,
                "line_start": blk["line_start"],
                "line_end": blk["line_end"],
            })
        candidates.append({
            "candidate_id": cid,
            "origin_type": "source",
            "origin_ref": origin,
            "candidate_type": "unit",
            "payload": {
                "ku_type": ku["t"],
                "slug": ku["slug"],
                "title": ku["title"],
                "written_to": f"03-knowledge/units/{TYPE_DIR[ku['t']]}/{ku['slug']}.md",
                "relations_count": len(ku.get("rel", [])),
                "knowledge_match": {"status": "novel", "target_refs": [], "searched": ["03-knowledge/units"]},
                "note": "与既有 56 个 KU 逐一比对类型与名称，无命中（苏联、奥斯曼等既有对象经由关系而非新建条目接入）",
            },
            "evidence_refs": evidence_refs,
            "state": "applied",
            "decision": {
                "status": "approved",
                "reason": "来源语义清晰、类型归属明确、与既有库无重复；状态按契约写为 tentative/source_backed",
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
            block["no_candidate_reason"] = "内容为背景性叙述，压缩进语义单元但未产生独立候选"

    PKG.mkdir(parents=True, exist_ok=True)
    ordered = sorted(blocks.values(), key=lambda b: (b["source_file"], b["line_start"]))
    with (PKG / "source-map.jsonl").open("w", encoding="utf-8") as h:
        for block in ordered:
            h.write(json.dumps(block, ensure_ascii=False) + "\n")
    with (PKG / "semantic-units.jsonl").open("w", encoding="utf-8") as h:
        for rec in su_records:
            h.write(json.dumps(rec, ensure_ascii=False) + "\n")
    with (PKG / "candidate-ledger.jsonl").open("w", encoding="utf-8") as h:
        for rec in candidates:
            h.write(json.dumps(rec, ensure_ascii=False) + "\n")

    reviewed = sum(1 for b in blocks.values() if b["read_status"] in {"read", "merged", "excluded_with_reason"})
    without_candidate = sum(1 for b in blocks.values() if not b["candidate_refs"] and not b.get("no_candidate_reason"))
    scope_lines_total = sum(line_counts.values())
    mapped: dict[str, list] = {}
    for b in blocks.values():
        mapped.setdefault(b["source_file"], []).append((b["line_start"], b["line_end"]))
    covered = sum(end - start + 1 for spans in mapped.values() for (start, end) in spans)

    source_assets = [{"path": f"02-sources/{DOC_ID}/{f}", "sha256": sha256_of(SRC_DIR / f)} for f in FILES]
    payload = {
        "fingerprint_mode": "text_crlf_to_lf_v1",
        "source_assets": sorted(source_assets, key=lambda a: a["path"]),
    }
    input_fp = "sha256:" + hashlib.sha256(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()

    summary_lines = [
        "# 2020-margolin-whd2-introduction 蒸馏总结", "",
        f"生成日期：{TODAY}　处理 profile：compact-v4", "",
        "## 覆盖", "",
        f"- 范围：卷二导论 1 个文件（{scope_lines_total} 行），逐块阅读覆盖 100%",
        f"- source blocks：{len(blocks)}；semantic units：{len(su_records)}；candidates：{len(candidates)}（全部为 KU）",
        "",
        "## 决策", "",
        f"- {len(KUS)} 个新 KU 全部经 Agent 裁决 approved 并写回 03-knowledge/units",
        "- 知识元初始状态：confidence=medium、consensus=tentative、evidence_status=source_backed",
        "- 本批次为'串联'批次：20 个新 KU 与既有 56 个 KU 经 source_of/successor_of/derived_from/predecessor_of/instantiates/exemplified_by/overlaps_with 等关系接入同一连通网络；苏联、奥斯曼帝国等既有孤立对象由新事件反向关系接入",
        "- 战争与政治条目统一挂载 E.1（设计与政治经济体）；苏联、奥斯曼等政治实体承接卷一既有条目",
        "",
        "## 未解决项（研究债务）", "",
        "- 导论称'1929年希特勒与苏联签署和平协定'，通行史实为1939年；中译纪年疑误，已按来源记录并标注",
        "- 卷二中译本出版铭未见于语料，引用信息待核",
        "- 卷二第20—37章正文未摄入，属后续 ingest 包范围",
        "",
        "## 状态诚实", "",
        "机械校验通过不等于语义覆盖被接受；本包 semantic_acceptance 记录 Agent 复读验收（accepted_with_findings）。",
        "",
    ]
    (PKG / "summary.md").write_text("\n".join(summary_lines), encoding="utf-8")

    manifest = {
        "doc_id": DOC_ID,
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
            "scope_assets_total": len(FILES),
            "scope_assets_reviewed": len(FILES),
            "scope_lines_total": scope_lines_total,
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
            "acceptance_boundary": "Agent 对导论全文逐段复读；发现为'1929年希特勒与苏联签署和平协定'的纪年疑误与卷二出版铭缺失，均已记录，未构成知识遗漏。",
        },
        "outputs": {
            "units_written": units_written,
        },
    }
    output_hashes = {}
    for name in ("source-map.jsonl", "semantic-units.jsonl", "candidate-ledger.jsonl", "summary.md"):
        output_hashes[name] = "sha256:" + hashlib.sha256(canonical_bytes(PKG / name)).hexdigest()
    manifest["output_hashes"] = output_hashes
    (PKG / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    units_written = render_units()
    build_package(units_written)
    print(json.dumps({
        "units": len(units_written),
        "package": PKG.as_posix(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
