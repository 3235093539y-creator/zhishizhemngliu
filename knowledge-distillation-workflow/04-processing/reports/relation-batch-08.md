# Relation Batch R8：D10 新增 KU 关系建立

> 日期：2026-11-30
> 范围：Batch D10 六篇台湾设计史/设计研究文献
> 工作包：`06-runtime/checkpoints/relation-batch-08/`

## 一、候选与复核

| 项目 | 数量 |
|---|---:|
| 扫描 D10 KU | 1,442 |
| 描述候选 | 47 |
| 来源段落候选 | 12 |
| 复核通过 | **42** |
| 拒绝 | 17 |
| 写回边（含 inverse） | **84** |

通过类型：

| 关系 | 通过 |
|---|---:|
| `authored_by` | 26 |
| `created_by` | 9 |
| `introduced_by` | 5 |
| `published_by` | 2 |

## 二、典型拒绝

- 姓名/身份误配：《人-机工程学》→ P H 莱文；Design History → Sarah Allan；Man-Made Futures → T. S. Eliot；New Design Source Book → Penny Sparke
- 引文主语是相邻实体：Bauhaus/Deutscher Werkbund → Copenhagen；BBC → Leicester/Richmond/Perivale；Design Issues → 出版机构
- target 仅是书中所涉对象：The University Is Now on Air → Josep Renau（作者为 Joaquim Moreno）

## 三、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 12,820 | 12,820 |
| relation-index 总边 | 28,842 | **28,926** |
| explicit 边 | 2,153 | **2,237** |
| 孤立单元 | 0 | **0** |

## 四、验证

- `audit_relation_consistency`：broken 0、invalid 0、missing inverse 0、weak 0；孤立 0
- `audit_repo --strict`：0
- `pre_commit_check`：0
- 每条边均带原句与 `evidence_ref`

## 五、说明

D10 六篇以台湾设计史/设计研究论述为主，明确“X 著 / X 设计 / Y 出版社出版 X”的句子不多；59 条候选中 42 条通过，其余多为姓氏误配或引文主语错位。

## 六、文件

- 生成器：`05-scripts/plan_new_unit_relations.py`、`plan_source_relations.py`
- 候选：`relation-batch-08/desc/candidates.jsonl`、`source/candidates.jsonl`
- 复核：`relation-batch-08/reviewed.jsonl`、`review-summary.md`
