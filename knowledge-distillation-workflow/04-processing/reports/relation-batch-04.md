# Relation Batch R4：D8 新增 KU 扩展关系

> 日期：2026-11-28
> 范围：D8 两本新书现存 3,435 个 KU
> 工作包：`06-runtime/checkpoints/relation-batch-04/`

## 一、新增规则

在 R3 的“著/编/设计/提出”之外，补充：

- `任教/任职/执教 X` → person `associated_institution`
- `受 X 影响` → `influenced_by`
- `影响 X` → `influenced`
- `X 出版社/出版` → publication `published_by`
- `X 举行/召开/举办` → event `occurred_at`
- `属于/代表 X` → work `instantiates`
- `位于/收藏于 X` → `located_at`

## 二、候选与批准

| 项目 | 数量 |
|---|---:|
| 原始候选 | 40 |
| 批准写回 | 10 |
| 剔除误配 | 30 |
| 写回边（含 inverse） | 19 |

批准明细：

- `published_by`：6
- `influenced_by`：2（Andre Lhote → Cubism / Fauvism）
- `influenced`：1（Violet-le-Duc → Antoni Gaudí）
- `associated_institution`：1（Edward Johnston → Royal College of Art）

剔除原因：

- 姓氏只匹配到“飞利浦/格罗/莫里斯/里卡德”等错误人物
- “影响阿根廷招贴”匹配到 place 阿根廷，实际目标是海报
- “影响设计政策”目标为泛概念，不足以建正式关系

## 三、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 10,081 | 10,081 |
| relation-index 总边 | 18,934 | **18,953** |
| explicit 边 | 1,814 | **1,833** |
| 孤立单元 | 1,738 | **1,735** |

## 四、验证

- `audit_relation_consistency.py`：broken 0、invalid 0、missing inverse 0、weak 0
- `audit_repo.py --strict`：0
- `pre_commit_check.py`：0
- 每条边均带 `evidence` 原句与 `evidence_ref`

## 五、说明

D8 剩余 3,000+ 个空关系 KU 中，多数只有“英国设计师”“美国设计学院”这类身份描述，没有第二个可引用对象；按治理规则不能靠同源、同章、共享 tag 或层级共成员硬连。后续应通过：

- 补原文对应段落，提取明确“X 任职于 Y / X 属于 Y / X 引用 Y”句
- 引入权威记录（Wikidata/LCNAF）补机构、地点、作者关系
- 人工复核高价值人物/机构/作品

而不是继续放宽规则。

## 六、文件

- 生成器：`05-scripts/plan_new_unit_relations.py`
- 写回：`05-scripts/apply_relation_candidates.py`
- 候选：`06-runtime/checkpoints/relation-batch-04/candidates.jsonl`
- 批准：`06-runtime/checkpoints/relation-batch-04/approved.jsonl`
