# Batch D3 知识蒸馏报告：ch08 工业革命全候选

> 日期：2026-11-17
> 工作包：`06-runtime/checkpoints/distill-batch-03/`
> 处理包：`04-processing/2020-margolin-whd1-ch08-industrial-revolution/`
> 入口：`文献仓库/02识别结果` 原文（与 `02-sources/` 同字节）+ 分类报告主表 + `05-scripts/build_chapter_from_report.py`（自动生成候选）+ `apply_unit_candidates.py`

## 一、范围与覆盖

- 原文：第 8 章 欧洲与美国的工业革命，798 行；与 `文献仓库` 原文 SHA-256 一致。
- 报告主候选表：469 条（person 103、institution 32、place 65、work 43、publication 33、term 85、procedure 34、event 34、polity 4、device 26、period 1、movement 9）。
- **建卡 365 条**（新建 363、合并 2）；**104 条暂缓**：标准名/别名未能在原文逐名命中，未以伪行号入库，清单见 `unmatched-lines.json`。
- 新建类型：person 101、term 85、place 64、institution 32、work 19、publication 19、procedure 16、device 14、movement 9、event 3、period 1。
- 处理包通过 `validate_processing_package.py`：24 个 source block 覆盖 798 行，unread 0。

## 二、知识元变化

- KU 总数：672 → **1035**（+363）。
- 关系：3364 → **4016**（显式 1344、推断 2672）；broken target 0、invalid type 0、missing inverse 0。
- 孤立单元：5 → **43**。本批不批量编造关系；无关系卡片是“全候选”策略的已知代价，待后续 enrich/relation review。
- 层级：1035/1035 完整；沿用 5 Theme / 13 Topic。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。

## 三、质量边界

- `desc` 直接取报告的“身份/判定”列，属于薄卡；未逐条回核原文，需后续 enrich。
- `sub_type` 与层级由确定性规则生成，不替代逐对象语义裁决。
- 104 条暂缓多为描述性事件/工艺/作品名（如“焦炭炼铁”“卡斯隆古体字”），原文未逐名出现；可在后续按关键词人工绑定。
- 自动生成的 `semantic_units` 为块标签 + 摘要，未经逐段语义复读；manifest 已记录该边界。
- 1 条标题格式问题（圣彼得堡美术学院）已补英文名。

## 四、外部补证

- 验证队列 1035 条；验证计划 120 个目标。
- Wikipedia EN：120 个目标，`strong` 47、`medium` 1、`weak` 22、`none` 50。
- 47 条 strong 证据 apply；当前 `partially_verified` 101、`source_backed` 929、`unverified` 5。
- Wikidata、OpenLibrary、LCNAF 本轮未跑。

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | valid |
| KU 总数 | 1035 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 1035/1035 |
| `audit_content_quality.py` | 0 |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| 全量 `pytest` | 仍只有既有 6 个 KDS 路径失败 |

## 六、剩余

- 仍有 14 个空 YAML 章节（ch11–ch16、ch18–ch20、ch28、ch29、ch33、ch36、ch37）与 `ch25` 坏文件。
- 104 条 ch08 暂缓候选待人工绑定行号。
- 929 个 KU 为 `source_backed`，743 个单来源；claim 层仍为 0。
- 43 个孤立单元待关系审查。

## 七、文件

- 工作包：`06-runtime/checkpoints/distill-batch-03/`（chapters、unmatched-lines、check、apply、verification queue/plan、Wikipedia evidence）。
- 处理包：`04-processing/2020-margolin-whd1-ch08-industrial-revolution/`。
- 新脚本：`05-scripts/build_chapter_from_report.py`。
- 派生：units/_index.json、existing-ku-registry、relation-index、translation-index、knowledge-graph-data、current-health、governance-backlog、运行索引、输出导航、projection manifest。
