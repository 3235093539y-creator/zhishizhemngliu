# Batch D8 知识蒸馏报告：两本新增设计史文献

> 日期：2026-11-27
> 来源：王受之《世界现代设计史》（2002）、祝帅《中国设计研究百年》（2018）
> 工作包：`06-runtime/checkpoints/distill-batch-08/`
> 输入报告：`04-processing/reports/05-世界现代设计史-十七类知识元分类.md`、`06-中国设计研究百年-十七类知识元分类.md`

## 一、范围与覆盖

| 文献 | 分类候选 | 去重后 KU | 新建 | 合并既有 |
|---|---:|---:|---:|---:|
| 王受之《世界现代设计史》 | 3,427 | 2,799 | 2,481 | 318 |
| 祝帅《中国设计研究百年》 | 805 | 727 | 715 | 12 |
| **合计** | **4,232** | **3,526** | **3,196** | **330** |

- 王受之：12 章全覆盖。
- 祝帅：原文 md 仅完整覆盖第 1–4 章；第 5–15 章未提取，本批只蒸馏现有正文。
- 分类报告 → 整书 YAML：`05-scripts/build_book_chapters_from_report.py`。
- 2 个 compact-v4 处理包均通过 `validate_processing_package.py`。

## 二、知识元变化

- KU 总数：7,309 → **10,505**（+3,196）。
- 新建卡统一 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。
- 层级：10,505/10,505 完整。
- 关系：新卡暂未建立语义关系，仅由 `topic_memberships` 派生 `member_of`。
- 孤立单元：1,194 → **1,905**（新增卡大多尚未建关系）。

## 三、质量边界

- `desc` 取分类报告“身份/说明”，属于薄卡；未逐条复读原文。
- 内容审计：
  - `duplicate_titles` **40** 组：多为 movement/term、procedure/term、place/polity 同题异类。
  - `cross_type_same_name` **156** 组：新增书中大量同名跨类型（如 Fiat 公司/车型、Boeing 公司/机型）。
  - `title_format` **446** 条：英语优先/单语标题与原文异体。
- 祝帅书第 5–15 章缺失，不能视为全书覆盖。
- 未做外部核验；`partially_verified` 仍为 110。

## 四、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 2/2 valid |
| KU 总数 | 10,505 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 10,505/10,505 |
| 关系一致性 | broken 0、invalid 0、missing inverse 0、weak evidence 0 |
| `pre_commit_check` | 0 |
| `audit_repo --strict` | 0 |
| 全量 `pytest` | 仍只有既有 6 个 KDS 路径失败 |

## 五、剩余

1. 清理 40 组同标题重复：movement/term、procedure/term、place/polity 需逐组裁决。
2. 为新增 3,196 个 KU 建立显式关系（当前 1,905 个孤立）。
3. 补祝帅书第 5–15 章来源与分类。
4. 外部补证：Wikipedia/Wikidata/权威记录。
5. 处理 446 条标题格式债务。

## 六、文件

- 来源：`02-sources/2002-wang-shouzhi-history-of-modern-design/`、`02-sources/2018-zhu-shuai-century-chinese-design-research/`
- 处理包：`04-processing/2002-wang-shouzhi-history-of-modern-design/`、`04-processing/2018-zhu-shuai-century-chinese-design-research/`
- YAML：`06-runtime/checkpoints/distill-batch-08/books/`
- 分类报告：`04-processing/reports/05-...md`、`06-...md`
