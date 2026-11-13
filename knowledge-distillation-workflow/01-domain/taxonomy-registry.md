# Taxonomy Registry — 类型体系成长注册表 v7.0

> 版本：v7.0（2026-11-11）
> 本文件是 17 类 knowledge unit（9 基础 + 8 边界提升）的**唯一定义与 `sub_type` 权威**。`.agents/skills/01-intake/ingest/references/taxonomy.md` 只保留摄入时的字段提示；两者冲突时以本文件为准。
> v7.0 变更：保留 9 个基础类型 + 8 个语义独立的边界提升类（carrier、device、period、movement、genre、symbol、series、infrastructure），合计 17 类；其余 9 个边界提升类降回 sub_type / 旧 type。本轮不迁移现有 KU。

---

## 一、设计原则

1. **基础类型先行**：9 类基础 knowledge unit + 8 类边界提升 unit，6 类 structure node；Cluster 属于发现候选，不是结构类型。
2. **发现优先于预设**：新类型必须来自摄入、查询、审查中的反复结构性需求。
3. **类型晋升有证据**：候选类型必须证明现有类型无法清晰表达其语义角色。
4. **迁移可恢复**：新增、合并、弃用类型须保留映射记录（见 `06-runtime/governance/taxonomy-migration-map.json`）。
5. **领域可替换**：不同垂直领域可扩展不同类型，但共享同一套生命周期和审查协议。
6. **sub_type 优先，边界提升需批准**：能用 `sub_type` 表达的语义细化优先用 `sub_type`；只有反复出现、现有类型无法承载的边界族，经用户明确批准后才提升为独立 `type`。v7.0 的 8 个边界提升类即按此程序产生。

---

## 二、Knowledge Units（17 类：9 基础 + 8 边界提升）

| 目录 | type | 角色 | canonical sub_type | 主要边界 |
|---|---|---|---|---|
| `persons/` | `person` | 自然人行动者 | 19 | 族群/角色/物种 → term |
| `institutions/` | `institution` | 组织实体 | 32 | 建筑 → work；政权 → polity |
| `places/` | `place` | 地理空间/聚落/自然地理 | 14 | 政权 → polity；建筑 → work |
| `polities/` | `polity` | 政治实体/政治主体 | 14 | 地理 → place；朝代 → term |
| `works/` | `work` | 视觉/物质/设计对象 | 37 | 类型名 → term；文本 → publication |
| `publications/` | `publication` | 书目身份文本 | 23 | 载体 → carrier；签署 → event |
| `terms/` | `term` | 稳定术语/概念/类型名 | 28 | 具体物 → work；组织 → institution |
| `procedures/` | `procedure` | 可操作知识/流程/工艺 | 15 | 知识体系 → term；装置 → device |
| `events/` | `event` | 单一历史发生项 | 31 | 时期/过程 → term/topic |
| `carriers/` | `carrier` | 文本载体（边界提升 3） | — | 与 work.carrier 重叠 |
| `devices/` | `device` | 装置/工具（边界提升 4） | — | 与 work.tool/machine 重叠 |
| `periods/` | `period` | 时期（边界提升 10） | — | 与旧 term.period 重叠（legacy） |
| `movements/` | `movement` | 运动/风格/学派（边界提升 11） | — | 与旧 term.design_movement/style/school_of_thought 重叠（legacy） |
| `genres/` | `genre` | 体裁（边界提升 12） | — | 与 publication 子类重叠 |
| `symbols/` | `symbol` | 符号/品牌（边界提升 15） | — | 与旧 term.symbol_type/brand、work.logo 重叠（legacy） |
| `series/` | `series` | 系列（边界提升 16） | — | 与 event.exhibition、旧 term.series 重叠（legacy） |
| `infrastructures/` | `infrastructure` | 基础设施（边界提升 17） | — | 与 work.infrastructure/interior/film 重叠 |

### 2.1 person

- **定义**：有姓名、可指认的自然人历史行动者。
- **收**：设计师、建筑师、艺术家、发明家、企业家、政治家、官员、理论家、批评家、教育家、工匠、学者、工程师、哲学家、探险家、军人、摄影师、出版人；传说人物可建，但须标 `historicity: legendary`。
- **不收**：族群、角色、阶层、物种、无名群体、仅在参考文献中出现且正文未讨论的作者。
- **canonical sub_type**：

```text
designer | architect | artist | inventor | entrepreneur | politician | official |
theorist | critic | educator | craftsman | scholar | engineer | philosopher |
explorer | military | photographer | publisher | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 公务员与设计改革者 | official | |
| 建筑师、城市规划师 | architect | |
| 建筑师、设计师 | architect | 主身份取 architect |
| 建筑师、包豪斯首任校长 | architect | 校长身份入正文 |
| 建筑师、法兰克福厨房设计者 | architect | |
| 包豪斯末任校长、建筑师 | architect | |
| 包豪斯第二任校长 | architect | |
| 平面设计师 | designer | |
| 平面设计师、政治蒙太奇艺术家 | designer | 蒙太奇身份入正文 |
| 字体设计师 | designer | |
| 包豪斯金属工作室设计师 | designer | |
| 设计师与社会活动家 | designer | |
| 构成主义艺术家、版式革新者 | artist | |
| 柏林达达艺术家 | artist | |
| 艺术家、'墨茨'创立者 | artist | |
| 艺术批评家 | critic | |
| 设计理论家 | theorist | |
| 技术史与文化批评家 | theorist | |
| 设计史学者、设计史家、设计学者 | scholar | |
| 设计文化学者 | scholar | |
| 平面设计史学者、建筑与设计史学者、艺术史与设计史学者 | scholar | |
| 年鉴学派历史学家 | scholar | |
| 译者 | scholar | 除非本人是翻译理论家 |
| 包豪斯教员、包豪斯基础课程导师、包豪斯家具工作室导师、包豪斯广告与印刷工作室导师 | educator | 工作室身份入正文 |
| 独裁者、美国总统、革命家 | politician | |
| 航空工程师 | engineer | |
| legendary | other | 同时写 `historicity: legendary` |

- **边界规则**：具体个人 → person；族群、角色、阶层、物种 → term；家族/群体 → term（group）；无姓名群体不建 person；神话/传说人物可建但低置信度。
- **典型例**：格罗皮乌斯、贝伦斯、孙中山、甘地是 person；“苏美尔人”“法老”“工匠”“能人”是 term。

### 2.2 institution

- **定义**：有专名、有边界、可识别成员或职能的组织实体。
- **收**：公司、厂商、学校、学院、大学、协会、政党、博物馆、图书馆、档案馆、出版社、政府部门、研究机构、军队、行会、工会、工作室/事务所、媒体机构、基金会、国际组织、展览组委会、铸字厂、百货公司、设计部门、铁路公司、修道会、广告公司、政治联盟、合作社。
- **不收**：类型名/无专名工坊、建筑、地点、政权整体、政党执政的国家。
- **canonical sub_type**：

```text
company | school | university | association | party | museum | library | archive |
publisher | government_body | research_body | armed_forces | guild | union |
workshop_studio | media_outlet | foundation | international_body | exhibition_organizer |
type_foundry | department_store | design_school | design_firm | design_department |
manufacturer | railway_company | religious_order | advertising_agency |
political_alliance | cooperative | artist_group | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 出版社、出版公司、左翼出版社 | publisher | |
| 博物馆 | museum | 建筑另建 work |
| 大学、高等院校 | university | |
| 设计学校、艺术设计学校 | design_school | |
| 学术组织、行业组织、国际学术组织 | association | |
| 国际组织 | international_body | |
| 电器制造商、陶瓷制造商、家具制造商 | manufacturer | |
| 标准化机构、研究机构 | research_body | |
| 设计改良组织 | association | |
| 市政设计计划 | government_body | 计划本体可另建 work/topic |
| government_body/company | government_body | 主身份取政府机构 |

- **边界规则**：组织 → institution；类型名/无专名工坊 → term；建筑 → work；博物馆/学校/剧院所在地 → place；政党 → institution；政党执政的国家/政权 → polity；政府作为政权整体 → polity，具体部门/委员会 → institution；东印度公司 → institution，英属印度 → polity。
- **典型例**：德意志制造联盟、包豪斯、AEG、国民党、大英博物馆、马利克出版社是 institution；“设计学校”“工坊”“行会”作为类型名是 term。

### 2.3 place

- **定义**：地理空间、聚落、行政区域、自然地理。
- **收**：大区域、国家、城市、遗址、考古遗址、河流、岛屿、山脉、街区、聚落、殖民地地理区域、租界、通商口岸。
- **不收**：政体、文明、文化、朝代、建筑、机构、事件。
- **canonical sub_type**：

```text
region | country | city | site | archaeological_site | river | island | mountain |
district | settlement | colony | concession | treaty_port | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 城市 | city | |
| 地理区域 | region | |
| 遗址 | site | 考古遗址优先 `archaeological_site` |
| country | country | 已是 canonical |

- **边界规则**：地理空间 → place；政权 → polity；建筑 → work；机构 → institution；文明/文化 → structure node；`design_institution`、`museum`、`school` 不是 place 子类，分别归 institution；`political_entity` → polity。
- **典型例**：中国、德国、印度、埃及、巴黎、伦敦、美索不达米亚是 place；“清帝国”“英属印度”是 polity；“水晶宫”是 work。

### 2.4 polity

- **定义**：有领土、政权、存续期的政治实体。
- **收**：城邦、王国、帝国、共和国、民族国家、殖民地、占领区、傀儡政权、联邦、自治领、哈里发国家、土邦、政权整体（regime）。
- **不收**：纯地理空间、文明/文化、朝代分期、具体政府部门、政党、国际组织。
- **canonical sub_type**：

```text
city_state | kingdom | empire | republic | nation_state | colonial_territory |
occupied_territory | puppet_state | federation | dominion | caliphate |
princely_state | regime | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 帝国 | empire | |
| 共和国 | republic | |
| 社会主义联邦国家 | federation | |
| 战间期德国政体 | regime | |
| `place.sub_type: political_entity` | polity | 旧 8 类时代的临时方案，废弃 |

- **边界规则**：地理空间 → place；朝代 → term（dynasty）；时期 → period；政党/具体部门 → institution；政府作为政权整体 → polity；文明 → civilization 结构节点；政权不另建同名 place，领土/首都用字段指向 place。
- **典型例**：魏玛共和国、纳粹德国、苏联、英属印度、日伪满洲国、清帝国、中华民国是 polity；“德国”“中国”“印度”作为地理区域是 place。

### 2.5 work

- **定义**：具体可指认的视觉/物质/设计对象。
- **收**：建筑、建筑群、室内、家具、产品、产品线、家电、平面作品、海报、期刊单期、书籍封面、版面、字体、标志、包装、织物、时装、首饰、陶瓷器、玻璃器、金属器、容器、工具、机器、车辆、飞机、舰船、武器、纪念碑、图像、展陈设计、模型、乐器、影片、载体、基础设施。
- **不收**：类型名、材料、方法、文本、事件、机构。
- **canonical sub_type**：

```text
architecture | building_complex | interior | furniture | product | product_line |
appliance | graphic | poster | periodical_issue | book_cover | typography |
typeface | logo | packaging | textile | fashion | jewelry | ceramic | glass |
metalwork | vessel | tool | machine | vehicle | aircraft | ship | weapon |
monument | image | exhibition_design | model | instrument | film | carrier |
infrastructure | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 博览会展馆 | exhibition_design | |
| 工业建筑、教育建筑、示范住宅 | architecture | |
| 钢管家具、悬臂钢管家具 | furniture | |
| 无衬线字体 | typeface | |
| 标准化厨房 | interior | |
| 灯具 | product | |
| 装饰手抄本 | image | 文本另建 publication |
| 宣言文献 | publication | 文本归 publication，实物载体才归 work |

- **边界规则**：类型名 → term；具体那一件 → work；文本 → publication；载体 → carrier；装置 → device；方法 → procedure；建筑作为设计物 → work，作为地点 → place；具体展览 → event，展陈设计 → work。
- **典型例**：青铜方鼎、福特 T 型车、水晶宫、包豪斯校舍、Futura、虎标万金油跃虎商标是 work；“鼎”“汽车”“海报”“印章”作为类型名是 term。

### 2.6 publication

- **定义**：有书目身份或文本身份的著作。
- **收**：专著、论文、期刊、报纸、宣言、目录、展览图录、商品目录、教材、技术手册、法律文本、条约、宪法、标准、计划、报告、铭文、宗教文本、参考书、小册子、编著/文集。
- **不收**：文本载体（卷轴、泥板、甲骨、石碑、书籍实物）、口头传统、期刊单期封面、具体展览。
- **canonical sub_type**：

```text
monograph | article | journal | periodical | newspaper | manifesto | catalogue |
exhibition_catalogue | trade_catalogue | textbook | technical_manual | legal_text |
treaty | constitution | standard | plan | report | inscription | religious_text |
reference_work | pamphlet | edited_volume | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 专著、设计理论专著、通史专著、跨学科历史著作 | monograph | |
| 学术期刊 | journal | |
| 先锋派杂志、商业艺术杂志、左翼画报、画报周刊 | periodical | |
| 期刊文章 | article | |
| 教材 | textbook | |
| 论文集、文献合集、编著 | edited_volume | |

- **边界规则**：文本 → publication；载体 → carrier；期刊整体 → publication，单期封面 → work（periodical_issue）；条约/宪法文本 → publication，签署/颁布 → event；政策方案文本 → publication，政策概念 → term，实施 → event；具体著作的不同版本可合并为一条并记 `edition`。
- **典型例**：《死亡之书》《考工记》《装饰法则》《凡尔赛条约》《柏林画报》是 publication；莎草纸卷轴、泥板文书、甲骨文片是 carrier。

### 2.7 term

- **定义**：稳定概念、类型名、族群名、角色名、材料名、分期名、风格名、主义、原则、技术名称。
- **收**：概念、设计运动、风格、学派、意识形态、原则、材料、族群、角色、物种、文字系统、器物类型、工具类型、车辆类型、船型、印章类型、海报类型、服饰类型、符号类型、技术、时期、朝代、政策、运动式治理、品牌、单位、职业。
- **不收**：具体个人、具体物、具体文本、单次事件、具体政权、具体组织。
- **canonical sub_type**：

```text
concept | design_movement | style | school_of_thought | ideology | principle |
material | ethnic_group | role | species | script | vessel_type | tool_type |
vehicle_type | ship_type | seal_type | poster_type | garment_type | symbol_type |
technology | period | dynasty | policy | campaign | brand | unit | profession | other

> 注：`design_movement / style / school_of_thought` 已提升为 `movement` 的 canonical sub_type；term 表中保留为 legacy，新记录不再使用。`period` / `brand` / `symbol_type` 同理分别提升为 `period` / `symbol`。
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 设计运动、先锋艺术运动、艺术与设计运动谱系、编史运动 | design_movement（legacy → movement） | |
| 设计风格、理性审美观念 | style | |
| 设计概念、历史概念、政治经济概念、经济概念、生产组织概念、设计现代性概念、设计研究概念 | concept | |
| 视觉技术 | technology | |
| 现代图形设计准则 | principle | |
| 被拒绝的术语 | concept | |
| series/concept | concept | series 义另建 event/term |

- **边界规则**：运动/风格/学派 → movement；有成员、章程、展览/出版等组织行为 → institution；朝代 → term（dynasty）；时期 → period；文明/文化 → structure node；具体物 → work；具体文本 → publication；概念 → term，断言 → claim；`event.sub_type: movement` 废弃，运动本体一律 `movement.design_movement`。
- **典型例**：新艺术运动、风格派、包豪斯风格、现代主义、标准化、楔形文字、苏美尔人、法老、能人、清王朝是 term；包豪斯学校是 institution，包豪斯校舍是 work。

### 2.8 procedure

- **定义**：可执行的方法、工艺、流程、工序。
- **收**：制陶、冶铁、印刷、纺织、造船、建筑工序、设计流程、生产流程、管理流程、分析方法、工作流。
- **不收**：知识体系/技术名（归 term）、装置/工具（归 work）、单次发生（归 event）、长期过程（归 topic/claim）。
- **canonical sub_type**：

```text
craft | manufacturing | construction | printing | production_system |
graphic_technique | management_method | design_method | design_process |
agricultural | administrative | military | analytical_method | workflow | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| manufacturing | manufacturing | 已是 canonical |
| design_method | design_method | 已是 canonical |
| process | design_process | |
| workflow | workflow | 已是 canonical |

- **边界规则**：可执行步骤 → procedure；知识体系/技术名 → term；装置/工具 → work；单次发生 → event；长期过程 → topic/claim；“某技术的起源”只有原文给出明确时间/地点/人物时才建 event。
- **典型例**：陶轮制陶、犁耕、青铜范铸、楔形文字书写、标准化生产、蒙太奇、印刷是 procedure；“陶轮”“印刷机”是 work，“印刷术”“标准化”是 term。

### 2.9 event

- **定义**：有明确时间、地点、参与者的单一历史发生项。
- **收**：战争、战役、革命、起义、政变、展览、会议、签约、创立、解散、危机、罢工、有起止的运动、发现、文本首次发表、政策发布、首映、吞并、征服、炮击、迁徙、专利、审判、演讲、投降、入侵、宣战、撤离、首次使用、首飞。
- **不收**：长期过程、时代/分期、朝代、文明/文化、风格/运动本体、制度/政策概念。
- **canonical sub_type**：

```text
war | battle | revolution | uprising | coup | exhibition | conference |
treaty_signing | founding | dissolution | crisis | strike | campaign | discovery |
publication_event | policy_launch | premiere | annexation | conquest | bombardment |
migration | patent | trial | speech | surrender | invasion | declaration_of_war |
evacuation | first_use | first_flight | other
```

| 旧值（legacy） | canonical | 备注 |
|---|---|---|
| 万国博览会、展览事件 | exhibition | |
| 战争事件、战争事件序列 | war | 序列整体可另建 term/period |
| 政治革命事件 | revolution | |
| 经济事件、经济危机事件 | crisis | |
| 学科建制事件 | founding | 学术会议另建 conference |

- **边界规则**：有明确起止、参与者、被作为单一历史单元讨论 → event；长期过程 → topic/claim；时代/分期 → period；朝代 → term（dynasty）；运动本体 → movement；**`event.sub_type: movement` 废弃**，只保留有单次节点的运动事件（campaign）。
- **典型例**：第一次世界大战、十月革命、1851 年万国工业博览会、五四运动、大萧条、西班牙内战是 event；“战间期”“博览会时代”“工业革命（时期）”是 period。

### 2.10 carrier

- **定义**：承载文本的物质载体，本身不是书目文本。
- **收**：泥板、莎草纸卷轴、甲骨、铭文石、手抄本、书籍实物。
- **不收**：文本内容（→ publication）、具体图像（→ work.image）。
- **canonical sub_type**：`tablet | scroll | oracle_bone | inscription_stone | manuscript | book | other`
- **与旧类关系**：`promoted_from: work.carrier`；`overlaps_with: [work, publication]`。
- **迁移来源**：work 中 `sub_type=carrier` 的 KU。
- **典型例**：莎草纸卷轴、泥板文书、甲骨文片。

### 2.11 device

- **定义**：具体装置、工具、机器、仪器、武器、车辆等可指认的人造物。
- **收**：陶轮、犁、印刷机、织机、蒸汽机、机枪、坦克。
- **不收**：使用方法（→ procedure）、类型名（→ type_name）、基础设施（→ infrastructure）。
- **canonical sub_type**：`tool | machine | instrument | vehicle | weapon | other`
- **与旧类关系**：`promoted_from: work.tool/machine/vehicle/weapon`；`overlaps_with: [work]`。
- **迁移来源**：work 中 `sub_type=tool/machine/vehicle/weapon` 的 KU。
- **典型例**：陶轮、维克斯机枪、马克 I 坦克。

### 2.12 period

- **定义**：有起止的时期/时代/分期，不是单次事件。
- **收**：青铜时代、铁器时代、魏玛时期、战间期、战后时期、博览会时代。
- **不收**：单次事件（→ event）、朝代（→ term.dynasty）、长期过程（→ topic/claim）。
- **canonical sub_type**：`era | age | dynasty_period | interwar | postwar | other`
- **与旧类关系**：`promoted_from: term.period`；`overlaps_with: [term, event]`。
- **迁移来源**：term 中 `sub_type=period` 的 KU。
- **典型例**：青铜时代、两次世界大战间期、博览会时代。

### 2.13 movement

- **定义**：有名称、时段、参与者与阵地的运动/风格/学派。
- **收**：工艺美术运动、新艺术、风格派、构成主义、现代主义、维也纳分离派。
- **不收**：有正式组织的机构（→ organization）、单届展览（→ event）、文明/文化（→ structure）。
- **canonical sub_type**：`design_movement | style | school_of_thought | ideology | avant_garde | other`
- **与旧类关系**：`promoted_from: term.design_movement/style/school_of_thought`；`overlaps_with: [term]`。
- **迁移来源**：term 中上述 sub_type 的 KU。
- **典型例**：工艺美术运动、新艺术、风格派、达达主义。

### 2.14 genre

- **定义**：文本的体裁/文类，不是具体文本。
- **收**：专著、期刊、报纸、宣言、目录、教材、报告、图录。
- **不收**：具体文本（→ publication）、载体（→ carrier）。
- **canonical sub_type**：`monograph | periodical | newspaper | manifesto | catalogue | textbook | report | other`
- **与旧类关系**：`promoted_from: publication` 的体裁维度；`overlaps_with: [publication]`。
- **迁移来源**：publication 中按体裁细分的 KU（可选）。
- **典型例**：期刊、宣言、展览图录。

### 2.15 symbol

- **定义**：符号、标志、品牌、吉祥物、旗帜等视觉识别物。
- **收**：锤子与镰刀标志、卐字、虎标万金油跃虎商标、桂格麦片男子。
- **不收**：具体海报/包装（→ work）、品牌概念（→ term（concept））、公司（→ organization）。
- **canonical sub_type**：`logo | emblem | brand | mascot | flag | other`
- **与旧类关系**：`promoted_from: term.symbol_type/brand, work.logo`；`overlaps_with: [term, work]`。
- **迁移来源**：term 中 `symbol_type/brand`、work 中 `logo` 的 KU。
- **典型例**：锤子与镰刀标志、虎标万金油跃虎商标。

### 2.16 series

- **定义**：有统一品牌/主题的系列，不是单届/单件。
- **收**：世界博览会、米兰三年展、沙龙展、期刊系列、讲座系列。
- **不收**：单届展览（→ event）、单期/单件（→ work）、组委会（→ organization）。
- **canonical sub_type**：`exhibition_series | publication_series | event_series | lecture_series | other`
- **与旧类关系**：`promoted_from: event.exhibition/term.series`；`overlaps_with: [event, term]`。
- **迁移来源**：event 中系列展、term 中系列概念的 KU。
- **典型例**：世界博览会、米兰三年展。

### 2.17 infrastructure

- **定义**：线路、车站、网络、市政工程等基础设施建成物。
- **收**：铁路线、车站、电网、供水系统、运河、港口。
- **不收**：运营公司（→ organization）、沿线地区（→ place）、单件车辆（→ device）。
- **canonical sub_type**：`transport | utility | communication | urban | industrial | other`
- **与旧类关系**：`promoted_from: work.infrastructure/interior/film`；`overlaps_with: [work]`。
- **迁移来源**：work 中 `infrastructure/interior/film` 的 KU。
- **典型例**：加拿大太平洋线、伦敦地铁线路。

### 2.18 跨类型边界总表

| # | 判断问题 | 归属 | 例 |
|---|---|---|---|
| 1 | 类型名还是具体那一件？ | 类型名 → `term`；具体物 → `work` | 鼎 / 青铜方鼎；汽车 / 福特 T 型车 |
| 2 | 建筑作为设计物还是地点？ | 设计物 → `work`；地点 → `place` | 水晶宫 / 伦敦；包豪斯校舍 / 德绍 |
| 3 | 文本还是载体？ | 文本 → `publication`；载体 → `work` | 《死亡之书》 / 莎草纸卷轴 |
| 4 | 装置还是方法？ | 装置 → `work`；方法 → `procedure` | 陶轮 / 陶轮制陶 |
| 5 | 知识体系还是动作？ | 知识体系 → `term`；动作 → `procedure` | 楔形文字 / 楔形文字书写 |
| 6 | 个人、群体、角色还是物种？ | 个人 → `person`；其余 → `term` | 格罗皮乌斯 / 苏美尔人、法老、能人 |
| 7 | 地理空间还是政权？ | 地理 → `place`；政权 → `polity` | 中国 / 清帝国、中华民国；印度 / 英属印度 |
| 8 | 地点还是组织？ | 组织 → `institution`；地点 → `place` | 现代艺术博物馆 / 纽约 |
| 9 | 组织还是政权？ | 组织 → `institution`；政权整体 → `polity` | 国民党 / 中华民国；纳粹党 / 纳粹德国 |
| 10 | 单次发生、时期还是过程？ | 单次 → `event`；时期 → `term`；过程 → topic/claim | 一战 / 两次世界大战间期 / 工业化 |
| 11 | 运动、风格、学派还是组织？ | 组织行为 → `institution`；其余 → `term` | 包豪斯学校 / 包豪斯风格；达达俱乐部 / 达达主义 |
| 12 | 文明、文化、朝代、时期？ | 文明 → civilization；文化 → culture；朝代/时期 → `term` | 古埃及文明 / 仰韶文化 / 清王朝 / 青铜时代 |

### 2.19 兼容与迁移

1. **canonical 用英文 snake_case**；旧中文 `sub_type` 不改现有 KU 文件，读取时按上表映射；下次编辑该 KU 时再归一。
2. **废弃 sub_type**：`event.movement` → `movement.design_movement`（v7.0 起可归 `movement`）；`place.design_institution`、`place.museum`、`place.school` → `institution`；`place.sub_type: political_entity` → `polity`。
3. **一个对象一个主类型**：`sub_type` 不同不构成重复建档理由；同一现实对象的多重身份用 relation 表达。
4. **v7.0 的 8 个边界提升类迁移**：现有 253 个 KU 已于 2026-11-11 按 `promoted_from` 映射完成迁移；后续新增仍按逐类 dry-run、audit 执行。
5. **迁移留痕**：v5.0 词表、v6.0 的 17 类候选、v7.0 的 17 类定案均记入 `taxonomy-migration-map.json`。

#### 2.19.1 v7.0 降级的 9 个候选类

v6.0 曾把 17 组边界全部提升为 type；v7.0 只保留 8 个语义独立的类，其余 9 个降回旧 type/sub_type，不再作为 KU `type`：

| v6.0 候选 type | v7.0 回到 | 处理 |
|---|---|---|
| `type_name` | `term` | 用 `sub_type=vessel_type/tool_type/...` 表达 |
| `architecture` | `work` | 用 `sub_type=architecture` 表达 |
| `knowledge_system` | `term` | 用 `sub_type=technology/concept` 表达 |
| `social_group` | `term` | 用 `sub_type=ethnic_group/role/species` 表达 |
| `political_entity` | `polity` | 政权本体归 `polity` |
| `organization` | `institution` | 组织实体归 `institution` |
| `regime` | `polity` | 用 `sub_type=regime` 表达 |
| `assertion` | `claim` 层 / `term` | claim 仍不建 KU；概念归 `term` |
| `civilization_entity` | `structure/civilizations` | 文明体仍作 structure node |

---

## 三、Structure Nodes（6 类）

| 目录 | node_type | 角色 | 判断规则 |
|------|-----------|------|---------|
| `structure/domains/` | `domain` | Level 1 总问题域 | 当前项目世界设计史与理论 |
| `structure/dimensions/` | `dimension` | Level 2 分析维度 | 当前 A–E 五维度 |
| `structure/themes/` | `theme` | Level 3 稳定问题群 | A.1/B.2 等代码 |
| `structure/civilizations/` | `civilization` | Level 4 文明综合体 | 城市、文字、政体、社会分层、复杂经济、大型公共工程 |
| `structure/cultures/` | `culture` | Level 5 考古学/区域文化 | 共同物质遗存组合；不等于国家或文明 |
| `structure/topics/` | `topic` | Level 6 可研究问题 | 组织多类 KU 材料 |

> structure node 不是 knowledge unit。如果一个对象可包含多个 unit，应提升为 structure node。
> canonical hierarchy 为 `domain -> dimension -> theme -> civilization -> culture -> topic -> KU`。Cluster 仅存在于 discovery candidate/work package，可对任意层级形成召回信号，但不能作为正式 structure node。
> 文明可以包含文化；文化不能自动升级为文明。文明/文化的主干归属用 `parent_*` 字段，跨切面关联才用普通 relation。
> 运动/风格/学派不是 culture；运动本体归 `movement.design_movement`，需要历史叙述时另建 theme/topic 结构节点。

---

## 四、Assertion & Evidence 层

| 元素 | 存储 | 格式 |
|------|------|------|
| `claim` | `quality/claim-registry.yml` | YAML |
| `evidence` | `quality/` | JSON |
| `source` | 嵌入 claim/evidence | 内联 |
| `citation` | 嵌入 source | Chicago 17th |

> claim 不作为 knowledge unit 目录存在。旧 ideas/ 目录已归档至 claim-registry.yml。

---

## 五、废弃类型映射

| 旧 type | 新 type | 迁移日期 |
|---------|---------|---------|
| `concept` | `term` | 2026-05-08 |
| `technique` | `procedure` 或 `term` | 2026-05-08 |
| `case` | `event` 或 `topic`（structure node） | 2026-05-08 |
| `idea` | `claim-registry.yml` 或 `term` | 2026-05-08 |
| `theme` | structure node（非 knowledge unit） | 2026-05-08 |
| `conflict` | frontmatter `conflicts` 字段或 quality/ | 2026-05-08 |

**v5.0 废弃的 sub_type**：

| 旧 type.sub_type | 新归属 | 迁移日期 |
|---|---|---|
| `event.movement` | `movement.design_movement` | 2026-11-11 |
| `place.design_institution` | `institution` | 2026-11-11 |
| `place.museum` | `institution` | 2026-11-11 |
| `place.school` | `institution` | 2026-11-11 |
| `place.political_entity` | `polity` | 2026-11-11 |

完整映射见 `06-runtime/governance/taxonomy-migration-map.json`。
