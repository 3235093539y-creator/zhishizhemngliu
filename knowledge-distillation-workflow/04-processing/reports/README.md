# 04-processing/reports · 来源处理与审阅报告

存放来源处理报告、复读记录、审阅结论与批次摘要。

- 报告是过程记录，不是知识权威源。
- 语义审阅结论与证据表分开保存；报告不能替代 `03-knowledge/evidence/`。
- 本目录已收入全书十七类分类报告与字段规范 v2.1 迁移报告；其他来源处理报告待补。


## 报告清单

| 文件 | 性质 | 状态 |
|---|---|---|
| `03-全书十七类知识元细分.md` | 《世界设计史》37 章候选分类清单（17 类） | 候选分类，不是 KU、不是 claim、不是 verified |
| `04-八篇设计史文献十七类知识元分类.md` | 8 篇设计史/设计研究文献候选分类（含参考文献全量） | 候选分类，不是 KU、不是 claim、不是 verified |
| `field-contract-v2.1-migration.md` | KU 字段规范 v2.1 迁移报告 | 机械迁移完成；剩余内容债务见报告 |
| `field-migration-v2.1.json` | 迁移变更集（110 文件 / 178 处） | 脚本生成，可复现 |
| `hierarchy-batch-01.md` | 119 个 KU 层级挂载批次报告 | 253/253 完整；低置信度 2 条待复核 |
| `hierarchy-review-2026-11-13.md` | Domus Nova 与 King Minos 复核 | Domus Nova 改判 symbol；King Minos 降为 low |
| `distill-batch-01.md` | ch01 / ch09 / ch17 知识蒸馏批次 | 90 候选，67 新 KU，36 条 L1 外部证据 |
| `distill-batch-02a.md` | ch02–ch07 知识蒸馏批次 | 180 候选，128 新 KU，48 条 L1 外部证据 |
| `distill-batch-02b.md` | 剩余 11 章知识蒸馏批次 | 330 候选，225 新 KU，45 条 L1 外部证据 |
| `distill-batch-03.md` | ch08 工业革命全候选批次 | 365 建卡（363 新），104 条暂缓，47 条 L1 外部证据 |
| `distill-batch-04.md` | ch11–ch16 全候选批次 | 1890 新 KU，652 条暂缓，22 条 L1 外部证据 |
| `distill-batch-05.md` | 剩余 9 章全候选批次 | 3245 新 KU，1301 条暂缓，Wikipedia 超时 |
| `distill-batch-06.md` | 三篇设计研究文献蒸馏 | 505 正文候选，461 新 KU，40 条 L1 外部证据 |
| `distill-batch-07.md` | 其余五篇设计史文献蒸馏 | 1010 正文候选，711 新 KU，47 条 L1 外部证据 |
| `duplicate-audit-2026-11-26.md` | 知识元同义/同名重复审计 | A 20 组、B 6 组、C 34 组、D 34 组；只读，不合并 |
| `duplicate-cleanup-2026-11-26.md` | 重复清理执行报告 | 合并 26 组、补全 28 个 name_en、C/D 收尾；KU 7339→7309 |
| `relation-batch-02.md` | 新增 KU 关系建立 Batch R2 | 63 候选、53 批准、106 边；孤立 1238→1194 |
| `05-世界现代设计史-十七类知识元分类.md` | 王受之《世界现代设计史》17 类候选分类 | 12 章、3,427 条候选 |
| `06-中国设计研究百年-十七类知识元分类.md` | 祝帅《中国设计研究百年》17 类候选分类 | 4 章、805 条候选；原文仅提取至第 4 章 |
| `07-新增两书跨书索引.md` | 新增两书跨书同名索引 | 只列名称/类型/章节，不做同指裁决 |
| `distill-batch-08.md` | 王受之、祝帅两书知识蒸馏 | 3,526 去重 KU，3,196 新建，KU 7309→10505 |
| `duplicate-cleanup-2026-11-27.md` | D8 后 40 组同标题重复清理 | 35 合并、5 改名；KU 10505→10470 |
| `relation-batch-03.md` | D8 新增 KU 关系 Batch R3 | 195 候选、182 批准、364 边；孤立 1903→1738 |
| `place-polity-audit-2026-11-27.md` | place/polity 主卡审计 | 44 组；6 已修正、28 polity 待提升、4 place 重复、6 待裁决 |
| `polity-promotion-2026-11-27.md` | 28 组 polity 待提升 + 6 组人工裁决 | 30 改名、14 合并；KU 10470→10456 |

> 该报告用于后续 ingest / KU 建条；不进入 `03-knowledge/` 作为已建知识。
