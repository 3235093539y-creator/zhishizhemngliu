# Batch D11 知识蒸馏报告：四篇包豪斯相关文献

> 日期：2026-12-03
> 来源：2025 李捷〈郑可与包豪斯艺术在中国早期的传播〉、1919 包豪斯宣言英译本、1938 MoMA《Bauhaus 1919–1928》、祝帅《中国设计研究百年》第五章
> 输入：`04-processing/reports/12-四篇包豪斯相关新文献-十七类知识元分类.md`（1,234 条候选）
> 工作包：`06-runtime/checkpoints/distill-batch-11/`

## 一、范围与覆盖

| 文献 | 候选 | 新建 | 合并 |
|---|---:|---:|---:|
| 郑可与包豪斯艺术在中国早期的传播 | 136 | 121 | 15 |
| Bauhaus Manifesto (1919) | 31 | 27 | 4 |
| Bauhaus 1919–1928 (MoMA, 1938) | 852 | 713 | 139 |
| 中国设计研究百年·第五章 | 200 | 190 | 10 |
| **合计** | **1,219** | **1,051** | **168** |

- 分类报告 1,234 行，去重后 1,219 个候选。
- 4 个 compact-v4 处理包均通过 `validate_processing_package.py`。

## 二、写回时按清单合并

依据 `14-四篇包豪斯文献-重复候选清单.md`：

- **156 个候选**命中已有 KU，写回时合并到原卡，不新建。
- **17 组跨篇重复**：后出现卡合并到首次出现卡，来源/关系累积。
- 典型：包豪斯、格罗皮乌斯、伊顿、克利、康定斯基、莫霍利-纳吉、布劳耶、密斯、1923 年包豪斯周。

## 三、写回后清理

| 操作 | 数量 |
|---|---:|
| 同义/同标题合并 | 20 |
| 假重复补 `name_en` | 10 |

主要合并：展览 event/work 4 组、米兰三年展 event/series、芭蕾/哑剧 genre/term、新包豪斯 institution/movement、功能主义 movement/term、技术时代 period/term、广告/家具/批量生产/舞台/标准化 procedure/term、包豪斯之夜 series/term、标题页 work/work、美国/意大利 place 卡、Werkbund 展 event/work。

## 四、库状态

| 指标 | 蒸馏前 | 蒸馏后 |
|---|---:|---:|
| KU 总数 | 12,816 | **13,847** |
| relation-index 总边 | 28,921 | **30,988** |
| `duplicate_titles` | 0 | **0** |
| `cross_type_same_name` | 148 | **179** |
| `title_format` | 629 | 633 |
| 孤立单元 | 0 | **0** |

## 五、验证

| 检查 | 结果 |
|---|---|
| 处理包校验 | 4/4 valid |
| KU 总数 | 13,847 |
| 字段契约错误 | 0；必填缺失 0；type/目录不匹配 0 |
| 完整层级 | 13,847/13,847 |
| 关系一致性 | broken 0、invalid 0、missing inverse 0、weak 0；孤立 0 |
| `pre_commit_check` | 0 |
| `audit_repo --strict` | 0 |

## 六、剩余

1. 179 组跨类型同名需逐组判断是否补消歧。
2. 633 条标题格式债务。
3. 新书 KU 尚未建语义关系（当前仅层级 `member_of`）。

## 七、文件

- YAML：`06-runtime/checkpoints/distill-batch-11/papers/01–04.yaml`
- 处理包：`04-processing/2025-*`、`1919-*`、`1938-*`、`2018-*-sample/`
- 分类报告：`04-processing/reports/12-...md`
- 重复清单：`04-processing/reports/14-...md`
