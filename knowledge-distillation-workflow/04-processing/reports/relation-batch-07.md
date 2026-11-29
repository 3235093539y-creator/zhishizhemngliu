# Relation Batch R7：D9 来源段落补关系

> 日期：2026-11-29
> 方法：同 R5，按 KU 的 `sources[].evidence_ref.source_file` 与行号读取原文段落，捕获明确句式。
> 工作包：`06-runtime/checkpoints/relation-batch-07/`

## 一、候选与复核

| 项目 | 数量 |
|---|---:|
| D9 扫描 KU | 2,622 |
| 原始候选 | 21 |
| 复核通过 | **3** |
| 拒绝 | 18 |
| 写回边（含 inverse） | **6** |

通过明细：

- `located_at`（work → place）2：木户崎住宅 → 东京世田谷；美国国家美术馆东馆 → 华盛顿
- `located_at`（institution → place）1：阿莱西公司 → 马焦雷湖

## 二、典型拒绝

- 引文讲同段其他实体：Ivrea 学院、Archizoom、Den Permanente、普鲁蒂-艾戈、Alessi 工厂
- 同名异书：《工业美学在美国》报告 vs 普洛特 1954 年文章
- 同名异人：简·雅各布斯是作者，target 是雅各布与约瑟夫·科恩公司
- 归属错误：《设计问题》由芝加哥伊利诺伊大学出版，不是设计史学会
- 泛称句：未点名维拉·萨伏伊，只说“勒·柯布西耶的现代主义设计”

## 三、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 11,696 | 11,696 |
| relation-index 总边 | 21,788 | **21,794** |
| explicit 边 | 2,109 | **2,115** |
| 孤立单元 | 1,994 | **1,992** |

## 四、验证

- `audit_relation_consistency`：broken 0、invalid 0、missing inverse 0、weak 0
- `audit_repo --strict`：0
- `pre_commit_check`：0
- 每条边均带原文引句与 `evidence_ref`

## 五、说明

D9 选文以理论论述为主，来源段落中“X 位于 Y / Y 出版社出版 X / X 属于 Y”的明确句很少；21 条候选中仅 3 条主语与对象一致。其余 1,992 个孤立单元主要缺可引用第二对象，继续放宽规则会大量误配。

## 六、文件

- 生成器：`05-scripts/plan_source_relations.py --new-yaml ...`
- 候选：`relation-batch-07/candidates.jsonl`
- 复核：`relation-batch-07/reviewed.jsonl`、`review-summary.md`
