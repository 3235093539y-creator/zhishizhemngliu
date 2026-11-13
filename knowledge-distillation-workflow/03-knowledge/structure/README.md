# structure/ · 知识结构节点

> 结构节点不是 KU。当前结构：1 domain、5 dimensions、5 themes、7 topics；civilizations / cultures 暂为 0。`_index.json` 为派生索引。

## 七级链

```text
domain → dimension → theme → civilization → culture → topic → KU
```

| 层 | 目录 | 说明 |
|---|---|---|
| Domain | `domains/` | 总问题域 |
| Dimension | `dimensions/` | 分析轴 |
| Theme | `themes/` | 稳定问题群 |
| Civilization | `civilizations/` | 文明综合体（结构节点） |
| Culture | `cultures/` | 考古学/区域文化（结构节点） |
| Topic | `topics/` | 可研究、可回答的具体问题 |
| KU | `../units/` | 知识元，通过 `topic_memberships` 多对多挂载 |

## 规则

1. KU 不放进结构目录；结构节点只承载层级与问题。
2. 一个 KU 可以属于多个 Topic；层级重叠交叉，不是树状排他。
3. Cluster 是发现候选，不是 structure node，不自动晋升。
4. 结构变化先入候选池，经语义推理再 materialize。
5. `_index.json` 由 `05-scripts/build_runtime_index.py` 等重建，不手工维护。
