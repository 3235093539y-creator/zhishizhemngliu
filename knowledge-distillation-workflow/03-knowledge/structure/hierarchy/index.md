# Hierarchy Index

层级知识体系 v1.0.0
version: 1.0.0
date: 2026-11-10

## Canonical Spine

```text
Level 1  domain
Level 2  dimension
Level 3  theme
Level 4  civilization
Level 5  culture
Level 6  topic
Level 7  knowledge unit (KU)
```

## Directory Authority

| Level | node_type | Directory |
|---|---|---|
| 1 | `domain` | `structure/domains/` |
| 2 | `dimension` | `structure/dimensions/` |
| 3 | `theme` | `structure/themes/` |
| 4 | `civilization` | `structure/civilizations/` |
| 5 | `culture` | `structure/cultures/` |
| 6 | `topic` | `structure/topics/` |
| 7 | KU | `03-knowledge/units/` |

## Parent Fields

- `civilization.parent_theme`
- `culture.parent_civilization`（优先）或 `culture.parent_theme`（回退）
- `topic.parent_culture`（优先）或 `topic.parent_theme`（回退）
- `KU.topic_memberships`

Cluster 是 discovery candidate，不是结构节点，不进入本索引。
