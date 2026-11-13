# 知识元类型分类体系（Knowledge Unit Taxonomy）

> 完整定义以 `AGENTS.md` 与 `01-domain/` 为准。**类型与 `sub_type` 以 `01-domain/taxonomy-registry.md` v5.0 为权威**；本文件只保留摄入时的字段提示与命名规则。类型生命周期、新类型候选和晋升条件详见该 registry。

## 文件命名规范

知识元文件命名遵循以下规则（**必须严格遵守**）：

### 命名原则
英文优先、描述性、短横线分隔、目录自洽

### 各类型命名规则

```
# person（人物）：英文姓名转写（小写、短横线）
<firstname-lastname>.md
例：adam-dant.md、charles-joseph-minard.md、jacques-bertin.md

# work（作品）：作品英文名 + 年份后缀（YYYY 或 YYYY-YYYY）
<work-title-dashed>-<year>.md
例：alluvial-valley-mississippi-maps-1944.md、durer-human-proportion-1528.md
规则：所有有日期的作品必须带年份后缀；无日期的抽象作品可省略

# publication（著作）：书名/文章名（无冗余后缀）
<title-dashed>.md
例：durer-four-books-human-proportion.md、semiology-of-graphics.md
规则：目录已标识类型，文件名不得再带 -publication、-book、-article 等冗余后缀

# term（术语）：概念/术语定义
<english-term-dashed>.md
例：choropleth-map.md、information-visualization.md、data-ink-ratio.md
规则：抽象概念、通用类别名、理论标签。回答"这个术语是什么意思"。
与 procedure 的区别：term 描述"是什么"，procedure 描述"怎么做"。

# procedure（规程）：具体操作方法
<english-gerund-dashed>.md
例：choropleth-mapping.md、wood-engraving.md、transparent-paper-superimposition.md
规则：文件名优先使用动词/动作形式（mapping 非 map, engraving 非 engrave）。
包含明确操作步骤的技术方法。抽象类别名归入 term。

# event（事件）：单一历史发生项
<event-description-dashed>.md
例：1854-broad-street-cholera-outbreak.md、hull-house-mapping-project-1895.md
规则：含日期的前置；可定位到特定时间、地点、参与者。
大型历史过程/运动谱系/案例组 → topic/theme/cluster。

# institution（机构）：组织实体
<english-name-dashed>.md
例：british-library.md、metropolitan-museum-of-art.md
规则：博物馆、图书馆、档案馆、学校、报社、出版社等。区别于 place（地理坐标点）。

# polity（政治实体）：政权/国家/帝国/城邦
<english-name-dashed>.md
例：ancient-egypt.md、neo-babylonian-empire.md、china.md
规则：有领土、政权、存续期的政治实体。目录已标识类型，文件名不得再带 -polity/-state 等冗余后缀；王朝/时期名归 term，不建 polity。

# claim（断言）：不作为知识元目录
claim 存储在 quality/claim-registry.yml 索引中。
回答"A 关于 B 说了什么"。旧 claims/ 目录的条目迁移时逐条判断归属。

# place / institution（地点/机构）：英文地名
<english-place-name-dashed>.md
例：metropolitan-museum-of-art.md、london.md
规则：不得与上级地点重复（如已有 london.md，不得新建 london-city.md）
```

### 命名禁忌（必须遵守）

```
1. 禁止使用 doc-id 前缀
   ❌ 2019-rendgen-charles-joseph-minard.md
   ✅ charles-joseph-minard.md

2. 禁止在 publications 目录使用 -publication 后缀
   ❌ hooke-micrographia-publication.md
   ✅ hooke-micrographia.md

3. 禁止使用中文拼音
   ❌ zhongguo.md、RendgenSandra.md

4. 禁止使用空格（用短横线 - 代替）
   ❌ Charles Joseph Minard.md
   ✅ charles-joseph-minard.md

5. 禁止使用特殊字符（只允许 a-z、0-9、连字符 -）
   ❌ 亚伯拉罕·林肯.md、data-vis.md

6. 禁止 type 值使用复数形式
   ❌ type: persons / works / techniques
   ✅ type: person / work / procedure

7. 禁止在 works 目录的文件名中包含 -work/-product 后缀
   （目录已表明类型）

8. 禁止在 procedures 目录的文件名中包含 -procedure/-method 后缀
   （目录已表明类型；动作型名称应优先使用 gerund，如 `choropleth-mapping.md`）

9. 禁止在 places 目录的文件名中包含 -place/-location 后缀
   （目录已表明类型）
```

### 同名区分规则

当同一概念出现在多个类型目录时，按以下规则区分：

| 类型组合 | 规则 | 示例 |
|---------|------|------|
| term + procedure 同名 | 从对象本体区分：术语名保留 noun，操作过程用 action/gerund | `choropleth-map.md` (term) + `choropleth-mapping.md` (procedure) |
| term + place 同名 | place 用全地名或历史名消歧 | `paris.md` (place) |
| 同一 type 内同名 | 必须为不同实体 | `copper-engraving.md` (19c报纸) vs `copperplate-engraving.md` (早期科学) |

### 年份后缀规则（works/events）

```
强制添加年份后缀：
  ✅ minard-napoleon-march-1869.md
  ✅ nightingale-rose-diagram-1858.md
  ✅ cholera-epidemics-coverage-1849-1854.md

可省略年份（仅限无具体日期的抽象作品）：
  ✅ graphic-method.md（无具体年代）
  ✅ forma-urbis-romae.md（古代作品无确切日期）

年份格式：
  - 精确年份：-1858
  - 年代范围：-1849-1854（不超过4位数字则用连字符分隔）
  - 世纪描述：19th-century-national-statistics-movement.md（用序数词非数字）
```

## 类型总览

```
Knowledge Units（9 类）
│
├── Person             ── 可被指认为个人的行动者（设计师/学者/艺术家/工程师/哲学家）
├── Institution        ── 具有组织结构、制度目标的实体（博物馆/图书馆/学校/报社）
├── Place              ── 地理坐标点或空间位置（遗迹/机构/城市/区域）
├── Polity             ── 有领土、政权、存续期的政治实体（城邦/王国/帝国/民族国家）
├── Work               ── 可被观看/分析/复制的视觉与物质对象
├── Publication        ── 具有书目身份的文本出版物（专著/论文/宣言/报告）
├── Term               ── 稳定术语、概念名称、设计原则、分类名称
├── Procedure          ── 可被执行/复用/传授的操作性知识（工艺/方法/流程）
└── Event              ── 特定时间/地点/参与者的历史发生项

Structure Nodes（6 类）
│
├── Domain             ── 总问题域（L1）
├── Dimension          ── 分析维度（L2）
├── Theme              ── 稳定问题群（L3）
├── Civilization       ── 文明综合体（L4）
├── Culture            ── 考古学/区域文化（L5）
└── Topic              ── 可研究问题（L6）

Cluster 不属于 Structure Node；它是发现候选，可作用于任意层级。
```

### Civilization（文明，L4）

```yaml
node_type: civilization
civilization_code: <可选稳定代码>
title / name_en
parent_theme: <theme_code>
primary_domain / primary_dimension
period_active
defined_by: [city, writing, state, social_stratification, complex_economy, monumental_works]
located_in: places/<place>.md
predecessor / successor: civilizations/<...>.md
sources / confidence / consensus
```

文明是大型、跨区域、长时段的“制度—城市—文字—国家”综合体；可以包含多个文化、政体和朝代。王朝本身归 `term`，不建 `civilization`。

### Culture（文化，L5）

```yaml
node_type: culture
culture_code: <可选稳定代码>
title / name_en
parent_civilization: civilizations/<...>.md   # 优先
parent_theme: <theme_code>                    # 无文明归属时的回退
primary_domain / primary_dimension
period_active
culture_type: archaeological | regional | ethnic
defined_by: [pottery, burial, tools, architecture, motifs]
located_in: places/<place>.md
overlaps_with_polities: [polities/<...>.md]
predecessor / successor: cultures/<...>.md
sources / confidence / consensus
```

文化是区域/遗址群尺度的“共同物质遗存组合”；可以跨政体，不等于国家或文明。文明可以包含文化，文化不能自动升级为文明。

### 废弃类型映射

以下旧类型已完成迁移，不再作为当前 Knowledge Unit 类型：

| 旧 type | 新 type | 迁移日期 |
|---------|---------|---------|
| `concept` | `term` 或 `claim` | 2026-05-08 |
| `technique` | `procedure` 或 `term` | 2026-05-08 |
| `case` | `event` 或 `topic`/`theme`；Cluster 仅作 discovery candidate | 2026-05-08 |
| `idea` | `claim` 或 `term` | 2026-05-08 |

完整映射记录见 `06-runtime/governance/taxonomy-migration-map.json`。

---

## Person（人物）

```yaml
sub_type: designer | architect | artist | inventor | entrepreneur | politician | official | theorist | critic | educator | craftsman | scholar | engineer | philosopher | explorer | military | photographer | publisher | other
name_en: <标准英文名>
birth_death: <生卒年>
nationality: <国籍/文化背景>
period: <所属历史时期>
domain: [<专业领域>]
major_contributions:
  - <主要贡献1>
  - <主要贡献2>
key_works: [<代表作品链接>]
key_publications: [<代表著作链接>]
influences: [<影响了谁>]
influenced_by: [<受谁影响>]
```

---

## Institution（机构）

```yaml
sub_type: company | school | university | association | party | museum | library | archive | publisher | government_body | research_body | armed_forces | guild | union | workshop_studio | media_outlet | foundation | international_body | exhibition_organizer | type_foundry | department_store | design_school | design_firm | design_department | manufacturer | railway_company | religious_order | advertising_agency | political_alliance | cooperative | artist_group | other
name_en: <标准英文名>
name_original: <原语言名>
language_original: <ISO 639-1>
name_zh: <中文名>
location: <国家/城市>
period_active: <存续时期>
associated_persons: []
associated_works: []
associated_publications: []
```

---

## Term（术语）

```yaml
sub_type: concept | design_movement | style | school_of_thought | ideology | principle | material | ethnic_group | role | species | script | vessel_type | tool_type | vehicle_type | ship_type | seal_type | poster_type | garment_type | symbol_type | technology | period | dynasty | policy | campaign | brand | unit | profession | other
name_en: <标准英文名>
term_original: <原文术语>
language_original: <ISO 639-1>
name_zh: <中文学术译名>
translation_status: original | source_established | provisional | disputed | machine_suggested
proposed_by:
  - ../units/persons/<person-id>.md
definition: >
  <核心定义（可多行）>
domain: [<适用领域>]
related_terms: [<相关术语>]
```

---

## Procedure（规程）

```yaml
sub_type: craft | manufacturing | construction | printing | production_system | graphic_technique | management_method | design_method | design_process | agricultural | administrative | military | analytical_method | workflow | other
name_en: <英文名（优先使用 gerund 形式）>
period_developed: <发展时期>
developed_by: [<发明者>]
materials_used: [<所需材料/工具>]
process_steps:
  - step: 1
    description: <步骤描述>
    tools: [<所需工具>]
significance: <技术意义>
predecessor_procedures: [<前身工艺>]
successor_procedures: [<后续/替代工艺>]
```

---

## Event（事件）

```yaml
sub_type: war | battle | revolution | uprising | coup | exhibition | conference | treaty_signing | founding | dissolution | crisis | strike | campaign | discovery | publication_event | policy_launch | premiere | annexation | conquest | bombardment | migration | patent | trial | speech | surrender | invasion | declaration_of_war | evacuation | first_use | first_flight | other
# 注：旧值 `movement` 已废弃；运动本体归 term.design_movement，event 只收有单次节点的运动事件（campaign）。
name_en: <标准英文名>
date_range: <时间范围或精确日期>
location:
  - <地点描述>
key_participants:
  - ../units/persons/<person-id>.md
cause: >
  <起因/背景（可多行）>
process: >
  <过程要点（可多行）>
outcome: >
  <结果/影响（可多行）>
```

---

## 作品（Work）

> 注意：works 的 `## 核心内容` **不使用 yaml code block**，而是用**粗体键值对列表**：

```yaml
sub_type: architecture | building_complex | interior | furniture | product | product_line | appliance | graphic | poster | periodical_issue | book_cover | typography | typeface | logo | packaging | textile | fashion | jewelry | ceramic | glass | metalwork | vessel | tool | machine | vehicle | aircraft | ship | weapon | monument | image | exhibition_design | model | instrument | film | carrier | infrastructure | other
```

```markdown
## 核心内容

- **name_en**: <英文名>
- **creator**: [<创作者链接>]
- **date**: <年代/时期>
- **material_medium**: <材料/媒介>
- **dimensions**: <尺寸（如适用）>
- **current_location**: <现存位置>
- **cultural_context**: <文化背景>
- **academic_significance**:
  - <学术意义要点1>
  - <学术意义要点2>
- **design_analysis**: <设计分析要点>
```

---

## 著作（Publication）

```yaml
sub_type: monograph | article | journal | periodical | newspaper | manifesto | catalogue | exhibition_catalogue | trade_catalogue | textbook | technical_manual | legal_text | treaty | constitution | standard | plan | report | inscription | religious_text | reference_work | pamphlet | edited_volume | other
name_en: <标准英文书名/文章名>
author:
  - ../units/persons/<author-id>.md
year: <出版年>
publisher: <出版机构>
language: <原始语言>
doi: <DOI（如有）>
isbn: <ISBN（书籍）>
journal: <期刊名（论文）>
volume_issue: <卷期>
pages: <页码>
core_arguments:
  - <核心论点1>
  - <核心论点2>
methodology: <研究方法>
key_concepts_introduced:
  - <本著作首次提出/定义的概念>
impact: >
  <学界影响（可多行）>
citation_count: <引用数（来自 Google Scholar）>
related_ku:
  - ../units/<type>/<name>.md
apa_citation: >
  <完整 APA 7th 格式引用字符串>
chicago_citation: >
  <完整 Chicago 17th 格式引用字符串>
```

---

## 地点（Place）

```yaml
sub_type: region | country | city | site | archaeological_site | river | island | mountain | district | settlement | colony | concession | treaty_port | other
# 注：旧值 `design_institution`、`museum`、`school` 不是 place 子类，分别归 institution；`political_entity` 归 polity。
name_en: <标准英文名>
location_coords: <地理位置（国家/地区）>
period_active: <活跃/存续时期>
associated_persons: []
associated_cases: []
academic_significance: >
  <学术意义（可多行）>
```

> 注意：places 的 yaml block **内仍保留 sources 字段**（因为 places 通常没有独立的引用文献）。

---

## Polity（政治实体）

```yaml
sub_type: city_state | kingdom | empire | republic | nation_state | colonial_territory | occupied_territory | puppet_state | federation | dominion | caliphate | princely_state | regime | other
name_en: <标准英文政权名>
name_zh: <中文名>
name_original: <原语言名>
polity_type: <与 sub_type 对应的政体形式>
period_active: <存续时期>
capital:
  - ../units/places/<place-id>.md
territory:
  - ../units/places/<place-id>.md
government_form: <君主制/共和制/帝国/城邦等>
sovereignty: <独立/附庸/殖民地/争议>
ruling_house:
  - ../units/persons/<person-id>.md
predecessor:
  - ../units/polities/<polity-id>.md
successor:
  - ../units/polities/<polity-id>.md
related_peoples:
  - ../units/terms/<term-id>.md
related_places:
  - ../units/places/<place-id>.md
related_events:
  - ../units/events/<event-id>.md
```

边界：

- 只收有领土、政权、存续期的政治实体；纯地理归 `place`，纯组织归 `institution`。
- 王朝/时期归 `term`，不建 `polity`；若某王朝本身是独立政权且成为分析单位，另建名称不同的 `polity`，用 `predecessor_of` / `successor_of` 关联。
- 同一实体不重复建 `place`：政权的领土、首都通过字段和 relation 指向 `place`。
- 现代国家边界不得自动回溯为古代政体边界；在 `period_active` 和 `sovereignty` 中写明范围与不确定性。
- 初始状态不得直接写 `confirmed` 或 `externally_verified`；按 `state-honesty.md` 保留 `source_backed` / `tentative`。

---

## v7.0 边界提升类（8 类）

> v7.0 保留 9 个基础类 + 8 个语义独立的边界提升类，合计 17 类，与旧 9 类存在语义重叠。完整定义、sub_type 与迁移映射以 `01-domain/taxonomy-registry.md` v7.0 为准。本轮不迁移现有 KU。

| type | 中文 | 字段提示 | 与旧类关系 |
|---|---|---|---|
| `carrier` | 载体 | `carrier_type`、`material`、`inscribed_text`、`collection` | promoted_from work.carrier |
| `device` | 装置 | `device_type`、`inventor`、`year`、`power_source` | promoted_from work.tool/machine |
| `period` | 时期 | `period_type`、`start_year`、`end_year`、`region` | promoted_from term.period |
| `movement` | 运动/风格/学派 | `movement_type`、`period_active`、`key_persons`、`key_works` | promoted_from term.design_movement/style/school_of_thought |
| `genre` | 体裁 | `genre_type`、`medium`、`typical_length`、`examples` | promoted_from publication 体裁维度 |
| `symbol` | 符号/品牌 | `symbol_type`、`creator`、`year`、`owner` | promoted_from term.symbol_type/brand、work.logo |
| `series` | 系列 | `series_type`、`start_year`、`end_year`、`organizer` | promoted_from event.exhibition/term.series |
| `infrastructure` | 基础设施 | `infrastructure_type`、`route`、`year`、`operator` | promoted_from work.infrastructure/interior/film |

v6.0 的其余 9 个候选类（`type_name`、`architecture`、`knowledge_system`、`social_group`、`political_entity`、`organization`、`regime`、`assertion`、`civilization_entity`）降回 sub_type/旧 type，不再作为 KU `type`。

---

## 通用规则

1. **`## 核心内容` 中的 yaml block 不包含 sources 字段**（sources 在 frontmatter 的 `sources:` 字段中声明）
2. **yaml block 中的链接路径**使用相对路径，如 `../units/persons/adam-dant.md`
3. **`evidence_ref.source_file` 字段**（推荐）：记录 `02-sources/<doc-id>/...` 下真实存在的来源文件；不得假定固定 `original.md` 路径
4. **多行文本**在 yaml 中使用 `>` 或 `|` 折叠标量
5. **列表项**在 yaml 中使用 `-` 前缀
6. **validation 状态**：对于无 Wikipedia 页面的主题，使用 `[UNVERIFIED (no wiki page)]`
