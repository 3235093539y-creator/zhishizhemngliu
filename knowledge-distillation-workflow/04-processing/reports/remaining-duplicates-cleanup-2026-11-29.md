# 剩余重复清理报告

> 日期：2026-11-29
> 依据：`semantic-duplicate-audit-2026-11-29.json` 的 12 组同类型同名组

## 一、处理

| 类型 | 组数 | 处理 |
|---|---:|---|
| 真重复（不同中文译名/写法） | 9 | 合并 |
| 假重复（不同时期） | 4 | 补 `name_en` |

真重复示例：

- 计算机 / 电脑 → `computer-2`
- 电视 / 电视机 → `television-3`
- 1851 年伦敦大展览 / 万国工业品博览会 → `great-exhibition`
- 因特网 / 互联网 → `internet-2`
- 维多利亚时期 / 维多利亚时代 → `victorian-era`
- 布鲁耶 / 布劳耶钢管椅 → `breuer-tubular-steel-chair`
- 里特维特 / 里特维尔德椅子 → `rietveld-chair`
- 瑟耐特 / 托内椅 → `thonet-chair`
- `late-3` / `late-7`（20 世纪后期）
- `the-3` / `the-4`（1970 年代）

补 `name_en` 的时期卡：

- `early` → early 20th century
- `early-2` → first half of the 20th century
- `late-3` → late 20th century
- `late-6` → late 1970s to early 1980s
- `late-8` → late 1990s
- `th` → 19th-20th century
- `th-2` → 16th-18th century
- `the-4` → 1970s
- `the-5` → 21st century
- `the-9` → 1960s-1970s

## 二、跨类型同名

- 按标题 + `name_en` 并集重新扫描
- 对 183 张仍缺消歧的卡补 `disambiguation`
- 166 组跨类型同名均有消歧，不再合并

## 三、结果

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| KU 总数 | 11,696 | **11,686** |
| 同类型同 `name_en` 组 | 12 | **0** |
| `cross_type_same_name` | 166 | 166（全部已消歧） |
| relation-index 总边 | 21,794 | **21,780** |
| 孤立单元 | 1,992 | **1,989** |
| `title_format` | 593 | 593 |

## 四、验证

- `duplicate_titles` 0
- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 11,686/11,686 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 五、剩余

- `cross_type_same_name` 166 组：公司/产品、机构/事件、出版物/概念等不同对象，保留区分。
- `title_format` 593 条：标题风格债务，不是重复。

## 六、说明

- 同类型同 `name_en` 组已归零。
- 跨类型同名通过 `disambiguation` 保留，不再为了“零重复”强行合并不同对象。
