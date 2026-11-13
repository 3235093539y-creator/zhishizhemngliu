# structure/civilizations

L4 文明综合体节点目录。文明不是 KU；它是可以包含多个文化、政体、朝代和知识元的解释结构。

## 定义

文明是大型、跨区域、长时段的“制度—城市—文字—国家”综合体，通常以以下标志中的多项来界定：

- 城市
- 文字
- 国家/政体
- 社会分层
- 复杂经济
- 大型公共工程

## 必填字段

```yaml
node_type: civilization
title: 中文名（English Name）
name_en: English Name
parent_theme: <theme_code>
primary_domain: <domain-slug>
primary_dimension: <dimension-code>
period_active: "起止时间"
defined_by: [city, writing, state, social_stratification, complex_economy, monumental_works]
sources: []
confidence: low | medium | high
consensus: confirmed | disputed | tentative
```

## 可选字段

```yaml
civilization_code: <稳定代码>
located_in: places/<place>.md
predecessor: [civilizations/<...>.md]
successor: [civilizations/<...>.md]
```

## 边界

- 只收文明综合体；单一考古学文化 → `cultures/`。
- 单一政权/帝国/城邦 → `polities/`（KU）。
- 王朝/时期 → `terms/`（KU）。
- 纯地理区域 → `places/`（KU）。
- 文明可以包含文化；文化不能自动升级为文明。
- 不把现代国家边界自动回溯为古代文明边界。

## 文件命名

英文小写、短横线、无 `-civilization` 后缀，例如 `ancient-egypt.md`、`mesopotamian-civilization.md`。
