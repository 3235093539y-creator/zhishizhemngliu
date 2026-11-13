#!/usr/bin/env python3
"""Third distillation batch: World History of Design vol II, chapter 21 (Weimar Germany 1918-1933).

Source: 02-sources/2020-margolin-whd2-ch21-weimar/ch21-weimar.md (595 lines).
Renders (idempotently):
1. 58 new KU files under 03-knowledge/units/
2. 04-processing/2020-margolin-whd2-ch21-weimar/ compact-v4 package
3. Cross-batch enrichment: appends ch21-sourced relations + source entries to two
   existing KUs written by build_whd2_introduction.py
   (terms/streamlined-design.md -> Edmund Rumpler 1921 origin;
    persons/jan-tschichold.md  -> Moholy-Nagy / Lissitzky / Bauhaus 1923 influences).

RUN ORDER: build_pilot_distillation.py -> build_whd2_introduction.py -> THIS SCRIPT
-> relation/translation/discovery/graph/health/gallery builders. The enrichment step
overwrites the two enriched files, so this script must run after build_whd2_introduction.

Semantic content was decided by the agent's full reading of the chapter (595 lines,
two passes); this script only renders the adjudicated semantics. It never invents facts.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parents[2]
SRC_DIR = BASE / "02-sources" / "2020-margolin-whd2-ch21-weimar"
PKG = BASE / "04-processing" / "2020-margolin-whd2-ch21-weimar"
UNITS = BASE / "03-knowledge" / "units"
TODAY = "2026-11-10"
DOC_ID = "2020-margolin-whd2-ch21-weimar"
# 卷二中译本出版铭未见于已摄入语料，据卷一同套书推定江苏凤凰美术出版社，待核。
CITATION = "维克多·马格林：《世界设计史》第二卷，中译本（出版铭待核；与第一卷同套，江苏凤凰美术出版社）"

DOMAIN = "world-design-history"

FILES = ["ch21-weimar.md"]
FILE_ZH = {"ch21-weimar.md": "第21章 魏玛德国"}

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_pilot_distillation import KUS as PILOT_KUS, TYPE_DIR  # noqa: E402
from build_whd2_introduction import KUS as WHD2_KUS  # noqa: E402

BLOCK_SPECS = {
    "ch21-weimar.md": [
        (5, "章题与战败背景（1918—1933）"),
        (13, "魏玛共和国建立与政治经济动荡，至1933年希特勒任总理"),
        (27, "制造联盟、艺术委员会与十一月学社：战后手工理想的回潮"),
        (70, "柏林达达：反共和国的先锋艺术与蒙太奇"),
        (105, "德国构成派：李西茨基、凡·杜斯伯格、施维特斯的国际前卫网络"),
        (168, "魏玛时期的包豪斯（1919—1925）：宣言、基础课与1923转向"),
        (176, "合理化设计：泰勒制、德国标准委员会与DIN"),
        (221, "国产货：玻璃、陶瓷与汽车工业"),
        (269, "德绍包豪斯：格罗皮乌斯时代（校舍、钢管家具、包豪斯丛书）"),
        (279, "迈耶时期：社会学建筑与政治化，包豪斯旅赴苏"),
        (285, "米斯时代与包豪斯终结（1933年8月）"),
        (301, "其他设计院校：哈雷、伊顿学校与黎曼学校"),
        (356, "建筑与新室内：新法兰克福、魏森霍夫与钢管家具谱系"),
        (364, "广告、大众传媒与政治宣传总论"),
        (397, "商业艺术：霍尔韦恩、伯恩哈特与《国际广告艺术》"),
        (415, "字体设计：几何体、未来体、卡贝尔与种族主义命名"),
        (438, "新版式：奇肖尔德准则与纳粹的'文化布尔什维克'指控"),
        (450, "画报出版社：《柏林画报》与新闻摄影"),
        (488, "左翼平面设计：马利克出版社、明岑贝格与《工人画报》"),
        (None, "参考文献与文献综述"),
    ],
}

FILE_PREFIX = {"ch21-weimar.md": "ch21"}

# ---------------------------------------------------------------- semantic units

SEMANTIC_UNITS = [
    ("su-w-1", ["ch21-b01", "ch21-b02"], "德国一战战败、德皇出逃，1918.11.9社会民主党宣布共和；魏玛宪法赋予女性选举权；左右翼极端组织并立；1923恶性通胀（面包数小时内涨40-50倍）、1924道威斯计划与美国短期借款、1927生产恢复至1913年水平、1929美股崩盘、1933.1.30希特勒成为共和国首脑。", ""),
    ("su-w-2", ["ch21-b03"], "制造联盟战后重建中部分成员倾向手工生产：主席波尔兹格1919.9演讲将工业生产视为逐利者、艺术与手工视为价值坚守者，遭制造商博世愤慨反驳；艺术委员会与十一月学社等左翼团体反感工业设计；格罗皮乌斯与陶特持工作者协会式手工业乌托邦；1921年起联盟重新关注德国工业产品质量。", ""),
    ("su-w-3", ["ch21-b04"], "柏林达达：胡尔森贝克1917年自苏黎世带回'达达'之名；马利克出版社发行左翼出版物；赫尔穆特·赫兹菲尔德改名为约翰·哈特菲尔德；蒙太奇成为有反抗精神的技术，原始图像多取自《柏林画报》等主流媒体；豪斯曼、霍克、格罗兹为核心；1920年夏第一国际达达展为运动顶点；哈特菲尔德将蒙太奇发展为政治鼓动手段并自称为'技术员'。", ""),
    ("su-w-4", ["ch21-b05"], "德国构成派活跃于1922-1923年，先锋多为非德国人（杜斯伯格、李西茨基、莫霍利·纳吉）；李西茨基与爱伦堡合编两期《物象》，封面以黑色斜线建构动感，1922年为柏林范迪门画廊'第一届俄罗斯博览会'设计封面，将字母视作构成元素；施维特斯在汉诺威开展'墨茨'单人运动，1923年不定期出版同名杂志，第四期刊出李西茨基《版式形貌》宣言；墨茨广告中心服务百利金等商业客户。", ""),
    ("su-w-5", ["ch21-b06"], "包豪斯1919年成立于魏玛，沿用凡·德·维尔德校舍；宣言要求一切手工业置于大建筑体系下，封面为法宁格木刻；工作室设'形式导师'与'工作室导师'双轨；伊顿基础课以对比理论为中心（含拜火教信仰影响）；1923年莫霍利·纳吉取代伊顿，成为第一位对工业设计产生浓厚兴趣的教员，金属工作室转向几何造型灯具；萨默菲尔德别墅与霍恩街住宅为手工艺阶段代表；1923年展览在图林根政府压力下举办，格罗皮乌斯发表结合艺术与技术的演讲，拜耳展览图册封面为现代风格转折，莫霍利在目录发表《新版式》随笔并称'摄影是新海报艺术的核心'，参观展览的奇肖尔德深受启发；1924年图林根议会缩减经费关闭学校。", ""),
    ("su-w-6", ["ch21-b07"], "20年代管理者更关注组织与生产效率而非产品形式；合理化运动由德国标准委员会（1916年成立，初为军用设备定标准）倡导，覆盖零部件及全部制造业，其工业标准称DIN；DIN在图形设计中的最大影响是引入纸张标准尺寸。", ""),
    ("su-w-7", ["ch21-b08"], "国产货：马克斯与华根菲尔德为耶拿玻璃厂设计辛特拉咖啡壶；弗里德兰德-维尔登海恩与佩特里使柏林皇家瓷厂（KPM）成为现代陶瓷生产引领者，格雷奇1931年为阿茨贝格设计1382型功能主义餐具；汽车工业中欧宝1924年'树蛙'为德国第一款流水线生产的大众汽车（通用1929年收购欧宝），仑普勒1921年'泪滴车'提出流线型概念，1926年戴姆勒与奔驰合并为梅赛德斯-奔驰；1922年德国有超100家车厂，1933年仅存16家；正文称宝马'成立于1928年'（通行史实公司前身1916年成立，待核）。", ""),
    ("su-w-8", ["ch21-b09"], "德绍包豪斯（1925复校，赫西市长支持）：工作室定义为'为批量生产新范本不断尝试的实验室'；布劳耶掌管家具工作室并设计瓦西里椅（1925，镀镍钢管框架，为康定斯基设计故得名，经其柏林'标准家具'公司入市）；布兰德金属工作室灯具由莱比锡康汀·马修公司生产（康登床头灯）；斯托尔兹执掌纺织工作室转向机器化新材料；拜耳将绘画工作室转为广告与印刷并设计小写'通用'字母表（1925）；包豪斯丛书1925-1929原计划50本出版14本；1928年格罗皮乌斯、拜耳、莫霍利、布劳耶同期辞职。", ""),
    ("su-w-9", ["ch21-b10"], "迈耶时期（1928-1930）：带来科学、工程与社会学讲师；家具工作室并入金属工作室研究廉价家具；1929莱比锡'人民公寓'与1930莫斯科展；舍佩尔墙纸仅第一年销售450万卷；容许共产党员入校并与莫斯科紧密联系，1930年德绍市政委员会命其辞职，携'包豪斯旅'赴苏参加斯大林第一个五年计划建筑项目。", ""),
    ("su-w-10", ["ch21-b11"], "米斯时代（1930-1933）：重心转向建筑，家具、金属与壁画整合为室内设计学院（1932年起莱许掌管）；1932年末纳粹党人占多数的德绍议会关闭包豪斯，米斯迁校柏林电话工厂，1933年8月被迫关闭；包豪斯的社会主义、共产主义与现代主义价值观均与纳粹政党看法截然不同。", ""),
    ("su-w-11", ["ch21-b12"], "其他设计院校：哈雷艺术和设计学院（Burg Giebichenstein，1915年泰尔施创办）与包豪斯关系最紧密，马克斯1928年任校长，奥特、迪克曼、弗里德兰德-维尔登海恩、廷佩尔等包豪斯学生随往；伊顿1926年在柏林开办自己的学校（含日本画课程）；黎曼学校1902年创办，以橱窗展示为特色，20年代末学生超1000人。", ""),
    ("su-w-12", ["ch21-b13"], "建筑与新室内：陶特布里茨住宅（马蹄形，GEHAG投资）；'新法兰克福'为多学科团队，梅采用模块化组件与平顶（被纳粹作种族化解读），克莱默与舒斯特创造廉价标准化家具并由非营利机构豪斯特量产，许特·利霍茨基设计法兰克福厨房（1926，受比彻与弗雷德里克家政效率研究启发，工厂预制现场组装）；梅率设计队赴苏联马格尼托格尔斯克（正文时间表述'1925年到1930年间'与通行史实1930年起不符，待核）；1926年制造联盟转向建筑，1927年魏森霍夫展由米斯主持、格罗皮乌斯/贝伦斯/柯布西耶等参加，'无任何社会议程'；悬臂椅谱系：斯坦第一把悬臂椅（煤气管）→米斯MR10（1927镀铬）→布劳耶西斯卡椅（1928钢管+木+藤）；托尼特率先量产钢管家具（首推布劳耶19件设计）；巴塞罗那德国馆（1929）与图根德哈特住宅椅子。", ""),
    ("su-w-13", ["ch21-b14", "ch21-b15"], "广告与商业艺术：魏玛大众传媒增长迅速，德国报纸杂志多于任何国家；'国际广告艺术'（Gebrauchsgraphik）名称应用最广并成为重要商业艺术杂志（正文一处作1926年出版、另一处作'自1924年出现'，与参考文献1924-1938不一致，待核）；慕尼黑霍尔韦恩为海报领头人（描绘上流社会与殖民地心态）；柏林罗森接手伯恩哈特工作室；埃姆克被安斯利称为'现代保守主义者'；弗伦策尔主编《国际广告艺术》并推崇美国广告；1933年纳粹以德国黑体字母庆典取代国际现代主义。", ""),
    ("su-w-14", ["ch21-b16"], "字体设计：艾尔巴尔1926年'几何体'为德国最早的现代几何无衬线（师承约翰斯顿学生西蒙斯）；伦纳'未来体'（1927鲍尔铸字厂使用）成为广告设计最常用字体，与拜耳'普遍'字体相关但含小号文本字样；柯赫为金世博设计'卡贝尔'与'诺伊兰'；铸字业出现种族主义命名（蒙纳'奥赛罗'、鲍尔'黑人'）；特朗普与施耐德勒的斯图加特学校主张版式兼顾书法与图像准则。", ""),
    ("su-w-15", ["ch21-b17"], "新版式：奇肖尔德为倡导者，1923年参观包豪斯展受莫霍利与李西茨基影响；1925年10月在德国印刷期刊特刊发表基本排版法则（十项准则：禁装饰、全部无衬线、非对称排列等——发表期刊一处译作《印刷信息》另一处译作《版式传播》，同刊异译）；1928年出版《新版式》专著；布肖茨与肯尼斯1924年在波鸿创办德国第一个现代图像设计工作室'广告构造'；1928年施维特斯创'新广告设计师环'并出版《注视》；纳粹将新版式视为左翼国际主义，奇肖尔德被打上'文化布尔什维克'烙印移居瑞士；新版式在荷兰、瑞士、捷克斯洛伐克持续发展。", ""),
    ("su-w-16", ["ch21-b18"], "画报出版社：《柏林画报》（1892年创立）为第一本画报杂志，1928年销量160万册，隶属乌尔斯坦因；科尔夫任编辑培养摄影记者，洛伦特（慕尼黑画报）以双页排版与叙事组织成为艺术总监模范；轻便相机（巴纳克1913年发明莱卡、1925年阿曼诺克斯）使摆脱平板相机成为可能；1933年后绝大多数摄影记者离开德国，助法Vu、英《图片邮报》、美《生活》按德国模式创办画报。", ""),
    ("su-w-17", ["ch21-b19"], "左翼平面设计：马利克出版社1922-1933年出版左翼书籍，哈特菲尔德任艺术总监以蒙太奇封面著称（图霍夫斯基名言'愿成为马利克出版社的书皮封套'），1927年为辛克莱《油》设计封面；古腾堡读书俱乐部与图书行会（1924）提供廉价书籍，奇肖尔德为图书行会设计封面；明岑贝格的国际工人救济组织（1921年列宁要求组织援俄饥荒）出版《工人画报》（AIZ，前身《苏联画报》，1924年起拥有广泛工人读者），1930年哈特菲尔德加入（发行量45万册），1932年发表嘲讽希特勒的《超人阿道夫》系列；1933年AIZ迁布拉格经走私渠道入德，1939年停刊。", ""),
    ("su-w-18", ["ch21-b20"], "参考文献：本章综述魏玛文化（威利特）、包豪斯（温勒、怀特佛德、纽曼、奈丁格）、图像设计（安斯利、卡巴加、黑勒）、版式（卡特、伯克、西纳蒙、麦克莱恩）、哈特菲尔德（帕赫尼克）、画报与新闻摄影（弗罗因德、吉达尔）等研究谱系；含马格林本人《乌托邦的奋斗：罗德琴科、李西茨基、莫霍利·纳吉，1917-1946》。", ""),
]

# ---------------------------------------------------------------- KU specs

KUS = [
    # ---- polity ----
    dict(t="polity", slug="weimar-republic", title="魏玛共和国（Weimar Republic）", en="Weimar Republic", sub="战间期德国政体",
         desc="1918—1933年的德国共和政体：一战战败终结1871年以来两代君主政权，1918年11月9日社会民主党宣布共和；因安全考量议会在魏玛召开并制定新宪法（赋予女性选举权，'当时的欧洲堪称自由之最'）；共和国内左右翼极端组织并立，14年间价值冲突贯穿艺术、建筑、设计、文学与音乐领域；1923年恶性通胀后经道威斯计划短期复苏，1929年崩盘后政治混乱，1933年1月30日希特勒成为共和国首脑。",
         core=[("date", "1918—1933（1933.1.30希特勒任总理）"), ("constitution", "魏玛宪法：议会于魏玛制定，赋予女性选举权"),
               ("context", "表现主义海报曾被社会民主党用于竞选动员（克莱因、富克斯、佩克斯坦）"),
               ("note", "章首标注时段 1918—1933")],
         tags=["魏玛", "战间期", "设计政治语境"],
         src=[("ch21-weimar.md", 1, 13)],
         dim="E", theme="E.1", role="historical_context", topics=[("design-under-political-economy", "historical_context")],
         rel=[("events/first-world-war.md", "derived_from", "德国战败终结君主政权，社会民主党1918.11.9宣布共和", "ch21-weimar.md"),
              ("persons/adolf-hitler.md", "associated_person", "民主政权最大竞争对手，1933.1.30成为共和国首脑", "ch21-weimar.md"),
              ("institutions/bauhaus.md", "associated_institution", "包豪斯兴衰与共和国相始终（1919—1933），1933年8月被迫关闭", "ch21-weimar.md")],
         su=["su-w-1"]),
    # ---- events ----
    dict(t="event", slug="dawes-plan-1924", title="道威斯计划（Dawes Plan 1924）", en="Dawes Plan", sub="经济事件",
         desc="1924年制定的赔款支付计划，稳定了德国金融状况；来自美国投资者的大量短期借款令德国经济大幅改善，1927年生产恢复到1913年水平；1929年美国股市崩盘后借款被召回，结果却是政治上的一片混乱，纳粹党在痛苦、失望与愤懑中获得更多权力。",
         core=[("date", "1924"), ("result", "金融稳定、经济复苏至1913年水平；1929年后美国借款回抽引发政治混乱"),
               ("follows", "1923年食物与能源短缺、面包价格数小时内上涨40至50倍的恶性通胀")],
         tags=["赔款", "经济复苏"],
         src=[("ch21-weimar.md", 13, 13), ("ch21-weimar.md", 171, 172)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("events/1929-great-depression.md", "predecessor_of", "1929年美股崩盘召回美国短期借款，终结道威斯稳定，纳粹坐大", "ch21-weimar.md"),
              ("polities/weimar-republic.md", "overlaps_with", "道威斯计划为魏玛共和国'黄金二十年代'的经济基础", "ch21-weimar.md")],
         su=["su-w-1"]),
    dict(t="event", slug="first-international-dada-fair-1920", title="第一国际达达展（First International Dada Fair 1920）", en="First International Dada Fair", sub="展览事件",
         desc="1920年夏天柏林达达派走到顶点时的展览，成为运动的高潮；一连串画作、物品与标识唤醒观展公众，令其严肃正视达达关于艺术终结的宣言；鲁道夫·施力希特悬挂于天花板的猪头与军服并列作品以嘲讽军队，如同蒙太奇艺术。",
         core=[("date", "1920年夏"), ("location", "柏林"), ("result", "柏林达达运动顶点；此后哈特菲尔德转向共产主义出版物投稿")],
         tags=["达达", "先锋派展览"],
         src=[("ch21-weimar.md", 68, 70)],
         dim="D", theme="D.1", role="evidence_event", topics=[("print-and-exhibition-culture", "evidence_event")],
         rel=[("places/berlin.md", "occurred_at", "1920年于柏林举办", "ch21-weimar.md"),
              ("persons/john-heartfield.md", "associated_person", "参展者，展后转向共产主义出版物", "ch21-weimar.md")],
         su=["su-w-3"]),
    dict(t="event", slug="bauhaus-1923-exhibition", title="包豪斯1923年展览（Bauhaus Exhibition 1923）", en="Bauhaus Exhibition 1923", sub="展览事件",
         desc="在办校资金支持者图林根政府不断施压下，格罗皮乌斯发起的汇集各工作室学生作品的四年成果展，'后来成为公众关系案例中的成功典范'；格罗皮乌斯在展中发表演讲阐述结合艺术与技术的新理念；拜耳设计的展览图册封面以巨大无衬线字体（蓝红交替）成为转折性设计；莫霍利·纳吉在图册发表《新版式》随笔并宣称'摄影是新海报艺术的核心'；参观展览的年轻版式设计师奇肖尔德受到极大启发。",
         core=[("date", "1923"), ("location", "魏玛"), ("organizer", "包豪斯／格罗皮乌斯"),
               ("result", "'艺术与技术'新理念的公开展示；霍恩街住宅为展览示范住宅")],
         tags=["包豪斯", "公众关系案例"],
         src=[("ch21-weimar.md", 156, 168)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("persons/jan-tschichold.md", "associated_person", "参观后受现代设计影响转变风格", "ch21-weimar.md"),
              ("places/weimar.md", "occurred_at", "于魏玛举办", "ch21-weimar.md")],
         su=["su-w-5"]),
    dict(t="event", slug="weissenhof-exhibition-1927", title="魏森霍夫国际建筑展（Weissenhof Exhibition 1927）", en="Weissenhof Exhibition", sub="展览事件",
         desc="1926年制造联盟决定次年在斯图加特举办的盛大住宅设计展，米斯·凡·德·罗主持；被设置于米斯设计的公寓大楼内，设计师均为欧洲建筑界领军人物（格罗皮乌斯、贝伦斯、勒·柯布西耶、夏隆、布儒瓦、斯坦、乌德）；'尽管有斯坦与乌德为低收入群体设计的联排住宅存在，但这个展览并无任何社会议程'；钢管椅被广泛展示，托尼特公司由此发现新设计市场。",
         core=[("date", "1927"), ("location", "斯图加特"), ("organizer", "德意志制造联盟；艺术指导米斯·凡·德·罗"),
               ("result", "建筑设计最先进思想的展示平台；钢管家具的市场起点")],
         tags=["制造联盟", "住宅展", "现代建筑"],
         src=[("ch21-weimar.md", 331, 356)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[("persons/mies-van-der-rohe.md", "associated_person", "展览主持与艺术指导", "ch21-weimar.md"),
              ("institutions/thonet.md", "associated_institution", "展上钢管椅展示令托尼特发现潜在市场", "ch21-weimar.md")],
         su=["su-w-12"]),
    dict(t="event", slug="form-ohne-ornament-exhibition-1924", title="「无装饰的形式」展（Form ohne Ornament 1924）", en="Form ohne Ornament", sub="展览事件",
         desc="1924年德意志制造联盟组织的展览，所有展品无论机器生产还是手工制作都没有任何装饰；'明确地显示出制造联盟正在逐渐摆脱战后的即时表现主义理想，转而支持新写实主义的理性审美观念'；再次提出工业生产标准化问题。",
         core=[("date", "1924"), ("organizer", "德意志制造联盟"),
               ("result", "联盟转向新写实主义（Neue Sachlichkeit）理性审美的标志")],
         tags=["制造联盟", "反装饰"],
         src=[("ch21-weimar.md", 171, 172)],
         dim="E", theme="E.1", role="evidence_event", topics=[("design-under-political-economy", "evidence_event")],
         rel=[],
         su=["su-w-6"]),
    # ---- persons ----
    dict(t="person", slug="walter-gropius", title="沃尔特·格罗皮乌斯（Walter Gropius）", en="Walter Gropius", sub="建筑师、包豪斯首任校长",
         desc="（1883—1969）战前曾短暂任职于彼得·贝伦斯工作室（为AEG进行设计指导），与阿道夫·迈耶合作设计了德国最早的玻璃幕墙建筑法格斯鞋楦厂；1919年4月成为魏玛包豪斯校长，将艺术工作者协会理念融合为包豪斯宣言，要求一切手工业置于大建筑体系下；1923年展览发表'艺术与技术'结合的新理念；德绍时期将工作室定义为'为批量生产新范本不断尝试的实验室'，完成德绍校舍；1928年在学校最盛时辞职；1930年代为阿德勒公司设计平直无装饰车身（6型/8型，销量有限）。从未解释从深谙工业设计的建筑师转向手工业拥护者的缘由。",
         core=[("name_original", "Walter Gropius"), ("dates", "1883—1969"), ("occupation", "建筑师、包豪斯校长（1919—1928）"),
               ("works", "法格斯鞋楦厂、包豪斯宣言、德绍包豪斯校舍"),
               ("note", "工作者协会与制造联盟成员；与陶特同为联盟内激进派")],
         tags=["包豪斯", "现代建筑"],
         src=[("ch21-weimar.md", 23, 23), ("ch21-weimar.md", 107, 113), ("ch21-weimar.md", 223, 269), ("ch21-weimar.md", 219, 219)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "首任校长（1919—1928）", "ch21-weimar.md"),
              ("institutions/deutscher-werkbund.md", "member_of", "制造联盟成员，与陶特同为激进派", "ch21-weimar.md")],
         su=["su-w-2", "su-w-5", "su-w-8"]),
    dict(t="person", slug="peter-behrens", title="彼得·贝伦斯（Peter Behrens）", en="Peter Behrens", sub="建筑师、设计师",
         desc="战前作为设计指导为德国通用电气公司（AEG）创造的产品审美成绩，成为20年代该公司未能超越的标杆；格罗皮乌斯战前曾短暂任职于其工作室；1927年参加魏森霍夫展，与格罗皮乌斯、勒·柯布西耶等同为参展领军建筑师。",
         core=[("name_original", "Peter Behrens"), ("occupation", "建筑师、AEG设计指导（战前）"),
               ("note", "本章未给出生卒年（待核）")],
         tags=["AEG", "工业设计先驱"],
         src=[("ch21-weimar.md", 23, 23), ("ch21-weimar.md", 174, 174), ("ch21-weimar.md", 331, 331)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/aeg.md", "associated_institution", "战前设计指导，其成绩为20年代AEG未能超越的标杆", "ch21-weimar.md"),
              ("persons/walter-gropius.md", "influenced", "格罗皮乌斯战前曾任职其工作室", "ch21-weimar.md")],
         su=["su-w-7", "su-w-12"]),
    dict(t="person", slug="johannes-itten", title="约翰内斯·伊顿（Johannes Itten）", en="Johannes Itten", sub="包豪斯基础课程导师",
         desc="（1888—1967）瑞士艺术家，被格罗皮乌斯聘请担任包豪斯基础课程（Vorkurs）教学；以对比理论为中心（纹理雕刻木板、对比色关系、羽毛软藤绳等特殊材质雕塑、自然写生与名作构成分析），培养每个学生的创造性'完人'；对拜火教（Mazdaznan）精神信仰极为崇拜并灌输给新生（食堂因此仅提供素食）；1923年离开包豪斯，其基础课由莫霍利·纳吉接管；1926年在柏林开办自己的学校，课程根植于其包豪斯基础课，1932年前后开设日本画课程。",
         core=[("name_original", "Johannes Itten"), ("dates", "1888—1967"), ("occupation", "包豪斯基础课程导师（至1923）"),
               ("contribution_scope", "对比理论为基础的Vorkurs；1926年柏林伊顿学校")],
         tags=["包豪斯", "基础课", "色彩对比"],
         src=[("ch21-weimar.md", 119, 137), ("ch21-weimar.md", 297, 297)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "基础课程导师（1919—1923）", "ch21-weimar.md"),
              ("persons/laszlo-moholy-nagy.md", "replaces", "1923年由莫霍利·纳吉接管其基础课程", "ch21-weimar.md")],
         su=["su-w-5", "su-w-11"]),
    dict(t="person", slug="wassily-kandinsky", title="瓦西里·康定斯基（Wassily Kandinsky）", en="Wassily Kandinsky", sub="包豪斯教员",
         desc="（1866—1944）俄罗斯艺术家，包豪斯教员；其基础设计课程是对伊顿基础课程的补充；与保罗·克利主要在工作室之外教学，理论依然对工作室生产产生影响；布劳耶1925年的钢管椅因其为康定斯基设计而得名为'瓦西里椅'。",
         core=[("name_original", "Wassily Kandinsky"), ("dates", "1866—1944"), ("occupation", "包豪斯教员"),
               ("contribution_scope", "基础设计理论（《点线面》收入包豪斯丛书）")],
         tags=["包豪斯", "抽象艺术"],
         src=[("ch21-weimar.md", 131, 131), ("ch21-weimar.md", 241, 241), ("ch21-weimar.md", 267, 267)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "魏玛/德绍时期教员", "ch21-weimar.md")],
         su=["su-w-5", "su-w-8"]),
    dict(t="person", slug="laszlo-moholy-nagy", title="拉兹洛·莫霍利·纳吉（László Moholy-Nagy）", en="László Moholy-Nagy", sub="包豪斯教员",
         desc="匈牙利艺术家，德国构成派核心成员之一；1923年加入包豪斯教员团队，接管伊顿的基础课程并成为金属工作室形式导师，是'第一位对工业设计产生浓厚兴趣的教员'，在其努力下包豪斯开始成为工业产品蓝本设计的引领者；在金属工作室倡导简约且富有功能性的设计样式；1923年包豪斯展览图册中发表《新版式》随笔，宣称'一切版式都应无碍于交流'、'摄影是新海报艺术的核心'，是对德国商业艺术行业的直接挑战，'现代图形设计吹响的第一声号角'；德绍时期与亚伯斯共同承担基础课程，管理金属工作室至1928年辞职；为包豪斯丛书多数著作做设计（几何元素封面、摄影与无相机摄影），丛书封面'在德国风靡一时'。",
         core=[("name_original", "László Moholy-Nagy"), ("occupation", "包豪斯教员（1923—1928）"),
               ("contribution_scope", "基础课程、金属工作室、新版式理论、包豪斯丛书设计"),
               ("note", "本章未给出生卒年（待核）")],
         tags=["包豪斯", "构成主义", "新版式", "摄影"],
         src=[("ch21-weimar.md", 72, 72), ("ch21-weimar.md", 137, 141), ("ch21-weimar.md", 164, 166), ("ch21-weimar.md", 229, 269)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "教员（1923—1928）", "ch21-weimar.md"),
              ("persons/johannes-itten.md", "replaces", "1923年接管伊顿基础课程", "ch21-weimar.md")],
         su=["su-w-4", "su-w-5", "su-w-8"]),
    dict(t="person", slug="marcel-breuer", title="马塞尔·布劳耶（Marcel Breuer）", en="Marcel Breuer", sub="包豪斯家具工作室导师",
         desc="（1902—1981）匈牙利籍包豪斯学生后成为德绍家具工作室导师；早期家具呈现非洲风格与匈牙利民间艺术传统，后转向里特维尔德式线形结构（1922年樱桃木椅以织物代替木板）；1925年设计瓦西里椅（镀镍钢管框架，灵感可能来自自行车车把，为康定斯基设计而得名），后经自己在柏林开设的'标准家具'公司入市未获成功；1928年设计'西斯卡'悬臂椅（仅结构部分用钢管，靠背椅面用黑色木材与紧绷藤条）；与米斯、斯坦共享对'正式的优雅'的关注，坚信'无风格'现代居室形式以避免用户先入为主的观念。",
         core=[("name_original", "Marcel Breuer"), ("dates", "1902—1981"), ("occupation", "包豪斯家具工作室导师"),
               ("works", "瓦西里椅（1925）、西斯卡椅（1928）、萨默菲尔德别墅大厅家具")],
         tags=["包豪斯", "钢管家具"],
         src=[("ch21-weimar.md", 148, 150), ("ch21-weimar.md", 239, 241), ("ch21-weimar.md", 348, 348)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "家具工作室学生（魏玛）→导师（德绍）", "ch21-weimar.md"),
              ("institutions/thonet.md", "associated_institution", "其钢管椅设计后由托尼特买断并量产", "ch21-weimar.md")],
         su=["su-w-5", "su-w-8", "su-w-12"]),
    dict(t="person", slug="herbert-bayer", title="赫伯特·拜耳（Herbert Bayer）", en="Herbert Bayer", sub="包豪斯广告与印刷工作室导师",
         desc="（1900—1985）包豪斯学生后成为德绍时期绘画/广告与印刷工作室导师，负责包豪斯全部图像设计（文具、手册、日程表）；1923年展览图册封面使用巨大蓝红交替的无衬线字体，'创造了一种具有鲜明现代风格的封面形式'，是学校手工艺幻想变化的标志；接受博斯曼《演讲与写作》观点（大写字母无效率），以纯小写字母设计'通用'（universal）字母表（1925），排斥传统罗马字母、以圆环和弧线组合画面；1928年与格罗皮乌斯同期辞职；迈耶时期被调往广告、商业艺术及印刷实验室。",
         core=[("name_original", "Herbert Bayer"), ("dates", "1900—1985"), ("occupation", "包豪斯广告与印刷工作室导师"),
               ("contribution_scope", "小写'通用'字母表（1925）；包豪斯整体图像设计")],
         tags=["包豪斯", "无衬线字体", "广告设计"],
         src=[("ch21-weimar.md", 164, 164), ("ch21-weimar.md", 229, 229), ("ch21-weimar.md", 257, 265)],
         dim="D", theme="D.1", role="key_person", topics=[("print-and-exhibition-culture", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "广告与印刷工作室导师（德绍）", "ch21-weimar.md")],
         su=["su-w-5", "su-w-8", "su-w-9"]),
    dict(t="person", slug="marianne-brandt", title="玛瑞安·布兰德（Marianne Brandt）", en="Marianne Brandt", sub="包豪斯金属工作室设计师",
         desc="（1893—1983）金属工作室'唯一的女性'，与同学一起运用莫霍利结构主义绘画与雕塑中的圆环、半球及几何形体设计茶壶、水罐和果盘；其知名设计床头灯'康登'（Kandem）由莱比锡康汀·马修公司生产（可旋转支架自由变换照射角度）；格罗皮乌斯时期包豪斯最成功的产品即金属工作室的灯具设计。",
         core=[("name_original", "Marianne Brandt"), ("dates", "1893—1983"), ("occupation", "包豪斯金属工作室设计师"),
               ("contribution_scope", "几何造型金属器皿与康登灯具")],
         tags=["包豪斯", "金属工作室", "女性设计师"],
         src=[("ch21-weimar.md", 139, 139), ("ch21-weimar.md", 243, 255)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "金属工作室（魏玛/德绍）", "ch21-weimar.md")],
         su=["su-w-5", "su-w-8"]),
    dict(t="person", slug="hannes-meyer", title="汉斯·迈耶（Hannes Meyer）", en="Hannes Meyer", sub="包豪斯第二任校长",
         desc="（1889—1954）瑞士建筑师，1927年被格罗皮乌斯聘为德绍包豪斯新建建筑学院领导者，1928年接任校长；与格罗皮乌斯同为左倾现代社会主义理念拥护者，更关注从社会和经济角度建造合理合用的房屋；带来科学、工程和社会学讲师，将家具工作室并入金属工作室重点研究廉价家具；迈耶时期最成功的商业运作是舍佩尔墙纸（第一年销售450万卷）；容许共产党员入校并与莫斯科保持紧密联系，1930年德绍市政委员会命其辞职，将一部分学生带去苏联——'包豪斯旅'参加斯大林第一个五年计划的建筑项目。",
         core=[("name_original", "Hannes Meyer"), ("dates", "1889—1954"), ("occupation", "包豪斯校长（1928—1930）"),
               ("contribution_scope", "社会学建筑方向；廉价家具课题；'包豪斯旅'赴苏")],
         tags=["包豪斯", "左翼政治", "社会住宅"],
         src=[("ch21-weimar.md", 229, 229), ("ch21-weimar.md", 271, 279)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "第二任校长（1928—1930）", "ch21-weimar.md"),
              ("polities/soviet-union.md", "overlaps_with", "1930年被迫辞职后率'包豪斯旅'赴苏参加第一个五年计划项目", "ch21-weimar.md")],
         su=["su-w-9"]),
    dict(t="person", slug="mies-van-der-rohe", title="米斯·凡·德·罗（Mies van der Rohe）", en="Mies van der Rohe", sub="包豪斯末任校长、建筑师",
         desc="（1886—1969）1930年取代迈耶出任包豪斯校长，将学校研究重心转向建筑，把家具、金属和壁画工作室整合为独立的室内设计学院（1932年起丽丽·莱许掌管）；1927年主持魏森霍夫国际建筑展；'全然没有隐藏他对于廉价木质家具的反感'（'他建造的是房屋而非锡罐'）；由斯坦的悬臂构想生产出镀铬钢管的MR10型悬臂椅；1929年为巴塞罗那国际博览会设计德国馆及配套椅子，后为布尔诺图根德哈特住宅设计布尔诺椅；1932年末纳粹占多数的德绍议会关闭包豪斯后迁校柏林电话工厂，1933年8月被迫关闭。",
         core=[("name_original", "Mies van der Rohe"), ("dates", "1886—1969"), ("occupation", "包豪斯校长（1930—1933）、建筑师"),
               ("works", "魏森霍夫展（主持）、巴塞罗那德国馆、MR10悬臂椅、布尔诺椅")],
         tags=["包豪斯", "现代建筑", "钢管家具"],
         src=[("ch21-weimar.md", 281, 285), ("ch21-weimar.md", 331, 356)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/bauhaus.md", "associated_institution", "末任校长（1930—1933）", "ch21-weimar.md")],
         su=["su-w-10", "su-w-12"]),
    dict(t="person", slug="john-heartfield", title="约翰·哈特菲尔德（John Heartfield）", en="John Heartfield", sub="平面设计师、政治蒙太奇艺术家",
         desc="（1891—1968）原名赫尔穆特·赫兹菲尔德，为表达对德意志民族主义的反抗改具英国特色的姓名；年轻时仰慕霍尔韦恩海报艺术，在慕尼黑工艺美术学院学商业艺术，到柏林后采用理性构图、以罗马字体代替传统德国哥特体；为马利克出版社首份政治报纸《新青年》做设计；柏林达达核心成员（首批加入德国共产党）；将蒙太奇发展为具有政治鼓动性的手段，'更乐意称呼自己为技术员或机械师，而非艺术家'；1919年在《人人足球》封面运用全新图像排版技术；1923年起任KPD杂志《棍棒》与党报《红旗》编辑设计师；1927年为马利克红色系列的辛克莱《油》设计蒙太奇封面；1930年起为发行量45万册的《工人画报》工作，1932年发表《超人阿道夫，吞下金子并喷出锡》等反纳粹蒙太奇；AIZ迁布拉格后继续经走私渠道传播，1939年停刊。",
         core=[("name_original", "John Heartfield（原名 Helmut Herzfelde）"), ("dates", "1891—1968"),
               ("occupation", "平面设计师、马利克出版社艺术总监"),
               ("contribution_scope", "政治蒙太奇；左翼出版物的视觉战略")],
         tags=["柏林达达", "蒙太奇", "左翼设计", "反纳粹"],
         src=[("ch21-weimar.md", 35, 37), ("ch21-weimar.md", 45, 70), ("ch21-weimar.md", 454, 488)],
         dim="D", theme="D.1", role="key_person", topics=[("print-and-exhibition-culture", "key_person")],
         rel=[("institutions/malik-verlag.md", "associated_institution", "艺术总监，设计其全部书籍封面", "ch21-weimar.md")],
         su=["su-w-3", "su-w-17"]),
    dict(t="person", slug="hannah-hoch", title="汉娜·霍克（Hannah Höch）", en="Hannah Höch", sub="柏林达达艺术家",
         desc="（1889—1978）柏林达达核心成员，字体与书籍装帧设计师；其恢宏蒙太奇《用达达牌厨刀割掉德国最后的魏玛冗余文化时代》包含威廉二世政权、军队统领、新魏玛共产主义者、舞蹈家、运动员及达达追随者的政治图像；滚珠轴承与齿轮象征城市生活，交杂的男女人体影像展现她对性别身份的兴趣与初期探索，并在此后数年创作中延续；'不断发问于文化道德'，区别于聚焦党派政治的哈特菲尔德与格罗兹。",
         core=[("name_original", "Hannah Höch"), ("dates", "1889—1978"), ("occupation", "柏林达达艺术家、书籍装帧设计师"),
               ("contribution_scope", "政治蒙太奇与性别身份探索")],
         tags=["柏林达达", "蒙太奇", "女性艺术家", "性别"],
         src=[("ch21-weimar.md", 37, 37), ("ch21-weimar.md", 47, 70)],
         dim="D", theme="D.1", role="key_person", topics=[("print-and-exhibition-culture", "key_person")],
         rel=[("persons/john-heartfield.md", "associated_person", "柏林达达同期成员，同以蒙太奇为表达武器", "ch21-weimar.md")],
         su=["su-w-3"]),
    dict(t="person", slug="kurt-schwitters", title="库尔特·施维特斯（Kurt Schwitters）", en="Kurt Schwitters", sub="艺术家、'墨茨'创立者",
         desc="（1887—1949）汉诺威艺术家，以废纸、包裹标签、街头汽车票等制成结构细密的拼贴画著称；开展名为'墨茨'（Merz，德语'商业'Kommerz最后四个字母）的单人运动，有时具达达主义者身份；1923年起不定期出版小范围流传的同名杂志，第四期刊出李西茨基《版式形貌》宣言；在自己经营的墨茨广告中心任图形设计师（客户含百利金/古勒万纳家族、汉诺威市与卡尔斯鲁厄丹默斯托克住宅展览会），'墨茨的目标就是在广告设计界引入全新的思想'；1928年创立'新广告设计师环'，成员组织出版的《注视》成为魏玛时代最重要的新广告设计研究平台；尝试寻找构成主义与达达主义的融合点。",
         core=[("name_original", "Kurt Schwitters"), ("dates", "1887—1949"), ("occupation", "艺术家、广告设计师"),
               ("contribution_scope", "墨茨运动与杂志；新广告设计师环；《注视》")],
         tags=["墨茨", "拼贴", "广告设计"],
         src=[("ch21-weimar.md", 86, 101), ("ch21-weimar.md", 429, 436)],
         dim="D", theme="D.1", role="key_person", topics=[("print-and-exhibition-culture", "key_person")],
         rel=[("persons/el-lissitzky.md", "associated_person", "邀请李西茨基为其演出设计海报，《版式形貌》宣言刊于墨茨第四期", "ch21-weimar.md")],
         su=["su-w-4", "su-w-15"]),
    dict(t="person", slug="el-lissitzky", title="埃尔·李西茨基（El Lissitzky）", en="El Lissitzky", sub="构成主义艺术家、版式革新者",
         desc="俄罗斯艺术家（接受过完备训练的建筑师），德国构成派核心；与爱伦堡合作编辑两期文化杂志《物象》（Veshch），'期成为欧洲和苏俄艺术家交流的桥梁'（'我们并非生活的修饰者，而是其组织者'）；封面以醒目黑色斜线搭配水平标题建构动感画面；1922年为柏林范迪门画廊'第一届俄罗斯博览会'设计封面，将字母视作构成元素、在单词内使用不同比例字母，'从商业美术中剥离出了一种新颖的版式结构'；在柏林出版革新性专著《关于两个正方形》与《为了声音》，均对奇肖尔德产生重大影响；其版式革新与'普朗恩'（Proun）多元素绘画相关。",
         core=[("name_original", "El Lissitzky"), ("occupation", "构成主义艺术家、建筑师、版式设计师"),
               ("contribution_scope", "《物象》编辑与封面；《关于两个正方形》《为了声音》；柏林博览会封面")],
         tags=["构成主义", "版式设计", "苏俄"],
         src=[("ch21-weimar.md", 72, 82), ("ch21-weimar.md", 88, 88), ("ch21-weimar.md", 419, 419)],
         dim="D", theme="D.1", role="key_person", topics=[("print-and-exhibition-culture", "key_person")],
         rel=[],
         su=["su-w-4", "su-w-15"]),
    dict(t="person", slug="paul-renner", title="保罗·伦纳（Paul Renner）", en="Paul Renner", sub="字体设计师",
         desc="（1878—1956）德意志制造联盟早期支持者、工艺美术运动倾慕者；在法兰克福工艺美术学校一年教学中首次接触功能主义设计并结识克莱默；1926年赴慕尼黑任图形艺术职业学校校长，1927年成为'德国图书印刷大师学校'领头人并聘奇肖尔德前来任教；其无衬线'未来体'（Futura）1927年被鲍尔铸字厂使用，'很快就成为广告设计和现代文学作品中最为常用的字体'；与拜耳'普遍'字体有一定联系，但作为老练的字体设计师既确定了广告实用的大号字形、也设计了小号文本字样。",
         core=[("name_original", "Paul Renner"), ("dates", "1878—1956"), ("occupation", "字体设计师、印刷学校校长"),
               ("contribution_scope", "未来体（Futura，1927鲍尔铸字厂）")],
         tags=["字体设计", "未来体"],
         src=[("ch21-weimar.md", 403, 407)],
         dim="D", theme="D.1", role="key_person", topics=[("print-and-exhibition-culture", "key_person")],
         rel=[("persons/jan-tschichold.md", "associated_person", "1927年聘其任教德国图书印刷大师学校", "ch21-weimar.md")],
         su=["su-w-14"]),
    dict(t="person", slug="grete-schutte-lihotzky", title="玛格丽特·许特·利霍茨基（Grete Schütte-Lihotzky）", en="Grete Schütte-Lihotzky", sub="建筑师、法兰克福厨房设计者",
         desc="（1897—2000）正文称'来自波兰'（通行文献多记其生于维也纳，待核）；受梅的社会愿景启发到法兰克福与之共事；其法兰克福厨房设计'以为住户提供有效率的生活方式为基础'，受美国比彻与弗雷德里克《新家政》（1922年德译）合理化家居观念激发，采用船上厨房形式：自带垃圾桶的砧板组成连续橱柜空间、旁设存放常用食物的金属抽屉；'减少了不必要的元素并推动了功能之间的过渡'，在工厂完成的独立组件可在已有建筑中轻易组装。",
         core=[("name_original", "Margarete Schütte-Lihotzky"), ("dates", "1897—2000"), ("occupation", "建筑师"),
               ("contribution_scope", "法兰克福厨房（1926）"),
               ("uncertainty", "正文称其'来自波兰'，通行记载生于维也纳，待核")],
         tags=["厨房设计", "合理化家居", "女性设计师"],
         src=[("ch21-weimar.md", 319, 321)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[],
         su=["su-w-12"], uncertainty="正文称'来自波兰'，通行文献多记其生于维也纳；且译注指出大部分文献记其名为Margarete而非正文首句的'玛格丽特'拼写差异，均待核。"),
    dict(t="person", slug="ernst-may", title="恩斯特·梅（Ernst May）", en="Ernst May", sub="建筑师、城市规划师",
         desc="法兰克福市政'新法兰克福'多学科设计团队（建筑师、规划师、家具设计师、图形设计师）的组建者；采用模块化门窗与建筑组件、可拼搭地板预制件、特定位置混凝土预制墙板削减技术成本，平顶为最具代表性的设计特征（后被纳粹视作具有种族歧视意味的类似地中海风格）；关注标准化廉价家具（引入克莱默、舒斯特）；1925—1930年间率设计队伍前往苏联，在乌拉尔山脉马格尼托格尔斯克参加新工业城市建筑项目（正文时间表述与通行史实1930年起的'法兰克福建筑队'不符，待核）。",
         core=[("name_original", "Ernst May"), ("occupation", "法兰克福总规划师"),
               ("contribution_scope", "新法兰克福计划；马格尼托格尔斯克规划"),
               ("uncertainty", "赴苏时间正文作'1925年到1930年间'，通行史实为1930年起，待核")],
         tags=["新法兰克福", "社会住宅", "苏联规划"],
         src=[("ch21-weimar.md", 309, 329)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[("institutions/new-frankfurt-program.md", "associated_institution", "新法兰克福总规划师与团队组建者", "ch21-weimar.md"),
              ("polities/soviet-union.md", "overlaps_with", "率设计队赴苏联参与马格尼托格尔斯克新工业城市项目", "ch21-weimar.md")],
         su=["su-w-12"], uncertainty="正文'在1925年到1930年间，恩斯特·梅带领了一个设计队伍前往苏联'与通行史实（1930年起'法兰克福建筑队'赴苏）不符，疑为译文压缩致误，待核。"),
    dict(t="person", slug="edmund-rumpler", title="爱德蒙·仑普勒（Edmund Rumpler）", en="Edmund Rumpler", sub="航空工程师",
         desc="（1872—1940）维也纳航空工程师，'流线型的设计概念是由维也纳航空工程师爱德蒙·仑普勒提出的'；1921年柏林汽车展上展出的'泪滴车'（Tropfen Auto）为其研究成果，结合飞机设计惯例、试图在常规曲线箱舱中融合子弹的空气动力学造型；奔驰公司未能将其轿车推广到消费市场，但1923年在赛车领域的合作中取得了成功。该纪年早于美国大萧条后的流线型语言约十年。",
         core=[("name_original", "Edmund Rumpler"), ("dates", "1872—1940"), ("occupation", "航空工程师"),
               ("contribution_scope", "流线型概念的提出者；'泪滴车'（1921）")],
         tags=["流线型", "空气动力学", "汽车"],
         src=[("ch21-weimar.md", 197, 203)],
         dim="E", theme="E.1", role="key_person", topics=[("design-under-political-economy", "key_person")],
         rel=[],
         su=["su-w-7"]),
    # ---- institutions ----
    dict(t="institution", slug="bauhaus", title="包豪斯（Bauhaus）", en="Bauhaus", sub="设计学校",
         desc="1919年4月成立于魏玛（沿用凡·德·维尔德校舍与部分教员），格罗皮乌斯任校长；早期以'大教堂'构建范本组织工作室（形式导师+工作室导师双轨，重视手工艺）；1923年展览后转向艺术与技术结合；1924年图林根议会（右翼）缩减经费关闭学校，1925年在德绍复校（赫西市长支持），德绍时期为现代产品风格诞生的温床，工作室成为'为批量生产新范本不断尝试的实验室'；1926年完成玻璃幕墙校舍；1928年格罗皮乌斯辞职后迈耶任校长（社会学方向、政治化），1930年去职后米斯接任（建筑方向）；1932年末纳粹占多数的德绍议会关闭学校，迁柏林电话工厂，1933年8月被迫终校；'包豪斯中无论是社会主义、共产主义还是简单的现代主义价值观，都与纳粹政党的看法截然不同'；始终只在极有限范围内服务于欧洲工业生产（未覆盖汽车、飞机、收音机等类别）。校徽为施莱默1922年设计的人物侧面头像。",
         core=[("institution_type", "设计学校"), ("date_founded", "1919（魏玛）"), ("phases", "魏玛1919—1925；德绍1925—1932；柏林1932—1933.8"),
               ("closure", "1932年末德绍议会关闭；1933年8月柏林终校"),
               ("note", "'包豪斯旅'1930年随迈耶赴苏联参加第一个五年计划")],
         tags=["包豪斯", "现代设计教育", "魏玛德国"],
         src=[("ch21-weimar.md", 107, 168), ("ch21-weimar.md", 223, 285)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("places/weimar.md", "located_at", "1919—1925年校址", "ch21-weimar.md"),
              ("places/dessau.md", "located_at", "1925年复校至1932年校址", "ch21-weimar.md"),
              ("places/berlin.md", "located_at", "1932年迁柏林电话工厂，1933年8月关闭", "ch21-weimar.md"),
              ("events/bauhaus-1923-exhibition.md", "host_of", "1923年主办校展", "ch21-weimar.md"),
              ("institutions/deutscher-werkbund.md", "associated_institution", "格罗皮乌斯、陶特等核心成员均为联盟成员", "ch21-weimar.md")],
         su=["su-w-5", "su-w-8", "su-w-9", "su-w-10"]),
    dict(t="institution", slug="deutscher-werkbund", title="德意志制造联盟（Deutscher Werkbund）", en="Deutscher Werkbund", sub="设计改良组织",
         desc="德国工业设计改良组织：1914年科隆博览会上穆特休斯与凡·德·威尔德就标准化问题激烈争论（因战争中止）；战后重建中部分成员倾向手工生产（1919年主席波尔兹格演讲将工业视作无情逐利者、遭制造商博世反驳），1921年起重新关注德国工业产品质量；1924年主办'无装饰的形式'展，标志转向新写实主义理性审美；1926年将注意力从手工业和机器生产转向建筑，1926年集会决定次年在斯图加特举办住宅设计展（魏森霍夫）；本章为其魏玛时期活动记录。",
         core=[("institution_type", "设计改良组织"), ("phases", "战后手工理想回潮（1919—1921）→ 工业质量 → 建筑（1926起）"),
               ("key_events", "无装饰的形式展（1924）；魏森霍夫展（1927）")],
         tags=["制造联盟", "标准化", "德国"],
         src=[("ch21-weimar.md", 17, 27), ("ch21-weimar.md", 171, 176), ("ch21-weimar.md", 331, 331)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("events/form-ohne-ornament-exhibition-1924.md", "host_of", "1924年主办'无装饰的形式'展", "ch21-weimar.md"),
              ("events/weissenhof-exhibition-1927.md", "host_of", "1926年决定次年主办斯图加特住宅设计展", "ch21-weimar.md"),
              ("persons/walter-gropius.md", "associated_person", "核心成员，与陶特同为激进派", "ch21-weimar.md"),
              ("institutions/bauhaus.md", "associated_institution", "包豪斯核心成员多属联盟", "ch21-weimar.md")],
         su=["su-w-2", "su-w-6", "su-w-12"]),
    dict(t="institution", slug="aeg", title="德国通用电气公司（AEG）", en="AEG (Allgemeine Elektricitäts-Gesellschaft)", sub="电器制造商",
         desc="德国最大的电器产品生产商：战前由设计指导彼得·贝伦斯创造的产品成绩成为标杆；20年代生产大量吊灯、吹风机、真空吸尘器及收音机，'均未能达到战前同类产品的审美水准'——本章以此说明20年代德国大型公司对设计的关注度远不如战前。",
         core=[("institution_type", "电器制造商"), ("design_leadership", "战前：彼得·贝伦斯；20年代：缺位"),
               ("note", "西门子（Siemens & Halske）'普罗多斯'流水线产品同样简洁实用但不具备良好品质")],
         tags=["电器工业", "工业设计"],
         src=[("ch21-weimar.md", 23, 23), ("ch21-weimar.md", 174, 174)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("persons/peter-behrens.md", "associated_person", "战前设计指导", "ch21-weimar.md")],
         su=["su-w-7"]),
    dict(t="institution", slug="german-standards-committee", title="德国标准委员会（German Standards Committee / DIN）", en="German Standards Committee", sub="标准化机构",
         desc="合理化运动的倡导者，在全国范围内推行效率方案及标准化生产；1916年成立，起初为在军用设备生产中设定制作标准，此后标准逐步覆盖零部件生产及其他所有制造业；所出版的一系列工业标准被称为'德国工业标准'（DIN）；其在图形设计中最大的影响是引入了纸张的标准尺寸——以一个基本单位为母本，通过改变倍数获得不同尺寸的产品。",
         core=[("institution_type", "标准化机构"), ("date_founded", "1916"),
               ("contribution_scope", "DIN工业标准；纸张标准尺寸")],
         tags=["DIN", "标准化", "合理化"],
         src=[("ch21-weimar.md", 172, 176)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[],
         su=["su-w-6"]),
    dict(t="institution", slug="kpm", title="柏林皇家瓷厂（KPM）", en="Königliche Porzellan-Manufaktur Berlin", sub="陶瓷制造商",
         desc="柏林皇家瓷厂凭借包豪斯背景设计师的设计'成为现代陶瓷生产中的引领者'：弗里德兰德-维尔登海恩与佩特里还是包豪斯学生时即开始简约的陶瓷造型风格；旺·佩奇曼1929年起任设计指导（战前制造联盟领军人物、1924年著有介绍优质产品的专著）；弗里德兰德-维尔登海恩的哈雷系列茶具（金色弦纹由佩特里设计）；佩特里1930—1932年设计的乌尔比诺釉瓷餐具为其最具代表性的新式陶瓷产品。",
         core=[("institution_type", "陶瓷制造商"), ("design_leadership", "弗里德兰德-维尔登海恩、佩特里、旺·佩奇曼"),
               ("key_products", "哈雷茶具；乌尔比诺釉瓷餐具（1930—1932）")],
         tags=["陶瓷", "包豪斯毕业生"],
         src=[("ch21-weimar.md", 188, 193)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("institutions/bauhaus.md", "associated_institution", "陶器/金属工作室毕业生（弗里德兰德-维尔登海恩、佩特里）成为其设计主力", "ch21-weimar.md")],
         su=["su-w-7"]),
    dict(t="institution", slug="new-frankfurt-program", title="新法兰克福计划（The New Frankfurt）", en="The New Frankfurt", sub="市政设计计划",
         desc="恩斯特·梅在法兰克福组建的多学科设计团队（建筑师、规划师、家具设计师、图形设计师），为'为普罗大众设计廉价住宅'理想的代表项目：模块化门窗与建筑组件、可拼搭地板预制件、混凝土预制墙板、平顶（被纳粹作种族化解读）；非营利生产商豪斯特批量生产标准化廉价家具并以合理价格卖给新租户（另一功能是为失业木工提供工作）；《法兰克福记录者》定期目录推广市政现代家具；'由广告、图像和公共标示系统组合而成的城市整体环境设计项目'（德雷赛尔任设计顾问、罗尔的医疗识别系统、莱斯蒂科的图像监管）；1925—1930年梅率队赴苏联马格尼托格尔斯克。",
         core=[("institution_type", "市政设计计划/多学科团队"), ("leader", "恩斯特·梅"),
               ("components", "标准化住宅、豪斯特家具、法兰克福厨房、《法兰克福记录者》目录、城市视觉系统")],
         tags=["新法兰克福", "社会住宅", "城市设计"],
         src=[("ch21-weimar.md", 305, 329)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("places/frankfurt-am-main.md", "located_at", "法兰克福市政计划", "ch21-weimar.md"),
              ("persons/ernst-may.md", "associated_person", "总规划师与团队组建者", "ch21-weimar.md")],
         su=["su-w-12"]),
    dict(t="institution", slug="thonet", title="托尼特公司（Thonet）", en="Thonet", sub="家具制造商",
         desc="奥地利家具生产商，'第一家向大众市场介绍钢管家具的商家'：从布劳耶'标准家具'目录中买断其所有设计并最初向市场推出19件不同产品；自1932年起继续生产米斯的部分设计（含两件魏森霍夫椅），并采用勒·柯布西耶、吕尔萨及'很可能由托尼特虚拟出来的法国建筑师贝威（Béwé）'的设计；以标准化生产方式降低钢管椅市场售价（较廉价木质产品略贵）；20世纪30年代晚期委托并生产数百个设计、在新材料（弯木座椅）上突破，后停止钢管家具生产（产品被国内外众多公司模仿）。",
         core=[("institution_type", "家具制造商"), ("contribution_scope", "钢管家具大众市场化"),
               ("note", "贝威（Béwé）疑为托尼特虚拟人物，作者已存疑")],
         tags=["钢管家具", "量产"],
         src=[("ch21-weimar.md", 352, 356)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("persons/marcel-breuer.md", "associated_person", "买断其'标准家具'目录设计并率先量产其钢管椅", "ch21-weimar.md")],
         su=["su-w-12"]),
    dict(t="institution", slug="malik-verlag", title="马利克出版社（Malik-Verlag）", en="Malik-Verlag", sub="左翼出版社",
         desc="维兰特·赫兹菲尔德（1896—1988）在柏林开始的'商业冒险'——发行左翼出版物；公开出版的第一份政治报纸《新青年》（Neue Jugend，被审查停刊前共两期）由其兄赫尔穆特（后改名约翰·哈特菲尔德）设计；柏林达达年代还短暂出版《失败》《反对者》等文化政治期刊；1922—1933年间出版一系列虚构及非虚构书籍（含泛左翼观点与直接支持苏联政治主张者），哈特菲尔德任艺术总监并设计全部书籍封面，红色系列小说含辛克莱《油》（1927）等四部；'哈特菲尔德的蒙太奇封面是德国出版界中独一无二的设计'。",
         core=[("institution_type", "左翼出版社"), ("founder", "维兰特·赫兹菲尔德"),
               ("art_director", "约翰·哈特菲尔德"), ("active", "至1933")],
         tags=["左翼出版", "蒙太奇封面"],
         src=[("ch21-weimar.md", 35, 35), ("ch21-weimar.md", 454, 460)],
         dim="D", theme="D.1", role="key_institution", topics=[("print-and-exhibition-culture", "key_institution")],
         rel=[("persons/john-heartfield.md", "associated_person", "艺术总监，设计其全部书籍封面", "ch21-weimar.md")],
         su=["su-w-3", "su-w-17"]),
    dict(t="institution", slug="ullstein-verlag", title="乌尔斯坦因出版公司（Ullstein Verlag）", en="Ullstein Verlag", sub="出版公司",
         desc="魏玛大众传媒巨头：《柏林画报》（1892年创立、第一本画报杂志、1928年销量160万册）隶属于该公司；还出版许多特殊画报期刊，如思想先进的文化杂志《友好》（Uhu）与女性时尚月刊《女士》（Die Dame）。",
         core=[("institution_type", "出版公司"), ("flagship", "《柏林画报》BIZ"),
               ("context", "20年代德国报纸杂志比世界上任何国家都多")],
         tags=["大众传媒", "画报"],
         src=[("ch21-weimar.md", 442, 444)],
         dim="D", theme="D.1", role="key_institution", topics=[("print-and-exhibition-culture", "key_institution")],
         rel=[("publications/berliner-illustrierte-zeitung.md", "publisher_of", "BIZ隶属乌尔斯坦因", "ch21-weimar.md")],
         su=["su-w-16"]),
    dict(t="institution", slug="burg-giebichenstein-halle", title="哈雷艺术和设计学院（Burg Giebichenstein, Halle）", en="Burg Giebichenstein", sub="艺术设计学校",
         desc="成立于1915年（创办者保罗·泰尔施，1879—1928），'试图通过大型的艺术项目和能够生产工业原型的工作室来实现制造联盟的理念'；与包豪斯关系最为紧密：魏玛包豪斯陶器工作室主管格哈德·马克斯1928年出任校长，贝妮塔·奥特（纺织）、埃里希·迪克曼（家具）、玛格丽特·弗里德兰德-维尔登海恩（陶瓷）、沃尔夫冈·廷佩尔（金属）等包豪斯学生加入其团队；马克斯在哈雷与华根菲尔德为耶拿玻璃公司设计辛特拉咖啡渗滤壶（1925—1930）。",
         core=[("institution_type", "艺术设计学校"), ("date_founded", "1915"), ("principal_1928", "格哈德·马克斯"),
               ("link", "多位包豪斯师生随马克斯转入")],
         tags=["设计教育", "哈雷"],
         src=[("ch21-weimar.md", 289, 295)],
         dim="E", theme="E.1", role="key_institution", topics=[("design-under-political-economy", "key_institution")],
         rel=[("institutions/bauhaus.md", "associated_institution", "魏玛包豪斯陶器工作室主管马克斯1928年出任校长，多位学生随往", "ch21-weimar.md")],
         su=["su-w-11"]),
    # ---- works ----
    dict(t="work", slug="fagus-factory", title="法格斯鞋楦厂（Fagus Factory）", en="Fagus Factory", sub="工业建筑",
         desc="格罗皮乌斯与阿道夫·迈耶在战前（其任职贝伦斯工作室前后）设计的德国最早的玻璃幕墙建筑；本章作为格罗皮乌斯'深谙工业设计规律'阶段的证据引用。",
         core=[("creator", "沃尔特·格罗皮乌斯、阿道夫·迈耶"), ("date", "战前（正文未给年份，待核）"),
               ("significance", "德国最早的玻璃幕墙建筑")],
         tags=["现代建筑", "玻璃幕墙"],
         src=[("ch21-weimar.md", 23, 23)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/walter-gropius.md", "created_by", "格罗皮乌斯与迈耶合作设计", "ch21-weimar.md")],
         su=["su-w-2"]),
    dict(t="work", slug="bauhaus-manifest-1919", title="包豪斯宣言（Bauhaus Manifesto 1919）", en="Bauhaus Manifesto", sub="宣言文献",
         desc="格罗皮乌斯将艺术工作者协会的重要理念融合而成的建校宣言，'要求所有的手工业都应当被置于大建筑的体系下'；封面为教员里奥奈尔·法宁格（1871—1956）创作的木刻版画——绘有'社会主义大教堂'；宣言中的乌托邦理想：'这座遵循着共同目的而建的大教堂，是由不同的手工业门类汇聚到一起后所呈现出来的伟大建筑奇迹'；表现主义风格宣言使用的手写字母有着不协调的比例关系。",
         core=[("creator", "沃尔特·格罗皮乌斯（封面：里奥奈尔·法宁格）"), ("date", "1919"),
               ("significance", "包豪斯手工业乌托邦的奠基文献")],
         tags=["包豪斯", "宣言"],
         src=[("ch21-weimar.md", 111, 113), ("ch21-weimar.md", 164, 164)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/walter-gropius.md", "created_by", "宣言作者", "ch21-weimar.md"),
              ("institutions/bauhaus.md", "associated_institution", "包豪斯建校宣言", "ch21-weimar.md")],
         su=["su-w-5"]),
    dict(t="work", slug="haus-am-horn", title="霍恩街住宅（Haus am Horn）", en="Haus am Horn", sub="示范住宅",
         desc="为1923年包豪斯展会设计建造的示范住宅（乔格·穆赫设计，格罗皮乌斯建筑设计搭档阿道夫·迈耶协助）；运用德国当时最新的材料和厨房设备；'廉价型大批量产品设计范本'；布劳耶与迪克曼设计现代风格家具，莫霍利·纳吉运用荧光灯管设计灯光效果；阿尔玛·布赫的儿童房设计使用模块化设计系统'充分释放儿童自由玩耍和想象的天性'（并非将成人家具缩小），该系统后被包豪斯投放市场。",
         core=[("creator", "乔格·穆赫（迈耶协助；家具：布劳耶、迪克曼；灯光：莫霍利·纳吉）"), ("date", "1923"),
               ("significance", "艺术与技术结合理念的住宅范本")],
         tags=["包豪斯", "示范住宅", "1923展览"],
         src=[("ch21-weimar.md", 156, 162)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("events/bauhaus-1923-exhibition.md", "member_of", "为1923年校展设计的示范住宅", "ch21-weimar.md"),
              ("institutions/bauhaus.md", "associated_institution", "包豪斯各工作室协作产物", "ch21-weimar.md")],
         su=["su-w-5"]),
    dict(t="work", slug="bauhaus-dessau-building", title="德绍包豪斯校舍（Bauhaus Dessau Building）", en="Bauhaus Dessau Building", sub="教育建筑",
         desc="由德绍市政府出资、格罗皮乌斯设计、完工于1926年的校舍，'充分地展示了新生的现代主义运动所倡导的理性主义概念'；各功能区域被走廊和通道划分为独立空间，学生宿舍、食堂、礼堂、体育馆及翼面覆盖玻璃幕墙的工作室包含于一座独立建筑物中；室内由家具工作室完成（布劳耶钢管桌椅、莫霍利管状荧光灯、舍佩尔墙面色彩体系），外墙上装饰着拜耳设计的巨型校名'包豪斯'。",
         core=[("creator", "沃尔特·格罗皮乌斯"), ("date", "1926"), ("location", "德绍"),
               ("significance", "现代主义理性概念的标志建筑")],
         tags=["包豪斯", "现代建筑", "玻璃幕墙"],
         src=[("ch21-weimar.md", 235, 237)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/walter-gropius.md", "created_by", "校舍设计者", "ch21-weimar.md"),
              ("places/dessau.md", "located_at", "位于德绍", "ch21-weimar.md"),
              ("institutions/bauhaus.md", "associated_institution", "德绍时期校舍", "ch21-weimar.md")],
         su=["su-w-8"]),
    dict(t="work", slug="wassily-chair", title="瓦西里椅（Wassily Chair）", en="Wassily Chair", sub="钢管家具",
         desc="马塞尔·布劳耶1925年设计的早期德绍时代'影响最为深远的一件作品'：最初为镀镍钢管框架加织物椅面靠背（后织物更换为皮革），设计灵感可能来源于自行车的钢管车把；因是为同事画家康定斯基设计而得名'瓦西里'（Wassily）；并非在包豪斯家具工作室中创作，而是经布劳耶与合伙人在柏林开设的'标准家具'公司入市（未获成功），后由托尼特公司买断目录并率先量产。",
         core=[("creator", "马塞尔·布劳耶"), ("date", "1925"),
               ("significance", "钢管家具的先锋设计；布劳耶'无风格'现代居室理念的代表")],
         tags=["钢管家具", "包豪斯"],
         src=[("ch21-weimar.md", 239, 241), ("ch21-weimar.md", 348, 352)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/marcel-breuer.md", "created_by", "1925年设计", "ch21-weimar.md"),
              ("persons/wassily-kandinsky.md", "associated_person", "为康定斯基设计并以其命名", "ch21-weimar.md"),
              ("institutions/thonet.md", "associated_institution", "后由托尼特买断目录量产", "ch21-weimar.md")],
         su=["su-w-8", "su-w-12"]),
    dict(t="work", slug="cesca-chair", title="西斯卡椅（Cesca Chair）", en="Cesca Chair", sub="悬臂钢管家具",
         desc="马塞尔·布劳耶1928年设计的具有个人视觉风格的悬臂结构椅子：'与斯坦或米斯的设计都不相同，仅在结构部分使用钢管制成，同时以黑色木材制成靠背及椅面，藤条则紧绷于框架上'；悬臂概念的初始设计者为荷兰建筑师马特·斯坦（煤气管整体框架），米斯在魏森霍夫规划会议上由斯坦处得到灵感并生产出镀铬钢管的MR10型悬臂椅（1927）。",
         core=[("creator", "马塞尔·布劳耶"), ("date", "1928"),
               ("lineage", "斯坦（第一把悬臂椅）→米斯MR10（1927）→布劳耶西斯卡（1928）")],
         tags=["悬臂椅", "钢管家具"],
         src=[("ch21-weimar.md", 346, 348)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/marcel-breuer.md", "created_by", "1928年设计", "ch21-weimar.md"),
              ("works/wassily-chair.md", "overlaps_with", "同为布劳耶钢管家具实验（悬臂原型来自马特·斯坦）", "ch21-weimar.md")],
         su=["su-w-12"]),
    dict(t="work", slug="barcelona-pavilion", title="巴塞罗那德国馆（Barcelona Pavilion）", en="Barcelona Pavilion", sub="博览会展馆",
         desc="米斯·凡·德·罗1929年为巴塞罗那国际博览会设计的德国馆，同时设计了以镀铬金属条为框架、皮革包覆坐垫及靠背的两张椅子（配脚凳和十字金属支架的玻璃咖啡桌）；此后为捷克斯洛伐克布尔诺图根德哈特住宅设计布尔诺椅——'巧妙地悬浮在半空中，仅以一根镀铬金属扁条制成的框架为支撑'。",
         core=[("creator", "米斯·凡·德·罗"), ("date", "1929"), ("location", "巴塞罗那"),
               ("significance", "'正式的优雅'取向的现代建筑与家具代表")],
         tags=["现代建筑", "博览会展馆"],
         src=[("ch21-weimar.md", 350, 350)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/mies-van-der-rohe.md", "created_by", "1929年设计", "ch21-weimar.md"),
              ("places/barcelona.md", "located_at", "1929年巴塞罗那国际博览会德国馆", "ch21-weimar.md")],
         su=["su-w-12"]),
    dict(t="work", slug="frankfurt-kitchen", title="法兰克福厨房（Frankfurt Kitchen）", en="Frankfurt Kitchen", sub="标准化厨房",
         desc="玛格丽特·许特·利霍茨基1926年为新法兰克福公寓设计，'要创造的是一个舒适健康且能被定义为生产工作的空间'；以为住户提供有效率的生活方式为基础，受美国比彻与弗雷德里克《新家政》（1922年德译）合理化家政观念激发；采用船上厨房形式：自带垃圾桶的砧板组成连续橱柜空间，旁设存放常用食物的金属抽屉；在生产方式上最显著的特征是'这些在工厂完成的独立组件能够在已有的建筑中被轻易地组装起来'；'对传统厨房理念发起了挑战'。",
         core=[("creator", "玛格丽特·许特·利霍茨基"), ("date", "1926"),
               ("significance", "合理化家务与预制装配的标志性设计")],
         tags=["厨房", "合理化", "预制装配"],
         src=[("ch21-weimar.md", 319, 321)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/grete-schutte-lihotzky.md", "created_by", "1926年设计", "ch21-weimar.md"),
              ("institutions/new-frankfurt-program.md", "member_of", "新法兰克福公寓的组成部分", "ch21-weimar.md")],
         su=["su-w-12"]),
    dict(t="work", slug="kandem-lamp", title="康登床头灯（Kandem Lamp）", en="Kandem Bedside Lamp", sub="灯具",
         desc="玛瑞安·布兰德在包豪斯金属工作室设计的知名床头灯（Kandem）：高度与其他同类产品相似，灯罩与底座间的可旋转支架令使用者能够自由变换灯光照射角度；由莱比锡的康汀·马修（Körting & Matthiesen）公司生产——格罗皮乌斯任校长时期'包豪斯最为成功的产品'即金属工作室的灯具设计，'所有这些设计都被德国的各大厂商收购并投放市场'（含金属灯罩吊灯、磨砂玻璃球形吸顶灯、可调节臂杆壁灯、玻璃浅盘贴近天花板的吊灯）。",
         core=[("creator", "玛瑞安·布兰德"), ("manufacturer", "康汀·马修（Körting & Matthiesen，莱比锡）"),
               ("significance", "包豪斯工业化的市场成功案例")],
         tags=["包豪斯", "灯具", "工业化生产"],
         src=[("ch21-weimar.md", 243, 255)],
         dim="E", theme="E.1", role="key_work", topics=[("design-under-political-economy", "key_work")],
         rel=[("persons/marianne-brandt.md", "created_by", "布兰德设计", "ch21-weimar.md"),
              ("institutions/bauhaus.md", "associated_institution", "金属工作室产出并由厂商投产", "ch21-weimar.md")],
         su=["su-w-8"]),
    dict(t="work", slug="futura-typeface", title="未来体（Futura）", en="Futura", sub="无衬线字体",
         desc="保罗·伦纳设计的强烈几何形式无衬线字体，1927年被鲍尔铸字厂使用，'很快就成为广告设计和现代文学作品中最为常用的字体'；与拜耳的'普遍'字体有一定联系，但伦纳作为老练的字体设计师既确定了广告设计中实用的大号字形、也设计了小号的文本字样；是新版式无衬线主张的字体实现（同期还有艾尔巴尔1926年'几何体'——德国最早的现代几何无衬线字体）。",
         core=[("creator", "保罗·伦纳"), ("date", "1927（鲍尔铸字厂使用）"),
               ("significance", "德国现代几何无衬线的代表性商业字体")],
         tags=["字体设计", "无衬线", "几何形式"],
         src=[("ch21-weimar.md", 401, 407)],
         dim="D", theme="D.1", role="key_work", topics=[("print-and-exhibition-culture", "key_work")],
         rel=[("persons/paul-renner.md", "created_by", "伦纳设计", "ch21-weimar.md"),
              ("terms/new-typography.md", "derived_from", "新版式无衬线主张的字体实现", "ch21-weimar.md")],
         su=["su-w-14"]),
    # ---- terms ----
    dict(t="term", slug="new-typography", title="新版式（Die Neue Typographie）", en="New Typography", sub="现代图形设计准则",
         desc="现代图像设计的准则：莫霍利·纳吉1923年在包豪斯展览图册发表《新版式》随笔（'一切版式都应无碍于交流'、'摄影是新海报艺术的核心'）为其首倡；扬·奇肖尔德1925年10月在德国印刷期刊特刊发表基本排版法则（十项准则，对莫霍利'新版式当有目的'之说的回声，另加：禁止使用装饰、所有字体都应无衬线、按非对称方式排列），1928年出版《新版式》专著将其应用于所有图形设计门类；新版式对德国商业艺术家青睐的手绘图形发起严峻挑战；纳粹上台后将其视为左翼国际主义，奇肖尔德被打上'文化布尔什维克'烙印移居瑞士；新版式此后在荷兰、瑞士和捷克斯洛伐克持续发展至30年代。",
         core=[("term_original", "Die Neue Typographie"), ("name_zh", "新版式"),
               ("definition", "以无衬线、非对称、摄影与功能主义为特征的现代版式准则"),
               ("advocates", "莫霍利·纳吉（首倡）、扬·奇肖尔德（系统化）")],
         tags=["版式设计", "先锋派", "无衬线"],
         src=[("ch21-weimar.md", 166, 166), ("ch21-weimar.md", 417, 438)],
         dim="D", theme="D.1", role="term_anchor", topics=[("print-and-exhibition-culture", "term_anchor")],
         rel=[("persons/laszlo-moholy-nagy.md", "introduced_by", "1923年包豪斯目录《新版式》随笔首倡", "ch21-weimar.md"),
              ("persons/jan-tschichold.md", "popularized_by", "1925十项准则与1928年同名专著使其系统化并推广", "ch21-weimar.md"),
              ("persons/el-lissitzky.md", "influenced_by", "李西茨基柏林出版的革新专著为其思想来源之一", "ch21-weimar.md")],
         su=["su-w-15"]),
    dict(t="term", slug="photomontage", title="蒙太奇（photomontage）", en="Photomontage", sub="视觉技术",
         desc="柏林达达发展出的'具有反抗精神的技术'：通过收集并重新排列图像碎片展现全新内涵，既可一次性创作、也可通过反转成为海报、杂志封面或插图；原始图像通常来自资产阶级主流媒体（《日报》及《柏林画报》等周刊），创作重点是对原始图像重新排版以赋予截然相反的含义；哈特菲尔德、豪斯曼与霍克为柏林达达派内善用蒙太奇的中坚；哈特菲尔德将蒙太奇发展为政治鼓动性手段，视其更应划归大众传播媒体而非艺术范畴（自称'技术员'或'机械师'）；哈特菲尔德、豪斯曼和霍克是柏林达达派内善于使用蒙太奇技术的中坚力量。",
         core=[("term_original", "photomontage / Montage"), ("name_zh", "蒙太奇（照片蒙太奇）"),
               ("definition", "以重新排列既有图像碎片创造相反含义的反抗性视觉技术")],
         tags=["达达", "视觉技术", "政治宣传"],
         src=[("ch21-weimar.md", 47, 47), ("ch21-weimar.md", 58, 62), ("ch21-weimar.md", 474, 488)],
         dim="D", theme="D.1", role="term_anchor", topics=[("print-and-exhibition-culture", "term_anchor")],
         rel=[("terms/berlin-dada.md", "derived_from", "柏林达达发展出的技术", "ch21-weimar.md"),
              ("persons/john-heartfield.md", "associated_person", "将其发展为政治鼓动手段", "ch21-weimar.md"),
              ("persons/hannah-hoch.md", "associated_person", "以蒙太奇探索性别身份与文化道德", "ch21-weimar.md")],
         su=["su-w-3", "su-w-17"]),
    dict(t="term", slug="berlin-dada", title="柏林达达（Berlin Dada）", en="Berlin Dada", sub="先锋艺术运动",
         desc="1917—1920年间活跃的柏林先锋运动：胡尔森贝克从苏黎世带回'达达'之名；苏黎世达达在伏尔泰酒馆组织分裂抗议活动，柏林达达起初以艺术抗诉统治者将德国推入一战，战后从政治角度攻击魏玛共和国政权；核心成员含哈特菲尔德、赫兹菲尔德兄弟、豪斯曼、霍克、巴德、荣格与格罗兹（'达达俱乐部'）；风格不统一但共享'达达'之名且关注范围各异——哈特菲尔德与格罗兹聚焦党派政治（首批加入德国共产党）、霍克发问文化道德、豪斯曼主攻艺术的大众风格；1920年第一国际达达展为顶点；此后格罗兹继续绘画创作、哈特菲尔德转向共产主义出版物投稿。",
         core=[("term_original", "Berlin Dada"), ("name_zh", "柏林达达"),
               ("definition", "以蒙太奇与表演攻击魏玛政治文化的先锋运动"),
               ("span", "1917—1920（顶点为1920年第一国际达达展）")],
         tags=["达达", "魏玛批评"],
         src=[("ch21-weimar.md", 29, 70)],
         dim="D", theme="D.1", role="term_anchor", topics=[("print-and-exhibition-culture", "term_anchor")],
         rel=[("events/first-international-dada-fair-1920.md", "overlaps_with", "1920年第一国际达达展为其顶点", "ch21-weimar.md"),
              ("persons/john-heartfield.md", "associated_person", "核心成员", "ch21-weimar.md")],
         su=["su-w-3"]),
    dict(t="term", slug="neue-sachlichkeit", title="新写实主义（Neue Sachlichkeit）", en="Neue Sachlichkeit", sub="理性审美观念",
         desc="被称作'新写实主义'的理性审美观念：从1924年道威斯计划实施到1929年美国股市崩盘的几年间，'这已成为进步艺术、设计与建筑的标志性理念'；1924年制造联盟'无装饰的形式'展为其转向的明确标志——展览显示联盟摆脱战后的即时表现主义理想。",
         core=[("term_original", "Neue Sachlichkeit"), ("name_zh", "新写实主义（新客观主义）"),
               ("definition", "战后表现主义理想之后进步艺术、设计与建筑的理性审美标志"),
               ("span", "1924—1929")],
         tags=["理性主义", "魏玛德国"],
         src=[("ch21-weimar.md", 171, 172)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[("events/form-ohne-ornament-exhibition-1924.md", "exemplified_by", "1924年'无装饰的形式'展为其宣言式展示", "ch21-weimar.md"),
              ("terms/machine-aesthetics.md", "overlaps_with", "与机器美学同属20年代理性审美阵营", "ch21-weimar.md")],
         su=["su-w-6"]),
    dict(t="term", slug="rationalization", title="合理化（Rationalization）", en="Rationalization", sub="生产组织概念",
         desc="20年代德国大公司的主导逻辑：'所谓合理化方案就意味着效率和标准，它贯穿了从生产体系到物资调运以及市场营销的全过程'；管理者们并非如制造联盟那样关注产品形式，而是更关注如何全方位提高组织和生产效率；弗雷德里克·温斯洛·泰勒的科学生产观为其理论支撑（无论艺术委员会空想者、早期包豪斯还是标准化生产支持者都试图从中寻找理论支撑）；由德国标准委员会在全国推行，产出DIN标准与纸张标准尺寸。",
         core=[("term_original", "Rationalization"), ("name_zh", "合理化"),
               ("definition", "贯穿生产体系、物资调运与市场营销的效率与标准方案"),
               ("context", "20世纪20年代德国工业文化")],
         tags=["泰勒制", "效率", "标准化"],
         src=[("ch21-weimar.md", 27, 27), ("ch21-weimar.md", 170, 176)],
         dim="E", theme="E.1", role="term_anchor", topics=[("design-under-political-economy", "term_anchor")],
         rel=[("institutions/german-standards-committee.md", "introduced_by", "委员会倡导并在全国推行", "ch21-weimar.md"),
              ("terms/mass-production.md", "overlaps_with", "与批量生产效率改进相伴的生产组织体系", "ch21-weimar.md")],
         su=["su-w-6"]),
    # ---- publications ----
    dict(t="publication", slug="die-neue-typographie", title="《新版式》（Die Neue Typographie 1928）", en="Die Neue Typographie", sub="设计理论专著",
         desc="扬·奇肖尔德1928年出版的'最为重要的著作'：解释其准则应如何应用于包括信笺抬头、海报、信封、支票、商务卡以及标志在内的所有图形设计门类的细节问题；'较之于其他商业艺术家，版式对于他有着更为重要的意义'，对德国商业艺术家们青睐的手绘图形发起严峻挑战；奇肖尔德将新版式视作图像设计的终极手段，其思想在主流印刷期刊和设计杂志中得以展现。",
         core=[("author", "扬·奇肖尔德"), ("date", "1928"), ("publisher", "正文未载（待核）"),
               ("significance", "新版式准则的系统阐述")],
         tags=["版式设计", "理论专著"],
         src=[("ch21-weimar.md", 425, 427)],
         dim="D", theme="D.1", role="key_publication", topics=[("print-and-exhibition-culture", "key_publication")],
         rel=[("persons/jan-tschichold.md", "text_authored_by", "奇肖尔德著", "ch21-weimar.md"),
              ("terms/new-typography.md", "has_subject", "系统阐述新版式准则", "ch21-weimar.md")],
         su=["su-w-15"]),
    dict(t="publication", slug="berliner-illustrierte-zeitung", title="《柏林画报》（Berliner Illustrirte Zeitung）", en="Berliner Illustrirte Zeitung", sub="画报周刊",
         desc="创立于1892年的第一本画报杂志（或称BIZ），'当时最为流行的出版物'，1928年销售160万册；隶属乌尔斯坦因出版公司；20年代由库尔特·科尔夫任编辑，较早感知图片报道潜力并培养主力摄影记者，'当读者只是在快速地浏览页面时，这些简洁明了的图片依然能够对他们产生影响'；达达蒙太奇的原始图像常取自以《柏林画报》为代表的周刊；图片报道盛世自1928年开始延续到1933年。",
         core=[("date_founded", "1892"), ("circulation", "1928年160万册"), ("publisher", "乌尔斯坦因出版公司"),
               ("note", "竞争对手为慕尼黑画报社（1923年成立）")],
         tags=["画报", "大众传媒", "新闻摄影"],
         src=[("ch21-weimar.md", 442, 450), ("ch21-weimar.md", 47, 47)],
         dim="D", theme="D.1", role="key_publication", topics=[("print-and-exhibition-culture", "key_publication")],
         rel=[("terms/photomontage.md", "has_subject", "柏林达达蒙太奇的原始图像通常取自《柏林画报》等主流周刊", "ch21-weimar.md")],
         su=["su-w-16"]),
    dict(t="publication", slug="arbeiter-illustrierte-zeitung", title="《工人画报》（Arbeiter Illustrierte Zeitung）", en="Arbeiter Illustrierte Zeitung", sub="左翼画报",
         desc="明岑贝格的宣传阵地之一：从1924年开始出版，'已拥有了广泛的工人读者群体'（前身《苏联画报》，复制了资产阶级画报周刊的格式但充满针砭资本主义社会的评论性文章）；明岑贝格为提供照片组织了工人阶级摄影师学习班；1930年哈特菲尔德加入（此时发行量已达45万册），其蒙太奇图配文用于封面与封底；1932年发表《超人阿道夫》等嘲讽希特勒与纳粹党的系列；希特勒掌权后AIZ转移至布拉格，杂志经走私渠道进入德国并被捐赠给抵抗希特勒的地下组织；1939年因纳粹入侵捷克斯洛伐克而停刊。",
         core=[("date_founded", "1924（前身《苏联画报》）"), ("circulation", "1930年45万册"),
               ("publisher", "新德国出版社（明岑贝格）"),
               ("end", "1933年迁布拉格；1939年停刊")],
         tags=["左翼画报", "工人读者", "反纳粹"],
         src=[("ch21-weimar.md", 474, 488)],
         dim="D", theme="D.1", role="key_publication", topics=[("print-and-exhibition-culture", "key_publication")],
         rel=[("persons/john-heartfield.md", "associated_person", "1930年起创作蒙太奇图配文", "ch21-weimar.md"),
              ("terms/photomontage.md", "has_subject", "蒙太奇为其核心视觉手段", "ch21-weimar.md"),
              ("publications/berliner-illustrierte-zeitung.md", "derived_from", "明岑贝格复制了资产阶级画报周刊（以《柏林画报》为代表）的格式，但充满批判性文章", "ch21-weimar.md")],
         su=["su-w-17"]),
    dict(t="publication", slug="gebrauchsgraphik", title="《国际广告艺术》（Gebrauchsgraphik）", en="Gebrauchsgraphik / International Advertising Art", sub="商业艺术杂志",
         desc="'国际广告艺术'（Gebrauchsgraphik）的名称比'广告艺术'（Reklamekunst）与'公共艺术'（Werbekunst）应用更广，因为其适用于更广阔的范围；它同时是一份重要商业艺术杂志的名称，刊登德国及其他国家设计团体的商业艺术活动新闻；编辑H.K.弗伦策尔是活跃的德国商业艺术家，邀请德国设计师为杂志设计个性化封面（曾力推霍尔韦恩以提升其声望）；弗伦策尔是美国广告设计的拥护者，1926年注意到'广告是美国人的文学作品'的理念。正文一处称其1926年出版、另一处称'自1924年出现'，参考文献记为1924—1938，创刊年待核。",
         core=[("date_founded", "正文两处不一致：1926 / 1924（参考文献作1924—1938），待核"),
               ("editor", "H.K.弗伦策尔"), ("note", "德国商业艺术获得国际身份的载体")],
         tags=["商业艺术", "杂志", "术语史"],
         src=[("ch21-weimar.md", 368, 391)],
         dim="D", theme="D.1", role="key_publication", topics=[("print-and-exhibition-culture", "key_publication")],
         rel=[("publications/berliner-illustrierte-zeitung.md", "overlaps_with", "同属魏玛图像杂志生态（商业艺术月刊与画报周刊）", "ch21-weimar.md")],
         su=["su-w-13"], uncertainty="正文中该杂志出版年份前后不一致（一处1926年出版、一处'自1924年出现'），与参考文献所记1924—1938亦不完全吻合，创刊年待核。"),
    dict(t="publication", slug="merz-magazine", title="《墨茨》杂志（Merz）", en="Merz", sub="先锋派杂志",
         desc="库尔特·施维特斯1923年开始不定期出版的同名杂志（'墨茨'Merz一词取自德语'商业'Kommerz的最后四个字母），在小范围内流传；与同时代其他小型杂志一样在排版及内容上极富新意，施维特斯将他和朋友们的先锋派诗作刊于其上；第四期刊出李西茨基《版式形貌》（Topography of Typography）短篇宣言——针对俄罗斯人所争论的印刷经济表达与版式-内容紧密联系两个问题；施维特斯在墨茨广告中心为百利金等客户做的系列设计'目标就是在广告设计界引入全新的思想'。",
         core=[("publisher", "库尔特·施维特斯"), ("date_founded", "1923"),
               ("significance", "构成主义与达达融合的先锋出版平台")],
         tags=["墨茨", "先锋派出版"],
         src=[("ch21-weimar.md", 86, 99)],
         dim="D", theme="D.1", role="key_publication", topics=[("print-and-exhibition-culture", "key_publication")],
         rel=[("persons/kurt-schwitters.md", "published_by", "1923年由施维特斯创办并任编辑", "ch21-weimar.md"),
              ("persons/el-lissitzky.md", "contributed_by", "第四期刊发其《版式形貌》宣言", "ch21-weimar.md")],
         su=["su-w-4"]),
    # ---- places ----
    dict(t="place", slug="weimar", title="魏玛（Weimar）", en="Weimar", sub="城市",
         desc="德国小城，'曾经生活着伟大的文学巨擘歌德和席勒'；出于安全考虑议会在魏玛召开并撰写新宪法（魏玛共和国因之得名）；1919—1925年为包豪斯校址（沿用凡·德·维尔德设计的魏玛工艺美术学校校舍）；1923年包豪斯校展在此举办；1924年右翼分子入选图林根议会后缩减经费关闭学校。",
         core=[("modern_name", "Weimar"), ("spatial_scope", "城市（图林根）"),
               ("events", "魏玛宪法制定；包豪斯建校与1923年校展")],
         tags=["地理上下文", "包豪斯"],
         src=[("ch21-weimar.md", 9, 11), ("ch21-weimar.md", 107, 168)],
         dim="E", theme="E.1", role="geographical_context", topics=[("design-under-political-economy", "geographical_context")],
         rel=[("polities/weimar-republic.md", "location_of", "1919年宪法制定地，共和国因之得名", "ch21-weimar.md")],
         su=["su-w-1", "su-w-5"]),
    dict(t="place", slug="dessau", title="德绍（Dessau）", en="Dessau", sub="城市",
         desc="包豪斯1925年复校所在地：市长弗里茨·赫西'清楚地意识到，包豪斯的出现能够为他实现创建现代化工业城市的梦想起到重要的辅助作用'；1926年格罗皮乌斯设计的玻璃幕墙校舍完工于此；1932年末已被纳粹党人占多数的德绍议会关闭了包豪斯。",
         core=[("modern_name", "Dessau"), ("spatial_scope", "城市"),
               ("events", "包豪斯德绍时期（1925—1932）")],
         tags=["地理上下文", "包豪斯"],
         src=[("ch21-weimar.md", 168, 168), ("ch21-weimar.md", 223, 235)],
         dim="E", theme="E.1", role="geographical_context", topics=[("design-under-political-economy", "geographical_context")],
         rel=[],
         su=["su-w-8"]),
    dict(t="place", slug="berlin", title="柏林（Berlin）", en="Berlin", sub="城市",
         desc="魏玛德国的设计与传媒之都：柏林达达的活动中心（达达俱乐部在画廊与剧场开展表演）；1922年范迪门画廊'第一届俄罗斯博览会'（李西茨基封面设计）；包豪斯1932年迁至柏林空置电话工厂，1933年8月关闭；20年代图像设计活动中心之一（与慕尼黑并立）。",
         core=[("modern_name", "Berlin"), ("spatial_scope", "城市"),
               ("events", "第一国际达达展（1920）；包豪斯末期（1932—1933）")],
         tags=["地理上下文", "达达", "包豪斯"],
         src=[("ch21-weimar.md", 33, 47), ("ch21-weimar.md", 285, 285), ("ch21-weimar.md", 370, 370)],
         dim="D", theme="D.1", role="geographical_context", topics=[("print-and-exhibition-culture", "geographical_context")],
         rel=[],
         su=["su-w-3", "su-w-10"]),
    dict(t="place", slug="frankfurt-am-main", title="法兰克福（Frankfurt am Main）", en="Frankfurt am Main", sub="城市",
         desc="魏玛理性建筑与设计的展示窗口之一（与柏林、斯图加特并立）：恩斯特·梅的'新法兰克福'市政设计计划所在地——大型住宅项目、法兰克福厨房、《法兰克福记录者》目录与城市视觉系统；克莱默、舒斯特、许特·利霍茨基、德雷赛尔、罗尔等在此工作；法兰克福工艺美术学校亦为设计教育重镇。",
         core=[("modern_name", "Frankfurt am Main"), ("spatial_scope", "城市"),
               ("events", "新法兰克福计划（1920年代中后期）")],
         tags=["地理上下文", "新法兰克福"],
         src=[("ch21-weimar.md", 305, 329)],
         dim="E", theme="E.1", role="geographical_context", topics=[("design-under-political-economy", "geographical_context")],
         rel=[],
         su=["su-w-12"]),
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
    "author_of": "作者", "authored_by": "作者为", "text_authored_by": "文字作者", "text_author_of": "文字作者为",
    "contributor_to": "贡献者", "contributed_by": "由…贡献", "associated_institution": "相关机构",
    "associated_person": "相关人物", "associated_work": "相关作品", "influenced_by": "受影响于", "influenced": "影响",
    "published_by": "出版方", "publisher_of": "出版", "introduced_by": "提出者", "introducer_of": "所提出",
    "popularized_by": "推广者", "popularizer_of": "所推广", "located_at": "位于", "location_of": "为…所在地",
    "occurred_at": "发生于", "scene_of": "为…发生地", "derived_from": "派生于", "source_of": "为…之源",
    "overlaps_with": "交叠于", "successor_of": "继起于", "predecessor_of": "先于", "instantiates": "体现",
    "exemplified_by": "例证", "has_subject": "论及", "subject_of": "被论及", "member_of": "成员",
    "created_by": "创作者", "creator_of": "所创作", "host_of": "主办", "hosted_by": "主办方",
    "part_of": "部分于", "contains": "包含", "replaces": "接替", "replaced_by": "被接替",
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


ALL_KUS = PILOT_KUS + WHD2_KUS + KUS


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
        if note is None:
            continue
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
    related = [(t, rt, n) for (t, rt, n, _) in ku.get("rel", []) if n is not None]
    if related:
        for (target, rtype, note) in related:
            title = next((k["title"] for k in ALL_KUS if f"{TYPE_DIR[k['t']]}/{k['slug']}.md" == target), target)
            lines.append(f"- [{title}](../{target})（{ROLE_ZH.get(rtype, rtype)}：{note}）")
    else:
        lines.append("- 本条目的关系经由其他知识元的反向关系建立（见 relation-index.yml）")
    lines += ["", "## 验证状态", "",
              "- evidence_status: source_backed",
              f"- last_verified: {TODAY}",
              "- no-data: 本条目仅基于单一来源（《世界设计史》第二卷第21章魏玛德国），未执行外部权威核验",
              "- limits: consensus 保持 tentative；机构沿革、人物生卒、作品纪年等待 verify 流程外部核验后晋升",
              "- 卷二出版铭未见于本摄入语料，引用信息待核", "",
              "## 参考文献", "",
              f"1. {CITATION}，第21章 魏玛德国。", ""]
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


# ---------------------------------------------------------------- cross-batch enrichment

ENRICHMENTS = {
    "terms/streamlined-design.md": {
        "src_span": (197, 203),
        "relations": [
            ("persons/edmund-rumpler.md", "derived_from",
             "流线型概念由维也纳航空工程师仑普勒提出，1921年柏林车展'泪滴车'为其成果——早于美国大萧条后的流线型语言约十年（见第二卷第21章）"),
        ],
    },
    "persons/jan-tschichold.md": {
        "src_span": (419, 427),
        "relations": [
            ("persons/laszlo-moholy-nagy.md", "influenced_by",
             "1923年参观魏玛包豪斯展，受莫霍利·纳吉新版式尝试的直接影响（见第二卷第21章）"),
            ("persons/el-lissitzky.md", "influenced_by",
             "李西茨基在柏林出版的《关于两个正方形》《为了声音》等革新专著影响其版式革新（见第二卷第21章）"),
            ("events/bauhaus-1923-exhibition.md", "influenced_by",
             "1923年参观包豪斯展后转向现代设计（见第二卷第21章）"),
        ],
    },
}


def enrich_existing_units() -> list[str]:
    enriched = []
    for rel_path, spec in ENRICHMENTS.items():
        path = BASE / "03-knowledge" / "units" / rel_path
        if not path.exists():
            raise SystemExit(f"enrichment target missing: {path}")
        text = path.read_text(encoding="utf-8")
        # file layout: "---\n<yaml>\n---\n<body>"
        if not text.startswith("---\n"):
            raise SystemExit(f"unexpected structure (no leading frontmatter): {path}")
        rest = text[4:]
        parts = rest.split("\n---\n", 1)
        if len(parts) != 2:
            raise SystemExit(f"unexpected structure: {path}")
        fm = yaml.safe_load(parts[0])
        body = parts[1]
        changed = False
        for (target, rtype, note) in spec["relations"]:
            if any(r.get("target") == target and r.get("relation_type") == rtype for r in fm.get("relations", [])):
                continue
            fm.setdefault("relations", []).append({
                "target": target,
                "relation_type": rtype,
                "note": note,
                "evidence": f"来源：第21章 魏玛德国（{DOC_ID}）",
            })
            changed = True
        if changed:
            l1, l2 = spec["src_span"]
            fm["sources"].append({
                "citation": f"{CITATION}，第21章 魏玛德国。",
                "location": f"第21章 魏玛德国（行 {l1}-{l2}）",
                "evidence_ref": {
                    "doc_id": DOC_ID,
                    "source_file": f"02-sources/{DOC_ID}/ch21-weimar.md",
                    "chapter_id": "ch21-weimar",
                    "chunk_id": None,
                },
            })
            fm["source_count"] = len(fm["sources"])
            fm["updated"] = TODAY
            fm["version"] = int(fm.get("version", 1)) + 1
            new_fm = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=False, width=240)
            # append relation bullets + reference to body
            for (target, rtype, note) in spec["relations"]:
                title = next((k["title"] for k in ALL_KUS if f"{TYPE_DIR[k['t']]}/{k['slug']}.md" == target), target)
                bullet = f"- [{title}](../{target})（{ROLE_ZH.get(rtype, rtype)}：{note}）"
                if bullet not in body:
                    body = body.replace("\n## 验证状态", f"{bullet}\n\n## 验证状态", 1)
            ref_line = f"{len(fm['sources'])}. {CITATION}，第21章 魏玛德国。"
            if "第21章 魏玛德国。" not in body:
                body = body.rstrip("\n") + "\n" + ref_line + "\n"
            path.write_text("---\n" + new_fm + "---\n" + body, encoding="utf-8")
            enriched.append(rel_path)
    return enriched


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


def build_package(units_written: list[str], enriched: list[str]) -> None:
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
            "loss_note": "压缩叙述保留事实与判断，未保留原文修辞与例举全量",
            "uncertainty": uncertainty or "无",
        })
        for b in valid:
            blocks[b]["semantic_unit_refs"].append(su_id)

    candidates = []
    for i, ku in enumerate(KUS, start=1):
        cid = f"cand-ku3-{i:03d}"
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
                "relations_count": len([r for r in ku.get("rel", []) if r[2] is not None]),
                "knowledge_match": {"status": "novel", "target_refs": [], "searched": ["03-knowledge/units"]},
                "note": "与既有 76 个 KU 逐一比对类型与名称，无命中（扬·奇肖尔德、流线型设计等既有对象经由跨包关系追加而非新建条目接入）",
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
            block["no_candidate_reason"] = "内容为背景性叙述或参考文献，压缩进语义单元但未产生独立候选"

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
        "# 2020-margolin-whd2-ch21-weimar 蒸馏总结", "",
        f"生成日期：{TODAY}　处理 profile：compact-v4", "",
        "## 覆盖", "",
        f"- 范围：卷二第21章《魏玛德国（1918—1933）》1 个文件（{scope_lines_total} 行），分 20 块逐块阅读覆盖 100%",
        f"- source blocks：{len(blocks)}；semantic units：{len(su_records)}；candidates：{len(candidates)}（全部为 KU）",
        "",
        "## 决策", "",
        f"- {len(KUS)} 个新 KU 全部经 Agent 裁决 approved 并写回 03-knowledge/units（人物 18、机构 10、作品 10、事件 5、术语 5、出版物 5、地点 4、政治实体 1）",
        f"- 跨包关系追加：{len(enriched)} 个既有 KU（{ '、'.join(enriched) }）获得第21章证据的关系与来源条目，版本号递增",
        "- 知识元初始状态：confidence=medium、consensus=tentative、evidence_status=source_backed",
        "- 挂载：E.1 设计与政治经济体（魏玛建制/包豪斯/住宅/工业）；D.1 传播、印刷与展览文化（达达/新版式/画报/商业艺术）",
        "",
        "## 中译疑误与待核项（译本批评素材）", "",
        "- 宝马'成立于1928年'：通行史实公司前身1916年成立，待核",
        "- 欧宝1932年Kadett'沿用了通用公司普利茅斯汽车的形式'：普利茅斯属克莱斯勒公司而非通用，疑误",
        "- 《国际广告艺术》（Gebrauchsgraphik）创刊年正文两处不一致（1926 / 1924），参考文献作1924—1938",
        "- 奇肖尔德发表十项准则的期刊：一处译作《印刷信息》（Typographische Mitteilungen），另一处译作《版式传播》，同刊异译",
        "- 许特·利霍茨基'来自波兰'：通行记载生于维也纳，待核（译注亦指出其名Margarete拼写差异）",
        "- 恩斯特·梅率队赴苏联时间：正文作'1925年到1930年间'，通行史实为1930年起，疑为译文压缩致误",
        "- 穆赫、华根菲尔德生卒年正文自相矛盾（译注已指出两处笔误）",
        "- 贝威（Béwé）：作者已注明'很可能由托尼特虚拟出来的法国建筑师'",
        "",
        "## 未解决项（研究债务）", "",
        "- 本章大量次要人物（波尔兹格、博世、陶特、施莱默、穆赫、克莱默、舒斯特、舍佩尔、莱许、斯托尔兹、豪斯曼、格罗兹、明岑贝格、霍尔韦恩、伯恩哈特、柯赫、艾尔巴尔、特朗普等）未建独立条目，其事实保留在相关 KU 正文与语义单元摘要中",
        "- 卷二中译本出版铭未见于语料，引用信息待核",
        "- 卷二第20、22—37章与卷一第1—19章正文未摄入，属后续 ingest 包范围",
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
            "acceptance_boundary": "Agent 对第21章全文（595行）逐段复读；发现为宝马成立年、普利茅斯归属、Gebrauchsgraphik创刊年、同刊异译、利霍茨基国籍表述、梅赴苏纪年等中译疑误，均已记录，未构成知识遗漏。次要人物未建条目为有意的规模裁决，事实保留于摘要。",
        },
        "outputs": {
            "units_written": units_written,
            "enriched_units": enriched,
        },
    }
    output_hashes = {}
    for name in ("source-map.jsonl", "semantic-units.jsonl", "candidate-ledger.jsonl", "summary.md"):
        output_hashes[name] = "sha256:" + hashlib.sha256(canonical_bytes(PKG / name)).hexdigest()
    manifest["output_hashes"] = output_hashes
    (PKG / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    units_written = render_units()
    enriched = enrich_existing_units()
    build_package(units_written, enriched)
    print(json.dumps({
        "units": len(units_written),
        "enriched": enriched,
        "package": PKG.as_posix(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
