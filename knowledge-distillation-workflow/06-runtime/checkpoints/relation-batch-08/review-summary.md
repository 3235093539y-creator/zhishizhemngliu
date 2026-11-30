# Relation Batch 08 复核摘要

- 批次：`relation-batch-08`（六篇台湾设计史文献）
- 候选总数：59（`desc` 47 条，`source` 12 条）
- 通过：42（`desc` 40 条，`source` 2 条）
- 拒绝：17（`desc` 7 条，`source` 10 条）
- 输出：`reviewed.jsonl`（仅通过条目，保留原字段并新增 `review_note`）

## 复核方法

1. 以 `03-knowledge/units/` 中 source/target 的标题、类型与“描述”段为首要证据；描述候选须在该段中明确出现“X 著／编／设计／提出”等关系表述。
2. 对描述不明或涉同名风险的条目，回到 `02-sources/` 原文核对；本批候选的 `evidence_ref` 多为 `#L1`，与实际证据行不符，故按原文实际行号复核并在 `review_note` 中注明。
3. 特别核对：`publication` 的 target 是否为该书作者/出版者；`work` 的 target 是否为设计者；`term` 的 target 是否为提出者。
4. 只保留 source 与 target 出现在同一句（或同一单位描述句）且方向正确的条目；同段相邻实体、同名异人、并列列举中的一项、泛泛“影响”均拒绝。

## 按 relation_type 计数

| relation_type | source → target | 候选 | 通过 | 拒绝 |
|---|---|---:|---:|---:|
| `authored_by` | publication → person | 31 | 26 | 5 |
| `published_by` | publication → institution | 5 | 2 | 3 |
| `created_by` | work → person | 9 | 9 | 0 |
| `introduced_by` | term → person | 5 | 5 | 0 |
| `influenced` | person → person | 2 | 0 | 2 |
| `located_at` | institution → place | 6 | 0 | 6 |
| `instantiates` | work → movement | 1 | 0 | 1 |
| **合计** | | **59** | **42** | **17** |

## 按 source_type 计数

| source_type | 候选 | 通过 | 拒绝 |
|---|---:|---:|---:|
| `publication` | 36 | 28 | 8 |
| `work` | 10 | 9 | 1 |
| `term` | 5 | 5 | 0 |
| `institution` | 6 | 0 | 6 |
| `person` | 2 | 0 | 2 |
| **合计** | **59** | **42** | **17** |

## 按 target_type 计数

| target_type | 候选 | 通过 | 拒绝 |
|---|---:|---:|---:|
| `person` | 47 | 40 | 7 |
| `institution` | 5 | 2 | 3 |
| `place` | 6 | 0 | 6 |
| `movement` | 1 | 0 | 1 |
| **合计** | **59** | **42** | **17** |

## 通过条目

### 1997 王鸿祥《设计史的再思考》（14 条）

| source → target | 依据 |
|---|---|
| 《工业设计简介》→ Roy B. Helfgott | 描述“Helfgott 与 Schiavo-Campo 著”；原文 L87“合著的《工业设计简介》”。 |
| 《工业设计简介》→ Salvatore Schiavo-Campo | 同上。 |
| 《造形原理》→ 李荐宏 | 描述“李荐宏、赖一辉编”；原文 L101。 |
| 《造形原理》→ 赖一辉 | 同上。 |
| 《西洋家具的发展》→ 王建柱 | 描述“王建柱编著”；原文 L101。 |
| 《包豪斯：现代设计教育的根源》→ 王建柱 | 同上。 |
| 《工业设计与实习》→ 许志杰 | 描述“许志杰编著”；原文 L101。 |
| 《工业设计-理论与实务》→ 简泽民 | 描述“简泽民著”；原文 L103。 |
| 《工业设计的基础》→ 曾坤明 | 描述“曾坤明著”；原文 L103。 |
| 《工业设计概论》→ 陈振甫 | 描述“陈振甫著”；原文 L103。 |
| 《近代设计史》→ 李玉龙 | 描述“李玉龙著”；原文 L105。 |
| 《设计史》→ 键和田务 | 描述“键和田务等著”；原文 L105。 |
| 《中华民国工业设计》→ CETRA | 原句“CETRA 于1995年出版……《中华民国工业设计》一书”。 |
| 《设计》杂志 → CETRA | 原句“CETRA的《设计》杂志”，单位描述亦称 CETRA 刊物。 |

### 2016 翁注重《从设计史跨界书写探究设计文化研究》（8 条）

| source → target | 依据 |
|---|---|
| The Culture of Design → Guy Julier | 原文 L17“由……Guy Julier 教授撰写”。 |
| Design andCreativity → Guy Julier | 原文 L17 列为 Julier 相关著述，注“2009；共同主编”。 |
| design culture turn → Guy Julier | 原文 L109“Julier提出「设计文化的转向」（design culture turn）”。 |
| Design History—Understanding Theory and Method → Kjetil Fallan | 原文 L56“Kjetil Fallan 于 2010 发表……一书”。 |
| Encyclopedia of 20th Century Design and Designers → Guy Julier | 原文 L146“他曾经汇编……”。 |
| Experimenta → Guy Julier | 原文 L17“担任……Experimenta……期刊的编辑”。 |
| Journal of Visual Culture → Guy Julier | 原文 L17“担任 Journal of Visual Culture……期刊的编辑”。 |
| New Spanish Design → Guy Julier | 原文 L17 将 New Spanish Design（1991）列为 Julier 相关著述。 |

### 2020 Dohmen 等《Art History and Design Dialogue》（14 条）

| source → target | 依据 |
|---|---|
| AEG 涡轮机厂 → Peter Behrens | 图 4.4“Designed by Peter Behrens”。 |
| 《荷马神化》花瓶 → John Flaxman | 图 3.3“John Flaxman, Apotheosis of Homer vase, designed c.1785”。 |
| AEG 时钟 → Peter Behrens | 图 4.2“Peter Behrens. Clock designed for AEG, 1908”。 |
| Dewesternization → Walter Mignolo | 原文 L118“as Mignolo highlights, crucially requires Dewesternization”。 |
| Encyclopédie → Denis Diderot | 描述“狄德罗与达朗贝尔主编”。 |
| epistemologies of the South → Boaventura de Sousa Santos | 术语即桑托斯著作书名（参考书目 Santos 2014）。 |
| 66 Frognal → Colin Lucas | 原文 L2138“66 Frognal by Colin Lucas”。 |
| Idea → Erwin Panofsky | 描述“帕诺夫斯基 1924 年著”。 |
| 斋浦尔门 → Samuel Swinton Jacob | 原文 L1620“designed by ... Samuel Swinton Jacob”。 |
| 洛弗尔海滨住宅 → Rudolf Schindler | 原文 L2060“Rudolf Schindler's Lovell Beach House”。 |
| Man-Made Futures → Robin Roy | 描述“克罗斯、艾略特、罗伊编”，罗伊为编者之一。 |
| shooting script → Charles S. Suchar | 原文 L168“proposed by the sociologist Charles Suchar”。 |
| AEG 水壶 → Peter Behrens | 图 4.3“Three versions of a water kettle designed for AEG”。 |
| The University Is Now on Air → Joaquim Moreno | 原文 L1928“a book The University Is Now on Air by ... Joaquim Moreno”。 |

### 2019 黄建平包豪斯视觉设计（3 条）

| source → target | 依据 |
|---|---|
| 《工业设计》第三期封面 → 大智浩 | 原文 L241“第三期的封面设计师为日本设计师大智浩”。 |
| 《新视觉》→ L. Moholy-Nagy | 描述“纳吉著作”。 |
| 《艺术的精神性》→ Kandinsky | 描述“康丁斯基艺术理论著作”。 |

### 2021 张继文包豪斯工艺（2 条）

| source → target | 依据 |
|---|---|
| 《领结椅》→ 林靖格 | 原文 L106“林靖格……设计的《领结椅》”。 |
| 形随在地 → 吴孝儒 | 原文 L127“吴孝儒，强调「形随在地（form follows story）」论述”。 |

### 2006 冯永华设计风格因素（1 条）

| source → target | 依据 |
|---|---|
| Principles of Art History → Heinrich Wölfflin | 描述“沃夫林著作”。 |

## 典型拒绝原因

### 1. 姓名或身份误配、同名异人（6 条）

| source → target | 问题 |
|---|---|
| 《人-机工程学》→ P H 莱文 | 证据句为“Alphonse Robert 与 Everysta Chapanis 合著”，未出现“莱文”；`p-h` 为研究“秩序原则”的另一人。 |
| Design History—Understanding Theory and Method → Sarah Allan | 证据句只提 Fallan 2010 专著，未提 Sarah Allan；Sarah Allan 为汉学家，与本书无关。 |
| Man-Made Futures → T. S. Eliot | 原句“克罗斯、艾略特、罗伊编”中的艾略特应为设计史学者 David Elliott；target 为诗人 T. S. Eliot，同名异人。 |
| New Design Source Book → Penny Sparke | 引句作“J. Sparke 著”，与 Penny Sparke 首字母不符；2016 年参考书目显示该书为 Sparke, P. 等五人合编，非单人“著”。 |
| John Ruskin → Camilo Mori | 证据句“影响威廉·莫里斯与工艺美术运动”未提 Camilo Mori；target 为无关的智利画家。 |
| John Ruskin → Elizabeth Reese | 同上；Elizabeth Reese 为罗维公共关系顾问，与拉斯金无关。 |

### 2. 引文主语为同段相邻实体，非 source（10 条）

| source → target | 问题 |
|---|---|
| Bauhaus → Copenhagen | 原句主语为合作协会登·普尔莫特（Den Permanente），非包豪斯。 |
| BBC → Leicester | 原句主语为莱塞斯特广场上的建筑，非 BBC；且 target“莱斯特城”与 Leicester Square 并非同一地点。 |
| BBC → Richmond | 原句主语为里奇蒙的奥迪安电影院，非 BBC。 |
| BBC → Perivale | 原句主语为佩里瓦尔的胡佛工厂，非 BBC。 |
| Design Issues → Design History Society | 《设计问题》由芝加哥伊利诺伊大学出版；设计史学会出版的是《设计史学报》，target 取自相邻分句。 |
| Design Museum → Maggiore | 原句主语为 Alessi 位于马焦雷湖畔的工厂，非设计博物馆。 |
| Deutscher Werkbund → Copenhagen | 原句主语为登·普尔莫特协会，非德意志制造联盟。 |
| Industrial Design → University of Illinois Chicago | 原句出版者是《设计问题》（Design Issues），非《工业设计》（Industrial Design）。 |
| Industrial Design → Design History Society | 同上；设计史学会出版《设计史学报》，与《工业设计》无关。 |
| Villa Savoye → modernist architecture | 原句为“勒·科布西耶的设计……现代主义建筑”的泛称，未点名萨瓦公寓。 |

### 3. target 仅为书中所涉对象，非作者（1 条）

| source → target | 问题 |
|---|---|
| The University Is Now on Air → Josep Renau | 证据句只说明该书作者为莫雷诺，Renau 为书中所涉艺术家/历史人物，非作者。 |

## 边界说明

- `New Design Source Book → Penny Sparke`：2016 年参考书目确实将 “Sparke, P.” 列为该五人参编书首名，但本候选引句是 1997 年参考书目中的 “J. Sparke 著”，首字母不符且非单人著作，按“同一句证据”标准从严拒绝。
- `Dewesternization → Walter Mignolo`：原文为 “as Mignolo highlights, crucially requires Dewesternization”，并非逐字“提出/首创”；按其在该段中的明确主张者地位保留。
- `Experimenta`、`Journal of Visual Culture` 两条为期刊“担任编辑”关系，非个人专著作者；因原句明确点出 Julier 与刊物的编辑关系，予以保留。
- 未修改 `03-knowledge/` 与 `02-sources/`，未提交 Git。
