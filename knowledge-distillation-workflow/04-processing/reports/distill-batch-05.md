# Batch D5 知识蒸馏报告：剩余 9 章

> 日期：2026-11-17
> 工作包：`06-runtime/checkpoints/distill-batch-05/`
> 处理包：ch18、ch19、ch20、ch25、ch28、ch29、ch33、ch36、ch37
> 入口：分类报告主表 + `05-scripts/build_chapter_from_report.py` + `apply_unit_candidates.py`

## 一、范围与覆盖

| 章节 | 报告候选 | 建卡 | 合并 | 暂缓 |
|---|---:|---:|---:|---:|
| ch18 先锋派的艺术与文学 | 252 | 112 | 3 | 136 |
| ch19 第一次世界大战 | 291 | 186 | 3 | 90 |
| ch20 苏联 | 201 | 144 | 1 | 55 |
| ch25 中欧和东欧 | 490 | 310 | 0 | 179 |
| ch28 美国 | 779 | 589 | 31 | 139 |
| ch29 拉丁美洲：古巴、墨西哥和巴西 | 499 | 327 | 2 | 161 |
| ch33 非洲 | 160 | 72 | 0 | 88 |
| ch36 亚洲：日本 | 684 | 506 | 17 | 143 |
| ch37 二战时期 | 1,308 | 999 | 61 | 229 |
| **合计** | **4,664** | **3,245** | **118** | **1,301** |

- 9 个 compact-v4 包全部通过 `validate_processing_package.py`。
- 暂缓 = 原文未逐名命中（1,220）+ 泛称/长列表/非实体行过滤（81）。
- ch25 不依赖坏 YAML，直接从报告主表 + 原文生成。

## 二、知识元变化

- KU 总数：2,925 → **6,167**（+3,245 新建，-3 重复/垃圾卡）。
- 新建类型：person 795、institution 521、publication 405、place 346、term 323、polity 307、works 159、event 132、procedure 86、device 84、movement 80、period 7。
- 关系：7,152 → **12,536**；broken target 0、invalid type 0、missing inverse 0。
- 孤立单元：374 → **937**（全候选策略的已知代价）。
- 层级：6,167/6,167 完整。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。

## 三、质量边界

- `desc` 取自报告身份/判定，属于薄卡；未逐条回读原文。
- 手工清理 3 条：重复 `People's Commissariat`、`terms/event`、`terms/event-2`。
- 内容审计剩余：`title_format` **244**、`cross_type_same_name` **23**；无重复标题。
  - `title_format` 多为设备型号/英语优先标题（如 `DC-3 飞机`、`Árpád 铁路车`），未擅自音译。
  - `cross_type_same_name` 多为同一缩写在 device/work/event 间并存，需后续消歧。
- 自动 `semantic_units` 为块标签 + 摘要，未逐段语义复读。

## 四、外部补证

- Wikipedia collector 在 120 目标批次上超时（>10 分钟无输出），已停止；本批 **未产生外部证据**。
- 当前仍为 `partially_verified` 104、`source_backed` 6058、`unverified` 5。
- Wikidata、OpenLibrary、LCNAF 未跑。

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 9/9 valid |
| KU 总数 | 6,167 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 6,167/6,167 |
| `audit_content_quality.py` | 244 title_format + 23 cross_type_same_name；无重复标题/空字段 |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| 全量 `pytest` | 仍只有既有 6 个 KDS 路径失败 |

## 六、剩余

- 书内 37 章的主表候选已全部处理；仍有 1,301 条暂缓候选待人工绑定行号。
- 5,790 个 KU 为单来源，6,058 个 `source_backed`；claim 层仍为 0。
- 937 个孤立单元、244 条标题格式、23 组跨类型同名待治理。
- 外部补证只覆盖 104 个 KU；Wikipedia 本轮超时。

## 七、文件

- 工作包：`06-runtime/checkpoints/distill-batch-05/`。
- 处理包：`04-processing/2020-margolin-whd1-ch18-*`、`ch19-*`、`2020-margolin-whd2-ch20-*` 至 `ch37-*`。
- 来源登记：`02-sources/registry.yml` 新增 9 条，累计 35 条。
- 派生：units/_index.json（6,167）、existing-ku-registry、relation-index（12,536）、translation-index、knowledge-graph-data、current-health、governance-backlog、运行索引、输出导航、projection manifest。
