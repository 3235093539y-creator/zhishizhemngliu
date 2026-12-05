# Batch E 来源关系复核小结

日期：2026-12-06
输入窗口（共 4 篇、146 段）：

- `2020-margolin-whd2-ch20-soviet-union.jsonl`（40 段）
- `2017-lees-maffei-design-history-at-40.jsonl`（26 段）
- `2020-margolin-whd1-ch18-avant-garde.jsonl`（40 段）
- `1982-cross-designerly-ways-of-knowing.jsonl`（40 段）

输出：`reviewed/batch-e.jsonl`（仅通过条目，22 条）。

## 总览

- 通过 22 条，覆盖 13 个窗口；tier1 13 条、tier2 9 条。
- 类型分布：associated_institution 11、located_at 6、influenced 2、authored_by 1、created_by 1、occurred_at 1、published_by 0。
- 产出集中在 `2017-lees-maffei-design-history-at-40`（19 条，主要为学者—机构隶属与机构—地点）；`2020-margolin-whd2-ch20-soviet-union` 2 条、`2020-margolin-whd1-ch18-avant-garde` 1 条；`1982-cross-designerly-ways-of-knowing` 为 0 条。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | created_by | associated_institution | located_at | influenced | occurred_at | published_by |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020-margolin-whd2-ch20-soviet-union | 40 | 2 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 2017-lees-maffei-design-history-at-40 | 26 | 19 | 10 | 0 | 1 | 11 | 6 | 0 | 1 | 0 |
| 2020-margolin-whd1-ch18-avant-garde | 40 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 1982-cross-designerly-ways-of-knowing | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 合计 | 146 | 22 | 13 | 1 | 1 | 11 | 6 | 2 | 1 | 0 |

## 通过条目

| # | source | target | 类型 | tier | 来源行 |
|---:|---|---|---|---|---|
| 1 | communist-manifesto | karl-marx | authored_by | tier1 | soviet L29 |
| 2 | alfred-leete | james-montgomery-flagg | influenced | tier2 | soviet L46 |
| 3 | joana-ozorio-de-almeida-meroz | leiden-university | associated_institution | tier1 | lees L27 |
| 4 | leiden-university | netherlands | located_at | tier2 | lees L27 |
| 5 | fredie-flore | university-of-leuven | associated_institution | tier1 | lees L35 |
| 6 | javier-gimeno-martinez | vrije-universiteit-amsterdam | associated_institution | tier1 | lees L35 |
| 7 | meret-ernst | hgk-fhnw | associated_institution | tier1 | lees L35 |
| 8 | ben-highmore | university-of-sussex | associated_institution | tier1 | lees L21 |
| 9 | university-of-sussex | united-kingdom | located_at | tier2 | lees L21 |
| 10 | design-history-society | england | located_at | tier1 | lees L11 |
| 11 | trond-klevgaard | westerdals-oslo-school-of-arts | associated_institution | tier1 | lees L31 |
| 12 | s-ren-rosenbak | umea-institute-of-design | associated_institution | tier1 | lees L23 |
| 13 | umea-university | sweden | located_at | tier2 | lees L23 |
| 14 | grace-lees-maffei | university-of-hertfordshire | associated_institution | tier1 | lees L7 |
| 15 | katharine-collins | university-of-hertfordshire | associated_institution | tier2 | lees L47 |
| 16 | caroline-munklinde | university-of-hertfordshire | associated_institution | tier2 | lees L47 |
| 17 | making-and-unmaking-the-environment | norway | occurred_at | tier1 | lees L17 |
| 18 | iq | holger-strom | created_by | tier1 | lees L39 |
| 19 | holger-strom | kilkenny-design-workshops | associated_institution | tier2 | lees L39 |
| 20 | fam | netherlands | located_at | tier1 | lees L39 |
| 21 | fam | ireland | located_at | tier2 | lees L39 |
| 22 | orphism | sonia-delaunay | influenced | tier2 | avant-garde L81 |

同一证据句支撑多条的窗口：lees L23 支撑 Rosenbak→Umeå Institute of Design 与 Umeå University→Sweden；lees L27 支撑 Meroz→Leiden 与 Leiden→Netherlands；lees L35 支撑 Floré、Gimeno Martínez、Ernst 三条；lees L39 支撑 IQ 台灯、Strom→Kilkenny、Fam→荷兰/爱尔兰四条；lees L47 支撑 Collins、Munklinde 两条。

## 类型与 tier

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|
| associated_institution | person → institution | 11 | 括号/“of”标注的学者隶属；“colleagues at”“for KDW”降 tier2 |
| located_at | institution/work → place | 6 | 机构与国名直接并置；“founded in England”；Fam“designed in / manufactured and sold in” |
| influenced | person/movement → person | 2 | Leete→Flagg“援引”海报；Orphism→Sonia Delaunay“运用色彩理论” |
| authored_by | publication → person | 1 | 《共产党宣言》作者马克思 |
| created_by | work → person | 1 | IQ 台灯由 Holger Strom 设计 |
| occurred_at | event → place | 1 | Making and Unmaking the Environment 会议在挪威 |
| published_by | publication → institution | 0 | 窗口内出版机构与 publication slug 无法同时对应 |

tier2 共 9 条：Leete→Flagg（“援引”偏视觉借鉴）、Leiden→荷兰 / Sussex→英国 / Umeå→瑞典（机构与国名并置需轻推）、Collins / Munklinde（“colleagues at”）、Strom→Kilkenny（“for”为委托/服务关系）、Fam→爱尔兰（制造销售地而非设计地）、Orphism→Delaunay（“运用理论”而非明写“影响”）。

## 拒绝原因（按窗口主因计）

### soviet-union（38 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 16 | 作者、出版社多无对应 slug；作品名与 publication slug 不匹配 |
| 人物 slug 缺失 | 12 | Dmitry Moor（影响句来源）、Konstantin Yuon、Alexander Tairov、Alexander Vesnin、Ivan Malyutin、Vladimir Kozlinsky 等不在候选 |
| 作品/机构 slug 缺失 | 7 | “罗斯塔之窗”、马雅科夫斯基与罗德琴科合办广告社、具体海报与电影海报均无 slug；Kamerny Theater 有 slug 但 Tairov 无 |
| 并列列举/其他 | 3 | 建筑师名单、出版物作者名单、图版版权说明 |

### lees-maffei-at-40（16 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 标题/邮箱/图片/致谢等非关系句 | 6 | 无受控关系谓词 |
| 书目条目 | 4 | Meroz & Gimeno 2016、Petroski、Rubio 等缺 publication slug，出版社不等于受控关联 |
| 人物或机构 slug 缺失 | 4 | Sorcha O'Brien 不在候选（Kingston University 在候选但不建）；Kjetil Fallan→University of Oslo 未明示隶属，未建；Journal of Design History 无 publication slug，未建 published_by |
| 概念归属/泛论 | 2 | “expanded domain”归属 Meroz 与 Gimeno Martínez，无受控类型；Switzerland 设计史现状泛论 |

### avant-garde（39 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 法语 OCR 乱码段 | 21 | 无可抽实体关系 |
| 书目条目 | 8 | 作者、出版机构多无 slug；Yale University Art Gallery 有 slug 但无对应 publication/work slug |
| 人物 slug 缺失 | 6 | Marinetti、Apollinaire、Robert Delaunay、Leah Dickerman、Hans Richter、Hugo Ball 等不在候选 |
| 作品 slug 缺失 | 3 | 具体书籍、宣言、海报、诗集装帧无 slug |
| 方向不符 | 1 | Dada 在苏黎世/巴黎/纽约属运动—地点，不属 located_at 允许方向 |

### 1982-cross-designerly-ways-of-knowing（40 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 理论/论证段，无受控关系 | 31 | 讨论“designerly ways of knowing”、教育哲学，无可抽实体谓词 |
| 人物 slug 缺失或类型不符 | 7 | Archer 候选 slug 实为 procedure「系统设计方法（Archer）」，不能作 influenced 目标；Alexander 仅姓氏；Peters、McPeck、Lawson、Jones 无候选 |
| 出版物—作者无明确署名 | 2 | `design-in-general-education` 为 RCA 报告，但 `royal-college-of-art` 不在候选且 Nigel Cross 非该报告作者；`designerly-ways-of-knowing` 是 term，不是 publication |

## 边界处理说明

- **候选 slug 类型校验**：`archer` 在知识库中为 procedure 而非 person，故 1982 L9/L14“Nigel Cross 承接 Archer 论点”未按 influenced 收录；同理 `anita-cross` 仅有点名、无受控谓词。
- **located_at 口径**：只收机构名与地点直接并置的表述（如 `Leiden University, Netherlands`、`University of Sussex, UK`、`founded in England`），与既有批次（`Kjetil Fallan (University of Oslo, Norway)` 等）一致；未把研究兴趣、游历或“in the world's museums”等泛论升级为所在地。
- **occurred_at 方向**：会议—国家 `norway` 通过；未把 `University of Oslo`（institution）当作 place 类型目标。
- **associated_institution 口径**：括号、“of”、署名行直接判 tier1；“colleagues at”“designed … for”需轻推，判 tier2。
- **authored_by 口径**：仅收原文明确“作者”表述（《共产党宣言》），未把“某某的《书名》”在缺 publication slug 时强行建边。
- **未使用同段共现**：同段并列的人物、机构、地名不自动成边（如 Dada 诸城、苏联建筑师名单、书目作者名单）。
- 未改动 `03-knowledge/`，未执行任何 Git 操作。
