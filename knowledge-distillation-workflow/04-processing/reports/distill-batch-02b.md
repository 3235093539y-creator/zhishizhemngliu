# Batch D2B 知识蒸馏报告：剩余 11 章

> 日期：2026-11-17
> 工作包：`06-runtime/checkpoints/distill-batch-02b/`
> 处理包：ch10、ch22、ch23、ch24、ch26、ch27、ch30、ch31、ch32、ch34、ch35
> 入口：已裁决章节 YAML（blocks / semantic_units / kus）为语义先验 + `05-scripts/apply_unit_candidates.py`（dry-run → apply）

## 一、范围与覆盖

| 章节 | 记录 | 新建 | 合并 |
|---|---:|---:|---:|
| 第 10 章 手工艺理想与艺术运动 | 32 | 22 | 10 |
| 第 22 章 法国 | 28 | 19 | 9 |
| 第 23 章 英国 | 30 | 18 | 12 |
| 第 24 章 西欧与南欧 | 30 | 18 | 12 |
| 第 26 章 斯堪的纳维亚 | 30 | 18 | 12 |
| 第 27 章 意大利、德国、苏联和葡萄牙 | 30 | 17 | 13 |
| 第 30 章 拉丁美洲：智利、阿根廷等 | 30 | 28 | 2 |
| 第 31 章 英联邦国家 | 30 | 24 | 6 |
| 第 32 章 近东及中东地区 | 30 | 22 | 8 |
| 第 34 章 亚洲：印度、缅甸及其他地区 | 30 | 19 | 11 |
| 第 35 章 亚洲：中国和暹罗 | 30 | 20 | 10 |
| **合计** | **330** | **225** | **105** |

11 个 compact-v4 处理包全部通过 `validate_processing_package.py`。其中 ch30、ch32 的 YAML 最后一块未覆盖到文末，已在生成的 source-map 中补至文件末尾并重算哈希。

## 二、知识元变化

- KU 总数：448 → **673**；合并重复人物 `c-r-ashbee` 与 `charles-robert-ashbee` 后为 **672**。
- 新建类型：person 105、institution 53、work 15、publication 14、place 14、term 12、event 10、polity 2。
- 合并既有 KU 105 条：追加本章来源、关系与层级，`version` 递增，事实正文不改。
- 重复处理：
  - `great-exhibition-1851` → 既有 `1851-crystal-palace-exhibition`；
  - `great-depression` → 既有 `1929-great-depression`（ch26/ch30/ch31）；
  - `c-r-ashbee` 与 `charles-robert-ashbee` 同指，合并为后者，保留两章来源与关系。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。
- 层级：672/672 完整；沿用 5 Theme / 13 Topic。
- 关系：1872 → **3364**；broken target 0、invalid type 0、missing inverse 0。

## 三、外部补证

- 验证队列 672 条；验证计划 120 个目标。
- Wikipedia EN collector：120 个目标，`strong` 45、`weak` 18、`none` 57。
- 45 条 strong 证据 apply：45 个 KU 获得 `partially_verified` / L1；弱匹配与无页面阻断。
- 当前状态：`partially_verified` 95、`source_backed` 572、`unverified` 5。
- Wikidata、OpenLibrary、LCNAF 本轮未跑。

## 四、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 11/11 valid |
| KU 总数 | 672 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 672/672 |
| `audit_content_quality.py` | 0（修复 Gorell 报告标题、合并 Ashbee 重复后） |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| 来源登记 | 20 条 |
| 证据状态 | partially_verified 95、source_backed 572、unverified 5 |

## 五、剩余

- 21 个空 YAML 章节与 `ch25` 解析失败仍未处理；已无其他有内容的章节 YAML。
- 572 个 KU 为 `source_backed`，380 个单来源，6 个低置信。
- claim 层仍为 0；5 个孤立单元。
- Wikidata 超时、OpenLibrary/LCNAF 未跑。

## 六、文件

- 工作包：`06-runtime/checkpoints/distill-batch-02b/`。
- 处理包：`04-processing/2020-margolin-whd1-ch10-*`、`.../whd2-ch22-*` 至 `ch35-*`。
- 来源登记：`02-sources/registry.yml` 新增 11 条，累计 20 条。
- 派生：relation-index、translation-index、knowledge-graph-data、current-health、governance-backlog、运行索引、输出导航、projection manifest、existing-ku-registry 均已重建。
