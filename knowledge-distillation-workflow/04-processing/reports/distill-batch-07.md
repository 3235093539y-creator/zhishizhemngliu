# Batch D7 知识蒸馏报告：其余五篇设计史文献

> 日期：2026-11-26
> 工作包：`06-runtime/checkpoints/distill-batch-07/`
> 处理包：2010 Cross、2013 Lees-Maffei & Huppatz、2016 Lees-Maffei、2016 Palmer & Dodson、2017 Lees-Maffei
> 入口：`04-processing/reports/04-八篇设计史文献十七类知识元分类.md` 正文表 + `05-scripts/build_paper_from_classification.py`

## 一、范围与覆盖

| 文献 | 正文候选 | 新建 | 合并 |
|---|---:|---:|---:|
| 把设计发展为一门学科（2010） | 207 | 155 | 52 |
| 设计史何为（2013） | 410 | 325 | 84 |
| 设计史：学科现状（2016） | 109 | 58 | 51 |
| 设计美学（2016） | 204 | 117 | 87 |
| 设计史四十年导论（2017） | 80 | 56 | 24 |
| **合计** | **1,010** | **711** | **298** |

- 仅建正文讨论对象；参考文献作者/书目只作来源元数据。
- 5 个 compact-v4 包全部通过 `validate_processing_package.py`。
- 五篇原文已复制到 `02-sources/`，`registry.yml` 累计 43 条。

## 二、知识元变化

- KU 总数：6,628 → **7,339**（+711）。
- 关系：13,215 → **14,339**；broken target 0、invalid type 0、missing inverse 0。
- 孤立单元：1,065 → **1,239**。
- 层级：7,339/7,339 完整。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。
- 跨篇去重：Nigel Cross、Grace Lees-Maffei、Design Studies、Design History Society 等命中既有卡走 merge。

## 三、质量边界

- `desc` 取分类报告“身份/说明”，属于薄卡；未逐条回读原文。
- 内容审计：`title_format` 395、`cross_type_same_name` 59、`duplicate_titles` 4；多为英语优先标题与 D5 遗留缩写/型号名。
- 4 组重复标题（corporate literature、newspaper、cultural studies、Marxism）为 genre/term 或 movement/term 并存，未强行合并。
- Aesthetics 源文 L180 截断；L51/L166 署名已在分类报告附录中核实。
- OCR/拼写异体保留在分类报告附录 D。

## 四、外部补证

- Wikipedia EN：120 个目标，`strong` 47、`medium` 2、`weak` 11、`none` 60。
- 47 条 strong 证据 apply；当前 `partially_verified` 110、`source_backed` 7224、`unverified` 5。
- Wikidata、OpenLibrary、LCNAF 未跑。

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 5/5 valid |
| KU 总数 | 7,339 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 7,339/7,339 |
| `audit_content_quality.py` | title_format 395、cross_type 59、duplicate_titles 4；无空字段/正文损坏 |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| 全量 `pytest` | 仍只有既有 6 个 KDS 路径失败 |

## 六、剩余

- 八篇分类报告对应的 8 篇文献已全部蒸馏完成。
- 6,288 个 KU 为单来源，7,224 个 `source_backed`；claim 层仍为 0。
- 1,239 个孤立单元、395 条标题格式、59 组跨类型同名、4 组重复标题待治理。
- 外部补证仅覆盖 110 个 KU。

## 七、文件

- 工作包：`06-runtime/checkpoints/distill-batch-07/`。
- 处理包：五个 `04-processing/<doc_id>/`。
- 来源：`02-sources/2010-*`、`2013-*`、`2016-*`、`2017-*`。
- 派生：units/_index.json（7,339）、existing-ku-registry、relation-index（14,339）、translation-index、knowledge-graph-data、current-health、governance-backlog、运行索引、输出导航、projection manifest。
