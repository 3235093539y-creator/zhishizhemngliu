# 知识元重复清理报告（D8 后）

> 日期：2026-11-27
> 依据：`audit_content_quality.py` 的 40 组 `duplicate_titles`

## 一、处置

| 类型组合 | 组数 | 处置 |
|---|---:|---|
| movement / term | 17 | 合并到 movement |
| procedure / term | 10 | 合并到 term |
| genre / term | 3 | 合并到 genre |
| device / work | 1 | 合并到 device |
| infrastructure / work | 1 | 合并到 infrastructure |
| symbol / term | 1 | 合并到 symbol |
| institution / institution | 1 | 保留来源+关系更多者 |
| institution / movement | 1 | 合并到 institution |
| place / polity | 4 | 改名“...地区”并加 disambiguation |
| event / period | 1 | period 改名“第一次世界大战时期”并加 disambiguation |

合计：**35 组合并、5 组改名消歧**。

## 二、合并

保留卡吸收被合并卡的来源、关系、标签、别名；全文引用重定向到保留 slug，随后删除重复文件。完整映射见 `duplicate-cleanup-2026-11-27.json`。

代表性合并：

- `art-deco-3`（movement）← `art-deco`（term）
- `de-stijl`（movement）← `de-stijl-2`（term）
- `industrial-design-2`（term）← `industrial-design-3`（procedure）
- `mass-production`（term）← `mass-production-3`（procedure）
- `olivetti`（institution）← `olivetti-2`
- `g-mark-2`（symbol）← `g-mark`（term）

## 三、改名消歧

| slug | 新标题 |
|---|---|
| `united-states` | 美国地区（United States region）；place 卡 |
| `united-states-2` | 美国（United States）；polity 主卡 |
| `soviet-union-2` | 苏联地区（Soviet Union region） |
| `east-germany-3` | 东德地区（East Germany region） |
| `west-germany-3` | 西德地区（West Germany region） |
| `world-war-i-2` | 第一次世界大战时期（World War I period） |

每张卡都加 `disambiguation`，说明与同名卡的区别；不合并。

## 四、结果

| 指标 | 清理前 | 清理后 |
|---|---:|---:|
| KU 总数 | 10,505 | **10,470** |
| `duplicate_titles` | 40 | **0** |
| `cross_type_same_name` | 156 | **122** |
| `title_format` | 446 | 446 |
| 孤立单元 | 1,905 | 1,903 |

- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 10,470/10,470 完整
- 关系 broken target 0、invalid type 0、missing inverse 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 五、文件

- 脚本：`05-scripts/clean_book_duplicates.py`
- 映射：`04-processing/reports/duplicate-cleanup-2026-11-27.json`
