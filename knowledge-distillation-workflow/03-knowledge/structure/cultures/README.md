# structure/cultures

L5 考古学/区域文化节点目录。文化不是 KU；它是可以包含多个知识元、并与政体/地点交叉的解释结构。

## 定义

文化是区域/遗址群尺度、较短时段的共同物质遗存组合，通常以以下标志中的多项来界定：

- 陶器
- 葬俗
- 工具
- 建筑
- 装饰母题

文化可以跨政体，不等于国家或文明；文明可以包含文化，文化不能自动升级为文明。

## 必填字段

```yaml
node_type: culture
title: 中文名（English Name）
name_en: English Name
parent_civilization: civilizations/<...>.md   # 优先
parent_theme: <theme_code>                    # 无文明归属时的回退
primary_domain: <domain-slug>
primary_dimension: <dimension-code>
period_active: "起止时间"
culture_type: archaeological | regional | ethnic
defined_by: [pottery, burial, tools, architecture, motifs]
sources: []
confidence: low | medium | high
consensus: confirmed | disputed | tentative
```

`parent_civilization` 与 `parent_theme` 至少填写一个。

## 可选字段

```yaml
culture_code: <稳定代码>
located_in: places/<place>.md
overlaps_with_polities: [polities/<...>.md]
predecessor: [cultures/<...>.md]
successor: [cultures/<...>.md]
```

## 边界

- 只收考古学/区域文化；文明综合体 → `civilizations/`。
- 单一政权/帝国/城邦 → `polities/`（KU）。
- 王朝/时期 → `terms/`（KU）。
- 纯地理区域 → `places/`（KU）。
- 不把单一遗址直接升级为文明；不把现代族群边界自动回溯为古代文化边界。

## 文件命名

英文小写、短横线、无 `-culture` 后缀，例如 `yangshao-culture.md`、`uruk-culture.md`。
