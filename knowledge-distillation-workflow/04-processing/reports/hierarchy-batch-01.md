# Batch H1：119 个 KU 的层级挂载报告

> 日期：2026-11-13
> 计划：`06-runtime/checkpoints/hierarchy-batch-01/assignments.yml`
> 变更集：`06-runtime/checkpoints/hierarchy-batch-01/result.json`（frontmatter 写回）
> 最终状态：`06-runtime/checkpoints/hierarchy-batch-01/final-state.json`（含正文同步后的 119 个文件 SHA-256）
> 执行器：`05-scripts/apply_hierarchy_assignments.py`（dry-run + apply）
> 正文同步：`05-scripts/sync_hierarchy_body.py`

## 一、结果

| 指标 | 补全前 | 补全后 |
|---|---:|---:|
| KU 总数 | 253 | 253 |
| 完整挂载 | 134 | **253** |
| 缺任一挂载 | 119 | **0** |
| Topic 数 | 7 | 13 |
| topic_memberships 条目 | 136 | 275（新增 119 主 + 20 次） |

Dimension 分布：

| Dimension | 补全前 | 补全后 |
|---|---:|---:|
| A 史学与编史学 | 38 | 38 |
| B 设计本体与理论 | 7 | 14 |
| C 设计实践与社会生产 | 0 | 33 |
| D 传播、展览与消费 | 23 | 57 |
| E 设计与政治经济体 | 66 | 111 |

## 二、新增 Topic（6 个）

| Theme | Topic | 成员数 |
|---|---|---:|
| B.1 | `humanity-civilization-and-culture` 人类、文明与文化概念 | 6 |
| C.1 | `materials-tools-and-techniques` 材料、工具与制作技术 | 22 |
| C.1 | `production-organization-and-standardization` 生产组织、标准化与工业化 | 9 |
| D.1 | `brands-trademarks-and-mass-consumption` 品牌、商标与大众消费 | 9 |
| E.1 | `empires-colonies-and-nation-states` 帝国、殖民与民族国家 | 30 |
| E.1 | `war-revolution-and-political-symbols` 战争、革命与政治符号 | 11 |

原有 Topic 成员变化：`design-under-political-economy` 79（原 66）、`print-and-exhibition-culture` 54（原 23）、`design-history-institutionalization` 26、`margolin-global-design-history-project` 8、`design-definition-boundary` 8（原 7）、`chinese-reception-of-global-design-history` 6、`industrial-production-and-craft` 7（原 0）。

## 三、挂载规则执行

- 判定依据逐对象取自正文 `## 描述`、`## 核心内容`、来源章节与 `## 相关知识元`；`rationale.csv` 记录每条 `basis` 与 `confidence`。
- 119 个全部单主挂载；其中 20 个明确跨轴对象带次挂载（次挂载清单见 `assignments.yml` 的 `secondary_themes`）。
- 不按 tags、文件名或类型默认值自动赋值；`places` 统一作 `geographical_context`，但主 Topic 按国家/地区在帝国—殖民框架中的位置选择。
- role 词表从 15 扩到 17：新增 `key_work`、`key_publication`。现有 15 个同类 role 不改值，现均为合法。
- 所有 119 个 KU 的 `updated` 更新为 `2026-11-13`，`version` +1；未改 `sources`、`relations`、`confidence`、`consensus`、`evidence_status`、`verification_level`。

## 四、低置信度与待复核

- `domus-nova`（原 `institutions/`）：复核后确认对象是家具品牌而非机构，已改判为 `symbol`（`sub_type: brand`），主挂载 D.1 品牌与大众消费、次挂载 C.1；正文已按第 27 章原文重写。详见 `hierarchy-review-2026-11-13.md`。
- `persons/king-minos.md`：类型与层级保留，`confidence` 已按“legendary → 低置信度”规则降为 `low`，并补 `uncertainty_note` 与 scope note。
- `medium` 11 条：carrier 3、book-of-the-dead、civilization/culture 概念、sumerians、interwar-period、modernism、qipao 等；正文线索足够定位主维度，但缺独立来源细节。
- 复核建议：后续来源摄入时优先复读 remaining `medium` 条目；本批不据此改变证据状态。

## 五、验证

| 检查 | 结果 |
|---|---|
| `hierarchy_stress_test.py` | 253 KU，13 Topic，complete 253，incomplete 0 |
| `audit_repo.py --strict` | 退出 0；字段契约错误 0 |
| `hierarchy_assignment` | `primary_domain/dimension/theme/topic_memberships` 均 253/253 |
| `hierarchy_structure_issues` | 0 |
| `audit_content_quality.py` | 253 个 KU，总发现 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| `tests/test_apply_hierarchy_assignments.py` | 6 passed |
| role 校验 | 全部落在 17 值词表内 |
| 正文占位 | `primary_dimension: 待定` 0；1851 正文已同步为 D/D.1 |

## 六、文件

- 结构：`03-knowledge/structure/topics/` 6 个新 Topic；`03-knowledge/structure/_index.json` 重建为 13 Topic。
- 工具：`05-scripts/_hierarchy_schema.py`、`apply_hierarchy_assignments.py`、`build_structure_index.py`、`sync_hierarchy_body.py`。
- 工作包：`06-runtime/checkpoints/hierarchy-batch-01/`（`gap-queue.jsonl`、`dossiers.md`、`assignments.yml`、`rationale.csv`、`plan.diff`、`result.json`）。
- 同步：`hierarchy-field.md`、`01-rules/02-fields.md`、`01-rules/02-fields.schema.yml`、`audit_repo.py`、`.agents/settings.json`。
- 派生：`current-health.json`、`governance-backlog.md`、`knowledge-graph-data.json`、`06-ui-preview/index/index.md`、`generated-projections-manifest.json`。

## 七、剩余内容债务

- 17 类正文专有字段仍有缺口（与本批无关）。
- 6 个 KU 无来源（4 procedure、2 series），本批只挂层级，不补证据。
- `genre` 仍为 0 个 KU。
- `structure/themes/README.md` 声称 33 个 Theme 与目录 5 个 Theme 的既有不一致未处理。
