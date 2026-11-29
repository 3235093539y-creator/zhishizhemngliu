# Relation Batch R6：D9 新增 KU 关系建立

> 日期：2026-11-29
> 范围：Batch D9《外国设计艺术经典论著选读》新增 KU
> 工作包：`06-runtime/checkpoints/relation-batch-06/`

## 一、方法

从 D9 两卷 KU 的 `## 描述` 中提取明确线索：

- `X 著 / 编` → `authored_by`
- `X 设计` → `created_by`
- `X 提出` → `introduced_by`
- `X 出版社 / 出版` → `published_by`
- `X 在 Y 举行` → `occurred_at`
- `影响` → `influenced`

每条候选回到 `02-sources/` 原句复核，不依赖生成描述。

## 二、候选与批准

| 项目 | 数量 |
|---|---:|
| 原始候选 | 141 |
| 复核通过 | **102** |
| 拒绝 | 39 |
| 写回边（含 inverse） | **204** |

通过类型：

| 关系 | 通过 |
|---|---:|
| `authored_by` | 79 |
| `created_by` | 13 |
| `influenced` | 4 |
| `introduced_by` | 4 |
| `published_by` | 1 |
| `occurred_at` | 1 |

## 三、典型拒绝

- 同姓/近名误配 34 条：莫里斯 → Camilo Mori / Elizabeth Reese；乌尔姆设计 → Edward Uhl；Packard → Rozsika Paker；Boffrand → Paul Rand；Le Corbusier → Tomasso Bussi；Sottsass → Alek Sass
- 关系角色不成立 5 条：仅“编委会成员”非任编；Grcic 只是称赞托内椅；卡莱尔影响的是拉斯金而非《艺术与手工艺》出版物

## 四、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 11,696 | 11,696 |
| relation-index 总边 | 21,584 | **21,788** |
| explicit 边 | 1,905 | **2,109** |
| 孤立单元 | 2,084 | **1,994** |

## 五、验证

- `audit_relation_consistency`：broken 0、invalid 0、missing inverse 0、weak 0
- `audit_repo --strict`：0
- `pre_commit_check`：0
- 每条边均带 `evidence` 原句与 `evidence_ref`

## 六、剩余

- 仍有 1,994 个孤立单元，主要为新书人物/机构/术语。
- D9 其余 KU 的描述多为身份/观点，缺少可引用第二对象；不硬连。
- 下一步可对 D9 做来源段落关系提取（同 R5 方法）。

## 七、文件

- 生成器：`05-scripts/plan_new_unit_relations.py`
- 写回：`05-scripts/apply_relation_candidates.py`
- 候选：`relation-batch-06/candidates.jsonl`
- 复核：`relation-batch-06/reviewed.jsonl`、`review-summary.md`
