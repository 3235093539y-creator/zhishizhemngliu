# Relation Batch R10：D11 新增 KU 关系建立

> 日期：2026-12-03
> 范围：Batch D11 四篇包豪斯相关文献
> 工作包：`06-runtime/checkpoints/relation-batch-10/`

## 一、候选与复核

| 项目 | 数量 |
|---|---:|
| 扫描 D11 KU | 1,190 |
| 描述候选 | 33 |
| 来源段落候选 | 8 |
| 复核通过 | **27** |
| 拒绝 | 14 |
| 写回边（含 inverse） | **51** |

通过类型：

| 关系 | 通过 |
|---|---:|
| `authored_by` | 15 |
| `created_by` | 6 |
| `published_by` | 4 |
| `associated_institution` | 1 |
| `located_at` | 1 |

其中《世界美术》→美术研究杂志社 由描述与来源各命中一次，写回时去重为 1 对。

## 二、典型拒绝

- 姓氏前缀误配：“格罗皮乌斯/格罗佩斯”被截为“格罗”误配 John S. Gero
- 同名/异人：page-layout → Lucia Moholy（图注作者为 László Moholy-Nagy）；Design for a Program → Sarah Worthington King Peter
- 引文主语错位：Bauhaus → Copenhagen，主语实为 Den Permanente 协会
- 出版者与编制者混淆：香港博物馆仅“编制”，出版者为香港市政局
- 共用无关证据：多本出版物共用同一句《世界美术》，其中 097 实由上海人民美术出版社出版

## 三、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 13,847 | 13,847 |
| relation-index 总边 | 30,988 | **31,039** |
| explicit 边 | 2,240 | **2,291** |
| 孤立单元 | 0 | **0** |

## 四、验证

- `audit_relation_consistency`：broken 0、invalid 0、missing inverse 0、weak 0；孤立 0
- `audit_repo --strict`：0
- `pre_commit_check`：0
- 每条边均带原句与 `evidence_ref`

## 五、文件

- 生成器：`05-scripts/plan_new_unit_relations.py`、`plan_source_relations.py`
- 候选：`relation-batch-10/desc/candidates.jsonl`、`source/candidates.jsonl`
- 复核：`relation-batch-10/reviewed.jsonl`、`review-summary.md`
