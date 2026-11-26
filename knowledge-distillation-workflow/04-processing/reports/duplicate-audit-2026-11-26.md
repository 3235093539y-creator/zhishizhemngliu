# 知识元同义重复审计

> 日期：2026-11-26
> 范围：`03-knowledge/units/` 共 7339 个 KU；本报告只读，不修改知识库。

## 摘要

| 级别 | 含义 | 组数 |
|---|---|---:|
| A | 同类型同义实体，建议合并 | 20 |
| B | 跨类型同指，建议合并到主类型 | 6 |
| C | 同名但不同对象，保留区分 | 34 |
| D | `name_en` 截断/过短导致的假重复，修正字段 | 34 |

## A 级 · 建议合并（同类型）

| 名称 | 类型 | slugs | 建议 |
|---|---|---|---|
| 杜邦公司（Du Pont） | institution | du-pont / dupont | 建议合并 |
| 国际设计史与设计研究委员会（ICDHDS） | institution | icdhds / international-committee-for-design-history-and-design-studies | 建议合并 |
| 弗雷德里克·温斯洛·泰勒（Frederick Winslow Taylor） | person | frederick-taylor / frederick-winslow-taylor | 建议合并 |
| 艾莉森·克拉克（Alison Clarke） | person | alison-clarke / alison-j-clarke | 建议合并 |
| 费尔南·布罗代尔（Ferdinand Braudel） | person | ferdinand-braudel / fernand-braudel | 建议合并 |
| 赫伯特·西蒙（Herbert A Simon） | person | herbert-a-simon / herbert-simon | 建议合并 |
| 克里斯托弗·琼斯（J. Christopher Jones） | person | j-christopher-jones / jones | 建议合并 |
| 杰弗里·L·米克尔（Jeffrey L. Meikle） | person | jeffrey-l-meikle / meikle | 建议合并 |
| 约翰·A·沃克（John A. Walker） | person | john-a-walker / walker | 建议合并 |
| 菲利普·B. 梅格斯（Philip B. Meggs） | person | philip-b-meggs / philip-meggs | 建议合并 |
| 布鲁诺·马森（Bruno Mathsson） | person | bruno-mathsson / bruno-matthson | 建议合并 |
| 巴克明斯特·富勒（Buckminster Fuller） | person | buckminster-fuller / r-buckminster-fuller | 建议合并 |
| 查尔斯·科纳（Charles Coiner） | person | charles-coiner / charles-t-coiner | 建议合并 |
| 小赛勒斯·麦考密克（Cyrus McCormick Jr） | person | cyrus-mccormick-jr / cyrus-mccormick | 建议合并 |
| 河井宽次郎（Kawai Kanjir） | person | kawai-kanjir / kawai-kanjiro | 建议合并 |
| 比弗布鲁克勋爵（Beaverbrook） | person | beaverbrook / lord-beaverbrook | 建议合并 |
| 设计师式的认知方式（designerly ways of knowing） | term | designerly-ways-of-knowing / designerly-ways-of-knowing-2 | 建议合并 |
| 可持续设计（sustainable design） | term | sustainable-design / sustainable-design-2 | 建议合并 |
| 文化（Culture） | term | culture-concept / culture | 建议合并 |
| 《物体系》（The System of Objects / Le Système des objets） | publication | system-of-objects / system-of-objects-2 | 建议合并 |

## B 级 · 跨类型同指（建议合并到主类型）

| 名称 | 类型 | slugs | 建议 |
|---|---|---|---|
| 企业文献（corporate literature） | genre/term | corporate-literature-2 / corporate-literature | 建议合并为 genre |
| 杂志/定期刊物（magazine） | genre/term | magazine-2 / magazine | 建议合并为 genre |
| 报纸（newspaper） | genre/term | newspaper-2 / newspaper | 建议合并为 genre |
| 文化研究（cultural studies） | movement/term | cultural-studies-3 / cultural-studies-2 | 建议合并为 movement |
| 马克思主义（Marxism） | movement/term | marxism-2 / marxism | 建议合并为 movement |
| 后结构主义（post-structuralism） | movement/term | post-structuralism / poststructuralism | 建议合并为 movement |

## C 级 · 同名但不同对象（保留区分）

| 名称 | 类型 | slugs | 理由 |
|---|---|---|---|
| 美国机械工程师学会（ASME） | event/institution | asme / asme-2 | 机构 vs 1992 年会议 |
| 美国装饰艺术和手工艺联合会（AUDAC） | event/institution | audac / audac-2 | 机构 vs 第一次展览 |
| 海军部杂项武器发展董事局（DMWD） | event/institution | dmwd / dmwd-2 | 机构 vs 成立事件 |
| ICDHS 首届会议 | event/series | icdhs / icdhs-2 / icdhs-3 | 会议系列 vs 单届会议 |
| 2003 年悉尼科技大学 DTRS | event | dtrs / dtrs-2 | 不同年份的两届会议 |
| 莫斯科高等艺术暨技术学院（Vkhutemas） | event/institution | vkhutemas / vkhutemas-2 / vkhutemas-3 | 机构 vs 建立/关闭事件 |
| 科学研究与发展局（OSRD） | event/institution | osrd / osrd-2 | 机构 vs 成立事件 |
| 国家发展改革委员会（NDRC） | event/institution | ndrc / ndrc-2 | 机构 vs 成立事件 |
| 第一和第二自由艺术工作室（SVOMAS） | event/institution | svomas / svomas-2 | 机构 vs 成立事件 |
| 公共事业振兴署（WPA） | event/institution | wpa / wpa-2 | 机构 vs 失去支持事件 |
| 麻省理工学院（MIT） | event/institution | mit / mit-2 | 大学 vs 1999 年会议 |
| AIS/Design | event/institution | ais / ais-2 | 机构 vs 成立事件 |
| 日本设计史研究会（Design History Workshop Japan） | event/institution | design-history-workshop-japan / design-history-workshop-japan-2 | 机构 vs 成立事件 |
| 康泰·纳仕（Condé Nast） | institution/person | conde-nast / conde-nast-2 | 人物 vs 出版集团 |
| 亨利·凯泽（Henry Kaiser） | institution/person | henry-kaiser / henry-kaiser-2 | 人物 vs 工程公司 |
| 包豪斯灯（Bauhaus-Light） | publication/work | bauhaus-light / bauhaus-light-2 | 灯具 vs 专著 |
| 伊姆斯躺椅（Eames Lounge Chair） | publication/work | eames-lounge-chair / eames-lounge-chair-2 | 椅子 vs 专著 |
| 《特百惠：1950 年代美国的塑料承诺》（Tupperware: the Promise of Plastic in 1950s America） | publication/symbol | tupperware / tupperware-2 | 品牌/符号 vs 专著 |
| 《Design Science》 | publication/term | design-science / design-science-2 | 出版物 vs 概念 |
| 《Design Studies》 | publication/series | design-studies / design-studies-2 | 期刊 vs 系列论文 |
| 〈The State of Design History, Part I: Mapping the Field〉 | publication | state-of-design-history / state-of-design-history-2 | Part I vs Part II |
| 《重思设计思维（上）》（"Rethinking Design Thinking: Part I"） | publication | rethinking-design-thinking / rethinking-design-thinking-2 | Part I vs Part II |
| 彼得罗斯基 1992 年专著（Petroski 1992） | publication | petroski / petroski-2 | 1992 vs 2006 两部专著 |
| 克罗斯 A. C. 1984 论文 | publication | a-c / a-c-2 | 1984 vs 1986 两篇论文 |
| 道格拉斯 DC-2 | device/work | dc / dc-2 | DC-2 vs DC-3 两种机型 |
| SCR-720 机载雷达 | device/work | scr / scr-2 / scr-3 / scr-4 / scr-5 | SCR-300/536/584/625/720 不同设备 |
| MIG-1 战斗机 | device | mig / mig-2 | MIG-1 vs MIG-3 |
| La-5 战斗机 | device | la / la-2 | La-5 vs La-7 |
| TB-1 轰炸机 | device | tb / tb-2 | TB-1 vs TB-3 |
| 川崎 Ki-45 屠龙 | work | ki / ki-2 | Ki-45 vs Ki-48 |
| SM79 鹧鹰 | work | sm / sm-2 | SM79 vs SM93 |
| 现代主义（Modernism） | movement | modernism / modernisme | 现代主义 vs 加泰罗尼亚 Modernisme |
| 弗朗西斯·迪多（Fran） | person | fran-2 / fran-3 | 两个不同 Francis，需人工核对 |
| 19 世纪末（late 19th century） | period | late / late-2 | 19 世纪末 vs 1980 年代末 |

## D 级 · `name_en` 字段问题（修正，不合并）

| name_en | 类型 | slugs | 建议 |
|---|---|---|---|
| A. C | publication | a-c-2 / a-c | 补全 name_en |
| AIS | event/institution | ais-2 / ais | 补全 name_en |
| ASME | event/institution | asme-2 / asme | 补全 name_en |
| CAD | procedure/term | cad-2 / cad | 补全 name_en |
| Culture | term | culture-concept / culture | 补全 name_en |
| DC | device/work | dc-2 / dc | 补全 name_en |
| Design | event/publication | design-2 / design-3 / design | 补全 name_en |
| DMWD | event/institution | dmwd-2 / dmwd | 补全 name_en |
| DTRS | event | dtrs-2 / dtrs | 补全 name_en |
| Fran | person | fran-2 / fran-3 / fran | 补全 name_en |
| GAZ | institution/work | gaz / gaz-2 / gaz-3 | 补全 name_en |
| HP | publication/work | hp-2 / hp | 补全 name_en |
| IBM | institution/term | ibm / ibm-2 | 补全 name_en |
| Ki | work | ki-2 / ki | 补全 name_en |
| La | device | la-2 / la | 补全 name_en |
| late | period | late-2 / late | 补全 name_en |
| LEAR | event | lear-2 / lear | 补全 name_en |
| LM | institution/polity | lm / lm-2 | 补全 name_en |
| Me | event/work | me-2 / me | 补全 name_en |
| MIG | device | mig-2 / mig | 补全 name_en |
| MIT | event/institution | mit-2 / mit | 补全 name_en |
| MXY | device/event | mxy-2 / mxy | 补全 name_en |
| NDRC | event/institution | ndrc-2 / ndrc | 补全 name_en |
| OSRD | event/institution | osrd-2 / osrd | 补全 name_en |
| RCA | institution | rca-2 / rca | 补全 name_en |
| REA | institution/work | rea / rea-2 | 补全 name_en |
| SCR | device/work | scr-3 / scr-4 / scr-5 / scr-2 / scr | 补全 name_en |
| SM | work | sm-2 / sm | 补全 name_en |
| TB | device | tb-2 / tb | 补全 name_en |
| term | institution/person | term-6 / term | 补全 name_en |
| the | period | the-2 / the-3 / the-4 / the-5 / the-6 / the | 补全 name_en |
| TNCA | event | tnca-2 / tnca-3 / tnca | 补全 name_en |
| West | event/publication | west-2 / west | 补全 name_en |
| WPA | event/institution | wpa-2 / wpa | 补全 name_en |

## 结论

- A 级 20 组、B 级 6 组为建议合并项，共 26 组。
- C 级 34 组为同名但不同对象，不应合并；若强行合并会造成实体混淆。
- D 级 34 组是 `name_en` 截断/缩写造成的假重复，先修字段。
- 本轮只审计，不删除/合并任何 KU；合并批次需另行确认。
