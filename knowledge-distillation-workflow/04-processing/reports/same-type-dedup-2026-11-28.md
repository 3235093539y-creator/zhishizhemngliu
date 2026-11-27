# 同类型同名 KU 去重报告

> 日期：2026-11-28
> 范围：除 place 外的 17 类 KU
> 映射：`same-type-dedup-2026-11-28.json`

## 一、范围

按 `(type, 标题基名)` 归组，排除 place、纯数字基名和泛称：

- 322 组同名同类型
- 合并 **432 张**重复卡
- 另合并 1 组跨类型占位：`宣传` procedure → term

合并类型：

| 类型 | 合并数 |
|---|---:|
| term | 105 |
| polity | 63 |
| movement | 60 |
| procedure | 53 |
| publication | 43 |
| institution | 31 |
| person | 30 |
| event | 23 |
| period | 14 |
| work | 6 |
| genre | 2 |
| series | 2 |

## 二、规则

- 优先保留非占位、sources+relations 更多的卡。
- 已知异体/OCR 显式指定保留：`william-blake`、`wassily-kandinsky`、`hermann-muthesius`、`joseph-stalin`、`yanagi-soetsu`、`francois-boucher`、`walter-gropius`、`wright-brothers`。
- 排除危险组：
  - `巴黎世界博览会`（不同年份）
  - `《导言》`、`《公报》`、`《青年》`、`《美国》`、`《日本》`、`《现代艺术》` 等泛名
  - `《重思设计思维》` Part I/II
- 若保留卡本身仍是占位标题，至少去掉 `（chNN-*）` / `（20xx-*）`，改为基名。

## 三、结果

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| KU 总数 | 10,079 | **9,646** |
| relation-index 总边 | 19,022 | **18,251** |
| 孤立单元 | 1,723 | **1,675** |
| `duplicate_titles` | 0 | **0** |
| `cross_type_same_name` | 122 | **120** |
| `title_format` | 446 | **549** |

`title_format` 上升是因为部分保留卡从占位标题改成纯中文基名，仍缺规范英文；属于标题风格债务，不是重复。

## 四、验证

- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 9,646/9,646 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 五、说明

- 不合并不同年份/期次的博览会、Part I/II、泛名《导言》《公报》等。
- 保留卡继承来源、关系、别名；引用已重定向。
- 剩余 `cross_type_same_name` 120 组仍多为公司/产品、机构/事件等不同对象。

## 六、文件

- 脚本：`05-scripts/merge_same_type_duplicates.py`
- 映射：`04-processing/reports/same-type-dedup-2026-11-28.json`
