# Batch D9 知识蒸馏报告：《外国设计艺术经典论著选读》

> 日期：2026-11-29
> 来源：李砚祖编著《外国设计艺术经典论著选读》上、下册（清华大学出版社，2006）
> 输入：`04-processing/reports/08-外国设计艺术经典论著选读-十七类知识元分类.md`（87 篇、3,649 条候选）
> 工作包：`06-runtime/checkpoints/distill-batch-09/`

## 一、范围与覆盖

| 卷 | 篇数 | 分类候选 | 去重后 KU | 新建 | 合并既有 |
|---|---:|---:|---:|---:|---:|
| 上册 | 36 | 1,821 | 1,563 | 1,231 | 332 |
| 下册 | 51 | 1,828 | 1,492 | 1,098 | 393 |
| **合计** | **87** | **3,649** | **3,055** | **2,329** | **725** |

- 分类报告按 87 篇组织；跨 part 续篇已在分类阶段合并。
- 2 个 compact-v4 处理包均通过 `validate_processing_package.py`。
- 行号按 part 偏移映射到整卷原文，`src` 均落在对应卷范围内。

## 二、写回后清理

新书与既有库重叠较多，写回后做了三轮去重：

| 步骤 | 合并组 |
|---|---:|
| 同类型同名（merge_same_type_duplicates） | 97 |
| 跨类型同标题（clean_book_duplicates） | 33 |
| 剩余同名/区域卡（人工映射） | 16 |
| 真语义重复（semantic audit） | 39 |
| **合计** | **185** |

## 三、库状态

| 指标 | 蒸馏前 | 蒸馏后 |
|---|---:|---:|
| KU 总数 | 9,552 | **11,696** |
| relation-index 总边 | 18,062 | **21,584** |
| `duplicate_titles` | 0 | **0** |
| `cross_type_same_name` | 89 | **166** |
| `title_format` | 546 | **593** |
| 孤立单元 | 1,674 | **2,084** |

## 四、质量边界

- `desc` 取分类报告“身份/说明”，属于薄卡；未逐条复读原文。
- 新书为经典论著选读，作者/著作/概念密度高，新增卡中 person/term/publication 占比大。
- 剩余 12 组同类型同 `name_en` 为假重复（机型/Part/不同社论等），需补 `name_en`。
- `cross_type_same_name` 166 组：多为公司/产品、机构/事件、出版物/概念，不是重复。
- 未做外部核验。

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 2/2 valid |
| KU 总数 | 11,696 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 11,696/11,696 |
| 关系一致性 | broken 0、invalid 0、missing inverse 0、weak 0 |
| `pre_commit_check` | 0 |
| `audit_repo --strict` | 0 |

## 六、剩余

1. 补 12 组假重复的 `name_en`（机型/Part/社论）。
2. 166 组跨类型同名需逐组判断是否补消歧。
3. 2,084 个孤立单元，主要为新书人物/机构/术语。
4. 593 条标题格式债务。

## 七、文件

- YAML：`06-runtime/checkpoints/distill-batch-09/books/vol1.yaml`、`vol2.yaml`
- 处理包：`04-processing/2006-li-yanzu-foreign-design-classics-vol1/`、`...-vol2/`
- 分类报告：`04-processing/reports/08-...md`
