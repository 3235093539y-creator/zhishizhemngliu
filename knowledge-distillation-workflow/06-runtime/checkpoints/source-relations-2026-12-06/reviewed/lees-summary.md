# Lees & Maffei 两篇来源关系复核小结

日期：2026-12-06
输入窗口：`source-relations-2026-12-06/` 下 2013、2009 两篇，各 40 段。
输出：`reviewed/lees.jsonl`（仅通过条目）。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | created_by | associated_institution | located_at |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2013-lees-maffei-huppatz-why-design-history | 40 | 12 | 10 | 3 | 0 | 1 | 8 |
| 2009-lees-maffei-production-consumption-mediation | 40 | 16 | 13 | 13 | 1 | 2 | 0 |
| 合计 | 80 | 28 | 23 | 16 | 1 | 3 | 8 |

通过窗口：

- 2013：L87、L85、L95、L105、L25、L33、L99、L27、L89、L97（共 10 段）。
- 2009：L217、L205、L15、L111、L57、L101、L79、L257、L253、L63、L47、L49、L109（共 13 段）。

同一条三元组 `david-raizman -> history-of-modern-design` 在两篇中各出现一次，分别保留，因为证据与出处不同。

## 类型分布（合计）

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| authored_by | publication → person | 16 | 以“X's《著作》”或“X published《著作》”的所有格/谓语直接确认 |
| located_at | institution → place | 8 | 机构—地点以同位语、括号或“in + 地名”直接给出 |
| associated_institution | person → institution | 3 | “Sorbonne Professor”“MoMA curator”“ex-Director of ...”直接任职表述 |
| created_by | work → person | 1 | “Gilbert Rohde's Design for Living Interior” |
| published_by / occurred_at / influenced | 0 | 窗口内无同时具备双方 slug 与明确谓词的条目 |

## 拒绝原因（按窗口计）

### 2013 篇（40 窗口中拒绝 30）

| 原因 | 窗口数 |
|---|---:|
| 泛论/背景陈述，无可抽取的实体关系谓词 | 17 |
| 提及学者或著作，但作者/作品 slug 缺失或仅有年份引文 | 10 |
| 仅并列列举人物，无关系表述 | 2 |
| slug 歧义或实体无法确认（如 `aeg-3`） | 1 |

### 2009 篇（40 窗口中拒绝 27）

| 原因 | 窗口数 |
|---|---:|
| 泛论/背景陈述，无可抽取的实体关系谓词 | 10 |
| 提及学者或著作，但作者/作品 slug 缺失、未具名或脚注仅缩写 | 12 |
| 编辑文集（edited by），不符合 authored_by | 3 |
| slug 歧义或实体不确定（Kopytoff 文集、Thackara/Baudrillard 缺 slug） | 2 |

## 典型未采纳项

- `Pevsner's Pioneers of Modern Design`：仅有 `modern-design` 与截断 `pevsner`，作品 slug 不明确。
- `Karen Harvey` 编《History and Material Culture》、`Aynsley/Forde` 编《Design and the Modern Magazine》、`Guba` 编《The Paradigm Dialog》：均为编辑关系，非 authored_by。
- `V. Margolin`：slug 为截断的 `v-margolin`，且与 `victor-margolin` 重复，按规则拒绝。
- `Igor Kopytoff` 的 “cultural biography of things”：`biographies-of-things` 可能指概念而非该文，存疑拒绝。
- `Terry Smith` 的 “Pure Modernism, Inc”：`pure-modernism` 可能为概念/思潮，存疑拒绝。
- 大量段落仅出现人名与年份（如 Kikuchi、Fallan、Walker、Julier 等）而无具名著作或明确关系谓词，一律不抽。
