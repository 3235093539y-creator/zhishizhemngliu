# Batch D10 知识蒸馏报告：六篇台湾设计史文献

> 日期：2026-11-30
> 来源：6 篇台湾设计史/设计研究文献
> 输入：`04-processing/reports/10-六篇设计史文献-十七类知识元分类.md`（1,526 条候选）
> 工作包：`06-runtime/checkpoints/distill-batch-10/`

## 一、范围与覆盖

| 文献 | 候选 | 新建 | 合并 |
|---|---:|---:|---:|
| 2019 包豪斯视觉设计在台湾 | 155 | 140 | 15 |
| 2021 包豪斯教育与台湾工艺 | 145 | 136 | 9 |
| 1997 设计史的再思考 | 256 | 230 | 26 |
| 2020 Art History and Design in Dialogue | 601 | 441 | 160 |
| 2006 设计风格形成因素 | 196 | 117 | 78 |
| 2016 设计史跨界书写与设计文化 | 172 | 121 | 51 |
| **合计** | **1,525** | **1,185** | **339** |

- 6 个 compact-v4 处理包均通过 `validate_processing_package.py`。
- 分类报告 1,526 条，去重后 1,525 条。

## 二、写回后清理

| 操作 | 数量 |
|---|---:|
| 同义/同标题合并 | 7 |
| 假重复补 `name_en` | 6 |
| 跨类型补 `disambiguation` | 51 |

主要合并：包豪斯 institution/movement、文化研究 movement/term、女性主义 movement/term、马克思主义 movement/term、设计思维 procedure/term、反思性实践 procedure/term、美国地区双卡。

## 三、库状态

| 指标 | 蒸馏前 | 蒸馏后 |
|---|---:|---:|
| KU 总数 | 11,642 | **12,820** |
| relation-index 总边 | 26,462 | **28,842** |
| `duplicate_titles` | 0 | **0** |
| `cross_type_same_name` | 124 | **148** |
| `title_format` | 591 | **629** |
| 孤立单元 | 0 | **0** |

## 四、质量边界

- `desc` 取分类报告“身份/说明”，属于薄卡；未逐条复读原文。
- 新书为台湾设计史/设计研究文献，person/term/publication 密度高。
- `cross_type_same_name` 148 组：多为出版物/概念、机构/事件、公司/产品，已全部有消歧。
- 未做外部核验。

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 6/6 valid |
| KU 总数 | 12,820 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 12,820/12,820 |
| 关系一致性 | broken 0、invalid 0、missing inverse 0、weak 0；孤立 0 |
| `pre_commit_check` | 0 |
| `audit_repo --strict` | 0 |

## 六、剩余

1. 148 组跨类型同名需逐组判断是否补消歧（现已全部有 `disambiguation`）。
2. 629 条标题格式债务。
3. 新书 KU 尚未建语义关系（当前仅层级 `member_of`）。

## 七、文件

- YAML：`06-runtime/checkpoints/distill-batch-10/papers/01–06.yaml`
- 处理包：`04-processing/2019-*`、`2021-*`、`1997-*`、`2020-*`、`2006-*`、`2016-*`
- 分类报告：`04-processing/reports/10-...md`
