# Batch D2A 知识蒸馏报告：ch02–ch07

> 日期：2026-11-17
> 工作包：`06-runtime/checkpoints/distill-batch-02a/`
> 处理包：`04-processing/2020-margolin-whd1-ch{02..07}-*/`
> 入口：已裁决章节 YAML（blocks / semantic_units / kus）为语义先验 + `05-scripts/apply_unit_candidates.py`（dry-run → apply）

## 一、范围与覆盖

| 章节 | 记录 | 新建 | 合并 |
|---|---:|---:|---:|
| 第 2 章 早期文明 | 30 | 15 | 15 |
| 第 3 章 古典时期和早期拜占庭 | 30 | 27 | 3 |
| 第 4 章 中世纪欧洲和伊斯兰世界 | 30 | 24 | 6 |
| 第 5 章 亚洲、非洲和美洲 | 30 | 23 | 7 |
| 第 6 章 欧洲文艺复兴与奥斯曼帝国 | 30 | 21 | 9 |
| 第 7 章 文化的交汇 | 30 | 18 | 12 |
| **合计** | **180** | **128** | **52** |

6 个 compact-v4 处理包全部通过 `validate_processing_package.py`：source block 覆盖 100%、`unread=0`、每块有候选或 no-candidate reason。

## 二、知识元变化

- KU 总数：320 → **448**（+128）。
- 新建类型：person 36、term 40、work 22、publication 13、procedure 5、institution 5、place 4、polity 3。
- 合并既有 KU 52 条：追加本章来源、关系与层级，`version` 递增，事实正文不改。
- 跨章同 slug：ch07 的部分对象在前六章已建，按合并处理（18 新建 / 12 合并）。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`；未提升为 `confirmed` 或 `externally_verified`。
- 层级：448/448 完整；沿用 5 Theme / 13 Topic。
- 关系：1135 → **1872**（显式 643、推断 1229）；broken target 0、invalid type 0、missing inverse 0。
- 5 条潜在悬空关系（`phoenicians`、`phoenician-alphabet`、`water-mill`、`philon-of-byzantium`、`roman-capital-scripts`）经跨章检索均在本批 YAML 内存在，未丢弃。

## 三、外部补证

- 验证队列 448 条；验证计划 120 个目标。
- Wikipedia EN collector：120 个目标，`strong` 48、`medium` 1、`weak` 12、`none` 59。
- 过滤后对 48 条 `strong` 证据执行 `verify_apply_evidence.py --apply`：
  - 48 个 KU 获得 `partially_verified` / L1；
  - 12 条弱匹配与 59 条无合适页面被阻断；
  - `consensus` 保持 tentative；`confidence` 未越权提升。
- Wikidata 未运行（上一批超时）；OpenLibrary / LCNAF 本轮未跑。
- 当前状态：`partially_verified` 67、`source_backed` 376、`unverified` 5。

## 四、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 6/6 valid |
| KU 总数 | 448 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 448/448 |
| `audit_content_quality.py` | 0 |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| translation-index | 327 条 |
| 证据状态 | partially_verified 67、source_backed 376、unverified 5 |

## 五、未完成与下一批

1. **剩余章节**：ch10、ch22–ch24、ch26–ch27、ch30–ch32、ch34–ch35 共 11 章尚未蒸馏；21 个空 YAML 章节与 `ch25` 坏文件仍待补。
2. **单源/验证债**：376 个 KU 仍为 `source_backed`，285 个单来源，6 个低置信。
3. **claim 层**：`claim-registry.yml` 仍为 0。
4. **孤立单元**：9 个既有 KU 无关系。
5. **collector 覆盖**：Wikidata 超时、OpenLibrary/LCNAF 未跑。

## 六、文件

- 工作包：`06-runtime/checkpoints/distill-batch-02a/`（check、apply、dropped-relations、verification queue/plan、Wikipedia evidence）。
- 处理包：`04-processing/2020-margolin-whd1-ch02-*` 至 `ch07-*`。
- 来源登记：`02-sources/registry.yml` 新增 6 条，累计 9 条。
- 同步修复：3 条 `contains → member_of` 反向关系；派生索引、健康、图谱、导航与 projection manifest 已重建。
- 未提交、未推送。
