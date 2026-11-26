# Relation Batch R2：新增知识元关系建立

> 日期：2026-11-26
> 范围：Batch D6/D7 新增 KU（1,156 个落盘文件）
> 工作包：`06-runtime/checkpoints/relation-batch-02/`
> 候选：`candidates.jsonl`；批准：`approved.jsonl`

## 一、方法

只从新 KU 的 `## 描述` 中提取**明确的作者/设计者/提出者**表述：

- 出版物 `X 著 / X 编 / X 专著` → `authored_by`
- 作品 `X 设计 / 由 X 设计` → `created_by`
- 术语 `X 提出` → `introduced_by`
- 事件 `于 X 举行` → `occurred_at`

名称必须命中唯一 KU；不做同源、同章、同 tag、层级共成员或纯共现推断。每条候选保留描述原句与来源 `evidence_ref`。

## 二、候选与批准

| 项目 | 数量 |
|---|---:|
| 新 KU | 1,156 |
| 原始候选 | 63 |
| 批准写回 | 53 |
| 人工剔除 | 10 |
| 写回边（含 inverse） | 106 |

剔除的 10 条为同名/姓氏误配，例如：

- `anti-aesthetic` → `johann-fust`（Hal Foster 误配 Johann Fust）
- `big-ben-alarm-clock` → `lucien-henry`（Henry Dreyfuss 误配 Lucien Henry）
- `engineering-design-methods` → `joseph-ross`（Nigel Cross 误配 Joseph Ross）
- `graphic-design-theory` → `william-armstrong`（Helen Armstrong 误配 William Armstrong）
- `state-of-design-history-as-a-discipline` → `herbert-read` / `s-a`
- `form` → `geoffroy-tory`

## 三、关系分布

| 关系 | 边数 |
|---|---:|
| `authored_by` / `author_of` | 45 / 45 |
| `created_by` / `creator_of` | 4 / 4 |
| `introduced_by` / `introducer_of` | 3 / 3 |
| `occurred_at` / `scene_of` | 1 / 1 |

- **新–新**：48 对
- **新–旧**：5 对（Penny Sparke、Buckminster Fuller、Ray Eames、Nikolaus Pevsner）
- 触及新 KU：92 个
- 触及旧 KU：4 个

## 四、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 7,309 | 7,309 |
| relation-index 总边 | 14,279 | **14,385** |
| explicit 边 | 1,344 | **1,450** |
| 孤立单元 | 1,238 | **1,194** |

## 五、验证

- `audit_relation_consistency.py`：broken target 0、invalid type 0、missing inverse 0、weak evidence 0、unbaselined generic 0；exit 0
- `audit_repo.py --strict`：0
- `pre_commit_check.py`：规则漂移 0、字段契约错误 0
- 每条写回边均带 `evidence` 原句与 `evidence_ref`；inverse 成对写入
- 未使用 `related_to` 或任何 legacy generic 类型

## 六、剩余

- 仍有 1,194 个孤立单元，主要是旧批次 publication、以及新批次中作者不在库内的出版物。
- 1,155 个新 KU 仍无 frontmatter `relations`；本轮只覆盖有明确作者/设计者表述的 92 个。
- 下一批可做：
  - 新 KU 与旧 KU 的 `cites` / `part_of` / `translation_of`（需正文明确引用）
  - 人物–机构 `associated_institution`（需正文明确任职）
  - 作品–运动 `instantiates`（需正文明确归属）

## 七、文件

- 生成器：`05-scripts/plan_new_unit_relations.py`
- 写回器：`05-scripts/apply_relation_candidates.py`
- 候选摘要：`06-runtime/checkpoints/relation-batch-02/summary.md`
- 关系索引：`03-knowledge/quality/relation-index.yml`
