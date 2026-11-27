# Relation Batch R3：D8 新增 KU 关系建立

> 日期：2026-11-27
> 范围：Batch D8 两本新书生成的 KU（王受之、祝帅）
> 工作包：`06-runtime/checkpoints/relation-batch-03/`

## 一、方法

只从新 KU 的 `## 描述` 中提取明确的作者/设计者/提出者/地点表述：

- 出版物 `X 著 / X 编 / X 专著` → `authored_by`
- 作品 `X 设计 / 由 X 设计` → `created_by`
- 术语 `X 提出` → `introduced_by`
- 事件 `于 X 举行` → `occurred_at`

不做同源、同章、同 tag、层级共成员或纯共现推断；每条候选保留描述原句与 `evidence_ref`。

## 二、候选与批准

| 项目 | 数量 |
|---|---:|
| D8 来源 KU | 3,448（清理后仍存在） |
| 原始候选 | 195 |
| 批准写回 | 182 |
| 剔除误配 | 13 |
| 写回边（含 inverse） | 364 |

剔除的 13 条为姓氏/同名误配或目标不在库，例如：

- Lévi-Strauss 误配 `sarah-west`
- Henry Dreyfuss 误配 `larry-leifer`
- Le Corbusier 误配 `tomasso-bussi`
- William Morris 误配 `camilo-mori` / `elizabeth-reese` / `henry-clay`
- Gropius 误配 `john-s-gero`（部分已重定向到 `walter-gropius`）
- Philip Johnson 误配 `gerald-philips`（部分已重定向到 `philip-johnson`）

其余明显误配在写回前重定向到正确 slug 或剔除。

## 三、关系分布

| 关系 | 边数 |
|---|---:|
| `created_by` / `creator_of` | 113 / 113 |
| `authored_by` / `author_of` | 65 / 65 |
| `introduced_by` / `introducer_of` | 2 / 2 |
| `occurred_at` / `scene_of` | 2 / 2 |

- **新–新**：173 对
- **新–旧**：9 对
- 触及目标 KU：128 个

## 四、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 10,470 | 10,470 |
| relation-index 总边 | 19,348 | **19,712** |
| explicit 边 | 1,450 | **1,814** |
| 孤立单元 | 1,903 | **1,738** |

## 五、验证

- `audit_relation_consistency.py`：broken 0、invalid 0、missing inverse 0、weak 0、unbaselined generic 0
- `audit_repo.py --strict`：0
- `pre_commit_check.py`：0
- 每条写回边均带 `evidence` 原句与 `evidence_ref`；inverse 成对写入

## 六、剩余

- 仍有 1,738 个孤立单元，主要为旧批次出版物与 D8 中作者不在库的对象。
- 156→122 组跨类型同名未处理；多为公司/车型、机构/事件等同名异指。
- 下一批可做 `cites` / `part_of` / `translation_of` / `associated_institution` 等需正文明确证据的关系。

## 七、文件

- 候选生成：`05-scripts/plan_new_unit_relations.py --new-yaml ...`
- 写回：`05-scripts/apply_relation_candidates.py`
- 候选：`06-runtime/checkpoints/relation-batch-03/candidates.jsonl`
- 批准：`06-runtime/checkpoints/relation-batch-03/approved.jsonl`
- 索引：`03-knowledge/quality/relation-index.yml`
