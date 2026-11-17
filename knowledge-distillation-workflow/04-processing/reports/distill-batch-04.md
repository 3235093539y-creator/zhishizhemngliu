# Batch D4 知识蒸馏报告：ch11–ch16

> 日期：2026-11-17
> 工作包：`06-runtime/checkpoints/distill-batch-04/`
> 处理包：ch11、ch12、ch13、ch14、ch15、ch16 六个 compact-v4 包
> 入口：分类报告主表 + `05-scripts/build_chapter_from_report.py` + `apply_unit_candidates.py`

## 一、范围与覆盖

| 章节 | 报告候选 | 建卡 | 合并 | 暂缓 |
|---|---:|---:|---:|---:|
| 第 11 章 博览会时代：英国之外的欧洲 | 268 | 142 | 0 | 123 |
| 第 12 章 新艺术和装饰的冲动 | 394 | 280 | 4 | 109 |
| 第 13 章 美国 | 622 | 492 | 15 | 85 |
| 第 14 章 加拿大、澳大利亚和新西兰 | 586 | 438 | 14 | 118 |
| 第 15 章 其他地区的初步工业化 | 455 | 305 | 2 | 135 |
| 第 16 章 亚非地区及前工业化国家 | 344 | 233 | 12 | 82 |
| **合计** | **2,669** | **1,890** | **47** | **652** |

- 6 个 compact-v4 包全部通过 `validate_processing_package.py`。
- 暂缓原因：标准名/别名未在原文逐名命中；清单见各章 `unmatched-lines.json`（由生成器统一写到 `06-runtime/checkpoints/distill-batch-04/unmatched-lines.json` 的最后一章，逐章 debt 以生成日志为准）。

## 二、知识元变化

- KU 总数：1035 → **2925**（+1890）。
- 新建类型：person 366、institution 322、place 307、polity 254、publication 242、term 98、work 89、procedure 73、event 53、movement 45、device 33、period 8。
- 关系：4016 → **7152**（显式 1344、推断 5808）；broken target 0、invalid type 0、missing inverse 0。
- 孤立单元：43 → **374**。本批不批量编造关系，这是“全部候选”策略的已知代价。
- 层级：2925/2925 完整。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。

## 三、质量边界

- `desc` 直接取报告“身份/判定”列，属于薄卡；未逐条回读原文，需后续 enrich。
- `sub_type`、slug、层级由规则生成；中文原生对象无英文名时使用 `chNN-type-NNN` 占位 slug。
- 已过滤泛称/待回写/长列表/非实体行；仍保留 14 条英语优先标题（如 `Abou Naddara`、`O Mosquito`），内容审计记为标题格式债务，未擅自音译。
- 自动 `semantic_units` 为块标签 + 摘要，未逐段语义复读；manifest 已记录该边界。

## 四、外部补证

- 验证队列 2925 条；验证计划 120 个目标。
- Wikipedia EN：120 个目标，`strong` 22、`medium` 1、`weak` 10、`none` 87。
- 22 条 strong 证据 apply；当前 `partially_verified` 104、`source_backed` 2816、`unverified` 5。
- Wikidata、OpenLibrary、LCNAF 未跑。

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 6/6 valid |
| KU 总数 | 2925 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 2925/2925 |
| `audit_content_quality.py` | 14 条 title_format（英语优先/英语单语标题），无其他内容问题 |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| 全量 `pytest` | 仍只有既有 6 个 KDS 路径失败 |

## 六、剩余

- 仍有 9 个空/坏章节：ch18、ch19、ch20、ch25、ch28、ch29、ch33、ch36、ch37；报告主表候选合计约 4,664 条。
- 652 条 ch11–ch16 暂缓候选待人工绑定行号。
- 2816 个 KU 为 `source_backed`，2613 个单来源；claim 层仍为 0。
- 374 个孤立单元待关系审查。

## 七、文件

- 工作包：`06-runtime/checkpoints/distill-batch-04/`。
- 处理包：`04-processing/2020-margolin-whd1-ch11-*` 至 `ch16-*`。
- 来源登记：`02-sources/registry.yml` 新增 6 条，累计 26 条。
- 脚本：`build_chapter_from_report.py` 增加重音转写、name_en 去重、泛称/列表过滤与标题规范化。
- 派生：units/_index.json、existing-ku-registry、relation-index、translation-index、knowledge-graph-data、current-health、governance-backlog、运行索引、输出导航、projection manifest。
