# Batch D6 知识蒸馏报告：三篇设计研究文献

> 日期：2026-11-26
> 工作包：`06-runtime/checkpoints/distill-batch-06/`
> 处理包：`1982-cross-designerly-ways-of-knowing`、`2001-cross-designerly-ways-of-knowing-discipline-science`、`2009-lees-maffei-production-consumption-mediation`
> 入口：`04-processing/reports/04-八篇设计史文献十七类知识元分类.md` 正文表 + `05-scripts/build_paper_from_classification.py`

## 一、范围与覆盖

| 文献 | 正文候选 | 新建 | 合并 |
|---|---:|---:|---:|
| 设计师式的认知方式（1982） | 69 | 69 | 0 |
| 设计师式的认知：设计学科与设计科学（2001） | 115 | 101 | 14 |
| 生产—消费—中介范式（2009） | 321 | 291 | 30 |
| **合计** | **505** | **461** | **44** |

- 仅建正文讨论对象；参考文献作者/书目只作来源元数据，不建卡。
- 3 个 compact-v4 包全部通过 `validate_processing_package.py`。
- 来源已复制到 `02-sources/` 并在 `registry.yml` 登记，原文逐字节一致。

## 二、知识元变化

- KU 总数：6,167 → **6,628**（+461）。
- 关系：12,536 → **13,215**；broken target 0、invalid type 0、missing inverse 0。
- 孤立单元：937 → **1,065**（薄卡策略的已知代价）。
- 层级：6,628/6,628 完整。
- 状态：新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。
- 去重：Nigel Cross、Theo van Doesburg、Design Studies、设计史学会等命中既有卡，走 merge。

## 三、质量边界

- `desc` 取分类报告“身份/说明”列，属于薄卡；未逐条复读原文。
- 标题格式债务：`title_format` 289（多为英语优先/英语单语标题，如 `Design Studies`、`Design Issues`）。
- 重复标题 4 组：`corporate literature`、`newspaper`、`cultural studies`、`Marxism` 在 genre/term 或 movement/term 间并存；未强行合并，留待类型裁决。
- 跨类型同名 40 组：多为 D5 遗留的缩写/型号名（`dc`、`scr` 等）与 event/publication 同名；未在本批扩大处理。
- 3 篇源文均为 OCR 英文，拼写异体保留在分类报告附录 D。

## 四、外部补证

- Wikipedia EN：120 个目标，`strong` 40、`medium` 1、`weak` 9、`none` 70。
- 40 条 strong 证据 apply；当前 `partially_verified` 109、`source_backed` 6514、`unverified` 5。
- Wikidata、OpenLibrary、LCNAF 未跑。

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 3/3 valid |
| KU 总数 | 6,628 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 6,628/6,628 |
| `audit_content_quality.py` | 333 项：title_format 289、cross_type 40、duplicate_titles 4；无空字段/正文损坏 |
| `audit_relation_consistency.py` | broken 0、invalid type 0、missing inverse 0；exit 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| 全量 `pytest` | 仍只有既有 6 个 KDS 路径失败 |

## 六、剩余

- 八篇中还有 5 篇未蒸馏：把设计发展为一门学科、设计美学、设计史：学科现状、设计史何为、设计史四十年导论。
- 5,993 个 KU 为单来源，6,514 个 `source_backed`；claim 层仍为 0。
- 1,065 个孤立单元、289 条标题格式、40 组跨类型同名、4 组重复标题待治理。
- 外部补证仅覆盖 109 个 KU。

## 七、文件

- 工作包：`06-runtime/checkpoints/distill-batch-06/`。
- 处理包：三个 `04-processing/<doc_id>/`。
- 来源：`02-sources/1982-*`、`2001-*`、`2009-*`；`registry.yml` 累计 38 条。
- 新脚本：`05-scripts/build_paper_from_classification.py`。
- 派生：units/_index.json（6,628）、existing-ku-registry、relation-index（13,215）、translation-index、knowledge-graph-data、current-health、governance-backlog、运行索引、输出导航、projection manifest。
