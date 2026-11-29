# 模糊边界知识元审计

> 日期：2026-11-29
> 范围：9552 个 KU；跨类型同名/近义组 8。
> 只读审计；不合并、不改类型。

## 摘要

- publication/term：**4** 组
- institution/publication：**2** 组
- movement/publication：**2** 组

## 建议动作

- `disambiguate`：**8** 组

## 分组清单

| 名称 | 类型 | slugs | 建议 | disambiguation |
|---|---|---|---|---|
| 包豪斯（Bauhaus） | institution/publication | bauhaus / bauhaus-2 | disambiguate | 有 |
| 纽约时报（New York Times） | institution/publication | new-york-times / new-york-times-2 | disambiguate | 有 |
| 后现代主义（postmodernism） | movement/publication | postmodernism / post-modernism | disambiguate | 有 |
| 文化研究（cultural studies） | movement/publication | cultural-studies-3 / cultural-studies | disambiguate | 有 |
| 《工业设计》（Industrial Design） | publication/term | industrial-design / industrial-design-2 | disambiguate | 有 |
| 《编码，解码》（“Encoding, Decoding”） | publication/term | encoding / encoding-2 | disambiguate | 有 |
| 《设计专长》（Design Expertise） | publication/term | design-expertise / design-expertise-2 | disambiguate | 有 |
| 《设计参与》（Design Participation） | publication/term | design-participation / design-participation-2 | disambiguate | 有 |

## 说明

- `merge_to_movement`：movement/term 同指，建议保留 movement。
- `review_procedure_vs_term`：procedure 是可执行方法，term 是概念名；需按原文侧重裁决。
- `disambiguate`：不同对象共用名称，应补 `disambiguation`，不合并。
- `review_place_polity`：地理区域与政体，保留双卡并互相指向。
