# 语义重复清理报告

> 日期：2026-11-29
> 依据：`semantic-duplicate-audit-2026-11-29.json`
> 范围：同类型同 `name_en` 的 90 组

## 一、审计结果

| 分类 | 组数 | 处理 |
|---|---:|---|
| 真重复 | 58 | 合并 |
| 假重复 | 32 | 补 `name_en`，不合并 |
| 跨类型同名 | 126 | 默认不合并 |

真重复示例：

- `dieter-rams` / `dieter-rams-2`（兰姆斯/蓝姆斯）
- `ettore-sottsass` / `ettore-sottsass-2`
- `louis-sullivan` / `-2` / `-3`
- `honda` / `-2` / `-3`
- `nasa` / `-2` / `-3`
- `art-deco-2` / `art-deco-3`
- `east-germany` / `east-germany-2`

假重复示例（不合并）：

- `boeing-2…9`：不同机型
- `fiat-2…4`：不同车型
- `the-7…10`：不同年代
- `Rethinking Design Thinking` Part I/II
- `State of Design History` Part I/II
- 三篇不同 `Editorial`

## 二、合并

- 真重复合并 **63 组**
- 补 `name_en` 后再次发现的 3 组同名（DC-3、1920s、late 19th century）继续合并
- 合计 **66 组**

合并时保留 sources+relations 更多的卡，吸收来源、关系、标签、别名，重定向引用后删除重复卡。

## 三、字段修正

补 **74 个** `name_en`：

- 机型：Boeing 247/707/747/757/767/777、Douglas DC-2/DC-3、Fiat 600/1100/1500
- 事件：DTRS 2003/2016、ICDHS 第 1/8 届、TNCA 成立/首批/关闭
- 年代：1920s、1930s、1980s、late 19th century
- 文献：State of Design History Part I/II、Rethinking Design Thinking Part I/II
- 作品：Boeing 707/747 interior、Tschichold 海报、Lempicka 画作等

## 四、结果

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| KU 总数 | 9,646 | **9,580** |
| 同类型同 `name_en` 组 | 90 | **0** |
| `cross_type_same_name` | 120 | **113** |
| relation-index 总边 | 18,251 | **18,122** |
| 孤立单元 | 1,675 | 1,674 |
| `title_format` | 549 | **546** |

## 五、验证

- `duplicate_titles` 0
- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 9,580/9,580 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 六、剩余

- 跨类型同名 113 组：多为公司/产品、机构/事件、出版物/概念，不是重复。
- `title_format` 546 条：标题风格债务，需补规范英文。

## 七、文件

- 审计脚本：`05-scripts/audit_semantic_duplicates.py`
- 审计报告：`04-processing/reports/semantic-duplicate-audit-2026-11-29.md`
- 审计 JSON：`...json`
