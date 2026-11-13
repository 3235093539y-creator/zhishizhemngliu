# hierarchy 字段规范 v3.0

## 一、七级主干

```text
Domain -> Dimension -> Theme -> Civilization -> Culture -> Topic -> KU
```

- **Domain（L1）** 是总问题域，可以随证据增长新增、拆分或合并。
- **Dimension（L2）** 是 Domain 内的分析轴。
- **Theme（L3）** 是稳定问题群；A.1/B.2 等历史稳定代码迁移到本层。
- **Civilization（L4）** 是大型、跨区域、长时段的文明综合体；以城市、文字、国家/政体、社会分层、复杂经济、大型公共工程为标志。
- **Culture（L5）** 是区域/遗址群尺度、较短时段的考古学文化或区域文化；以共同物质遗存组合为标志。
- **Topic（L6）** 是可研究、可回答的具体问题，必须 materialize 为 `structure/topics/*.md`。
- **KU（L7）** 是原子知识材料；同一 KU 可用不同 role 支持多个 Topic。

Cluster 不属于主干。它是可作用于任意层级的 discovery candidate，不写入 `03-knowledge/structure/`。

> 文明与文化是结构节点，不是 KU。文明可以包含文化；文化不能自动升级为文明。

## 二、KU 顶层字段

```yaml
primary_domain: information-visualization-history-and-theory
secondary_domains: []
primary_dimension: B
secondary_dimensions: []
primary_theme: B.7
secondary_themes: []
primary_civilization: civilizations/ancient-egypt.md   # 可选
primary_culture: cultures/yangshao-culture.md           # 可选
role_in_theme: representative_work
topic_memberships:
  - topic: topics/brinton-design-standards-1914.md
    role: representative_work
    primary: true
    scope_note: "该作品用于检验图形设计标准如何形成。"
hierarchy_scope_note: "B.7 提供主导航；该 KU 仍可在其他 Topic 中承担不同角色。"
```

以上字段必须位于 frontmatter 顶层。`topic_memberships` 是多对多关系，不得压缩为一个排他性的 `parent_topic`。

`primary_civilization` 与 `primary_culture` 是导航字段，不替代 `topic_memberships`；KU 仍必须至少有一个 `topic` membership。

## 三、结构节点字段

### Theme（L3）

```yaml
node_type: theme
theme_code: B.7
primary_domain: information-visualization-history-and-theory
primary_dimension: B
```

### Civilization（L4）

```yaml
node_type: civilization
civilization_code: CIV-EGYPT          # 可选稳定代码
title: 古埃及文明（Ancient Egypt）
name_en: Ancient Egypt
parent_theme: B.7
primary_domain: information-visualization-history-and-theory
primary_dimension: B
period_active: "c. 3100 BCE - 30 BCE"
defined_by:
  - city
  - writing
  - state
  - social_stratification
  - complex_economy
  - monumental_works
located_in: places/nile-valley.md
predecessor: []
successor: []
sources: []
confidence: medium
consensus: tentative
```

### Culture（L5）

```yaml
node_type: culture
culture_code: CUL-YANGSHAO           # 可选稳定代码
title: 仰韶文化（Yangshao Culture）
name_en: Yangshao Culture
parent_civilization: civilizations/chinese-civilization.md   # 优先
parent_theme: B.7                                            # 无文明归属时的回退
primary_domain: information-visualization-history-and-theory
primary_dimension: B
period_active: "c. 5200 - 3000 BCE"
culture_type: archaeological
defined_by:
  - pottery
  - burial
  - tools
  - architecture
  - motifs
located_in: places/yellow-river-basin.md
overlaps_with_polities: []
predecessor: []
successor: []
sources: []
confidence: medium
consensus: tentative
```

### Topic（L6）

```yaml
node_type: topic
primary_domain: information-visualization-history-and-theory
primary_dimension: B
parent_culture: cultures/yangshao-culture.md   # 优先
parent_theme: B.7                              # 无文化归属时的回退
secondary_themes: []
```

规则：

- `parent_culture` 存在时，Topic 的主干归属以文化为准；`parent_theme` 只能作为兼容/辅助字段，且必须与文化所属 Theme 一致。
- `parent_culture` 不存在时，`parent_theme` 必须存在；这类 Topic 用于跨文化的方法、理论或比较问题。
- 不允许两个字段都为空。

## 四、字段语义

| 字段 | 类型 | 说明 |
|---|---|---|
| `primary_domain` | string | 主导航 Domain slug |
| `secondary_domains` | list | 跨 Domain 辅助归属 |
| `primary_dimension` | string | 主导航 Dimension code |
| `secondary_dimensions` | list | 其他分析维度 |
| `primary_theme` | string | L3 Theme code，例如 `B.7` |
| `secondary_themes` | list | 其他 Theme code |
| `primary_civilization` | string | L4 Civilization 路径；可选 |
| `primary_culture` | string | L5 Culture 路径；可选 |
| `role_in_theme` | enum | KU 在主 Theme 中的宽层角色；历史 `role_in_parent` 迁移到此字段 |
| `topic_memberships` | list<object> | KU 支持的一个或多个 materialized Topic 及逐项 role |
| `hierarchy_scope_note` | string | 主导航选择、跨层边界和未解决项 |

## 五、role 受控词表

`role_in_theme` 与每个 `topic_memberships[].role` 共用以下词表：

| 值 | 含义 |
|---|---|
| `term_anchor` | 核心术语 |
| `representative_work` | 代表作品 |
| `key_person` | 关键人物 |
| `key_institution` | 关键机构 |
| `geographical_context` | 地理上下文 |
| `civilization_context` | 文明上下文 |
| `culture_context` | 文化上下文 |
| `source_publication` | 来源出版物 |
| `key_work` | 关键作品 |
| `key_publication` | 关键出版物 |
| `procedure` | 操作规程 |
| `evidence_event` | 证据事件 |
| `historical_context` | 历史上下文 |
| `counterexample` | 反例 |
| `boundary_case` | 边界案例 |
| `supporting_source` | 支撑来源 |
| `contested_claim` | 争议断言的载体 |

## 六、完整性与迁移

- KU 的完整主干挂载至少要求 `primary_domain`、`primary_dimension`、`primary_theme` 与一个同时含 `topic`、`role` 的 membership。
- `primary_civilization` 与 `primary_culture` 是条件字段：KU 明确属于某文明/文化时填写；不属于时留空，不得用空占位制造完整。
- Civilization 必须有 `parent_theme`；Culture 必须有 `parent_civilization` 或 `parent_theme` 之一；Topic 必须有 `parent_culture` 或 `parent_theme` 之一。
- `primary_theme` 只证明 KU 已映射到问题群，不证明 Topic 语义审查完成。
- 旧 `primary_topic: A.1/B.2` 机械迁移为 `primary_theme`；旧 `role_in_parent` 迁移为 `role_in_theme`。
- 旧 `parent_theme`、`parent_cluster` 空字段停止使用；不得从旧空字段推断任何归属。
- 历史 KU 的 Topic membership 必须逐对象语义审查，不得按 tag、Cluster、文件名或共现自动回填。
- Topic、Theme、Civilization、Culture 或 KU 名称相同且边界相同视为重复，必须合并或记录明确的上位/下位差异。
- 文明/文化的层级归属使用 `parent_*` 字段；`part_of`、`located_at`、`overlaps_with` 只表达跨切面关系，不替代主干字段。
