# Batch D1 知识蒸馏报告：ch01 / ch09 / ch17

> 日期：2026-11-17
> 工作包：`06-runtime/checkpoints/distill-batch-01/`
> 处理包：`04-processing/2020-margolin-whd1-ch01-prehistory/`、`.../ch09-exhibition-era-britain/`、`.../ch17-euro-american-modern/`
> 入口：已裁决章节 YAML（blocks / semantic_units / kus）为语义先验 + `05-scripts/apply_unit_candidates.py`（dry-run → apply）；本批完成 role、字段、去重、关系目标与覆盖校验，未从零逐行复读原文。

## 一、范围与覆盖

| 章节 | 原文行数 | 处理包块数 | 语义单元 | 候选 | 新建 | 合并 |
|---|---:|---:|---:|---:|---:|---:|
| 第 1 章 史前时代 | 113 | 15 | 7 | 30 | 24 | 6 |
| 第 9 章 博览会时代：英国 | 332 | 16 | 10 | 30 | 18 | 12 |
| 第 17 章 欧美现代设计 | 828 | 26 | 14 | 30 | 25 | 5 |
| **合计** | **1273** | **57** | **31** | **90** | **67** | **23** |

三个 compact-v4 包均通过 `validate_processing_package.py`：source block 覆盖 100%、`unread=0`、每个 block 有候选或 `no_candidate_reason`。

## 二、知识元变化

- KU 总数：253 → **320**（+67）。
- 新建类型：person 26、term 12、publication 8、work 8、institution 6、place 4、procedure 2、event 1。
- 合并既有 KU 23 条：追加本章来源、关系与层级，`version` 递增，事实正文不改。
- 重复处理：`great-exhibition-1851` 与既有 `1851-crystal-palace-exhibition` 同指，已改为后者 slug 合并，未新建重复卡。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`；未提升为 `confirmed` 或 `externally_verified`。
- 层级：320/320 完整；沿用 5 Theme / 13 Topic；未新建结构节点。
- 关系：relation-index 从 529 增至 **1135**（显式 345、推断 790）；broken target 0、invalid type 0、missing inverse 0。

## 三、外部补证

- 生成验证队列 320 条（P1 6、P2 314）；验证计划 120 个目标、3 个 checkpoint。
- Wikipedia EN collector：120 个目标，`strong` 36、`weak` 11、`none` 73。
- 过滤后对 36 条 `strong` 证据执行 `verify_apply_evidence.py --apply`：
  - 36 个 KU：`source_backed → partially_verified`，`verification_level: L1`；
  - `confidence` / `consensus` 未变；
  - 84 条弱匹配/无合适页面被阻断，未写回。
- Wikidata collector 运行超时，已停止；未产出可应用证据。OpenLibrary / LCNAF 本轮未执行。
- 结果：`partially_verified` 36、`source_backed` 278、`unverified` 6。

## 四、验证

| 检查 | 结果 |
|---|---|
| `validate_processing_package.py` | 3/3 通过 |
| KU 总数 | 320 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 320/320 |
| `audit_content_quality.py` | 0 |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| translation-index | 211 条 |
| 证据状态 | partially_verified 36、source_backed 278、unverified 6 |

## 五、中译疑误与待核

- 第 1 章：正文第 11、25、93 行句子截断；“克里斯蒂安斯泰恩森·托姆森”人名拼合混乱；“候姆皋弓”疑为 Holmegaard 音译误写；图 1.03 定年与正文口径不一致。
- 第 9 章、第 17 章的具体 translation_issues 见各处理包 `summary.md`。
- 以上只作译本批评素材，未写进 KU 正文当事实。

## 六、未完成与下一批

1. **空章节**：21 个章节 YAML 的 `kus` 为空，`ch25` YAML 解析失败；本轮按计划跳过。
2. **单源/验证债**：278 个 KU 仍为 `source_backed`，213 个单来源，7 个低置信；外部验证只完成 36 个 L1。
3. **claim 层**：`claim-registry.yml` 仍为 0；本批候选只建 KU/关系/证据，未写 claim。
4. **孤立单元**：13 个既有 KU 无关系，非本批新增。
5. **collector 覆盖**：Wikidata 超时、OpenLibrary/LCNAF 未跑；下一批应分批、限量执行。

## 七、文件

- 工作包：`06-runtime/checkpoints/distill-batch-01/`（check、apply、verification queue/plan、Wikipedia evidence）。
- 处理包：`04-processing/2020-margolin-whd1-ch01-prehistory/`、`.../ch09-exhibition-era-britain/`、`.../ch17-euro-american-modern/`。
- 新脚本：`05-scripts/apply_unit_candidates.py`。
- 来源登记：`02-sources/registry.yml` 新增 3 条。
- 同步修复：`build_chapters_batch.py`（README 跳过、`existing_target` 状态）、`audit_relation_consistency.py`（17 类目录）、`audit_unverified_queue.py`（README 跳过）。
- 派生：relation-index、translation-index、knowledge-graph-data、current-health、governance-backlog、运行索引、输出导航、projection manifest。
