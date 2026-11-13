# 03-knowledge · 交接物

> 下游读本目录；本目录只放知识交付物与派生投影，不放来源原文、处理过程或脚本。已从源项目迁移：253 个 KU、529 条关系、18 个结构节点；派生索引见 `units/_index.json`、`structure/_index.json`、`relations.json`、`graph.json`。

## 目录职责

| 目录/文件 | 职责 |
|---|---|
| `units/` | 17 类知识卡；一类型一文件夹；`_index.json` 为派生索引 |
| `evidence/` | 行级证据表与判读文件（`_review.yml`、`_claim_reviews.jsonl` 等） |
| `quality/` | registry / index / verification-log / conflicts（claim、relation、translation、verification） |
| `structure/` | 结构节点：domains / dimensions / themes / civilizations / cultures / topics |
| `external/` | Wikipedia / Wikidata 全文缓存（本副本为空） |
| `relations.json` | 关系投影占位（源：`quality/relation-index.yml`） |
| `graph.json` | 图谱投影占位（源：`../06-ui-preview/knowledge-graph-data.json`） |
| `graph.html` | 转发到 `../06-ui-preview/knowledge-graph.html` 的交接页 |

## 17 类 KU

`person`、`institution`、`place`、`polity`、`work`、`publication`、`term`、`procedure`、`event`、`carrier`、`device`、`period`、`movement`、`genre`、`symbol`、`series`、`infrastructure`。

文明/文化是 `structure/` 节点；建筑归 `units/works/`；概念归 `units/terms/`；政治实体归 `units/polities/`。

## 迁移说明

- 本副本已迁移源项目的 KU、关系、结构与图谱数据；`evidence/` 与 `external/` 仍为空脚手架，待后续证据登记。
- 派生文件由脚本/输出层重建，不作为权威事实源。
- 正式字段、类型、子类、证据与状态规则见 `../01-rules/`。
