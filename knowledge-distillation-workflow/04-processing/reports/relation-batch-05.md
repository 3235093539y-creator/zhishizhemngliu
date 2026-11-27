# Relation Batch R5：来源段落补证

> 日期：2026-11-28
> 范围：D8 两本新书的来源段落
> 工作包：`06-runtime/checkpoints/relation-batch-05/`

## 一、方法

R4 已把描述中能提取的“著/编/设计/提出/任教/影响/出版社”等线索跑完。本轮改为读 **来源原文段落**：

- 按每条 KU 的 `sources[].evidence_ref.source_file` 与 `location` 行号，取该行前后 2 行。
- 分句后只匹配带捕获组的明确句式：
  - `X 在 Y 举行/召开/举办` → `occurred_at`
  - `Y 出版社/出版 X` → `published_by`
  - `X 位于/收藏于 Y` → `located_at`
  - `X 属于/代表/典型 Y` → `instantiates`
  - `X 任教于/任职于 Y` → `associated_institution`
- 目标名必须出现在捕获片段内，且命中唯一 KU。

## 二、复核

初筛 174 条，逐条对照引文与 source/target 后：

| 结果 | 数量 |
|---|---:|
| 通过 | **38** |
| 拒绝 | 136 |

通过类型：

| 关系 | 通过 |
|---|---:|
| `located_at` | 13 |
| `occurred_at` | 12 |
| `published_by` | 9 |
| `instantiates` | 3 |
| `associated_institution` | 1 |

写回边：**75**（38 对 + 37 inverse；`associated_institution` 非对称）。

## 三、典型拒绝

- 引文主语是相邻段落的其他实体：BBC → 莱塞斯特广场、红色椅子 → 乌特列芝、蓬皮杜中心 → 圣路易
- target 只是并列列举或泛称：摄影专著 → 商务印书馆/世界书局
- KU 与引文作品错配：《经济白皮书》 vs 引文《设计》
- 关系方向错误：事务所 → 其所设计建筑所在地
- 泛化风格句：未点名具体作品，不能建 `instantiates`

## 四、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 10,081 | 10,081 |
| relation-index 总边 | 18,953 | **19,028** |
| explicit 边 | 1,833 | **1,908** |
| 孤立单元 | 1,735 | **1,723** |

## 五、验证

- `audit_relation_consistency.py`：broken 0、invalid 0、missing inverse 0、weak 0
- `audit_repo.py --strict`：0
- `pre_commit_check.py`：0
- 每条边均带来源原句与 `evidence_ref`

## 六、权威记录

尝试调用 Wikidata API 时连接超时（10s），本轮**未使用 Wikidata/LCNAF**；只用本地原文段落。后续网络可用时，可对 person/institution/publication 分批拉取：

- Wikidata：P108 employer、P69 educated at、P19/P20 出生/死亡地、P50/P170 作者/创作者、P276 地点、P361 所属
- LCNAF：姓名/机构规范形式与关联地点

## 七、附带发现（已合并）

复核中发现两组疑似重复 KU，已合并：

- `munich-olympics` ← `2002-wang-shouzhi-history-of-modern-design-event-2564`（1972 慕尼黑奥运会）
- `utrecht` ← `utrecht-2`（乌特列支）

KU 总数：10,081 → **10,079**；引用已重定向，重复关系已去重。

## 八、文件

- 生成器：`05-scripts/plan_source_relations.py`
- 候选：`relation-batch-05/candidates.jsonl`（174）
- 复核：`relation-batch-05/reviewed.jsonl`（38）
- 复核摘要：`relation-batch-05/review-summary.md`
