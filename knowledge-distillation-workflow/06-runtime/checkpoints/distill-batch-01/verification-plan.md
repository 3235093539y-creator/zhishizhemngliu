# 高价值验证批次规划

- 目标：120 个 KU
- Checkpoint：3 个，每个 50 个
- 必须条件：同时为 `single_source` 与 `tentative`。
- 类型范围：全部 KU 类型。
- 排序信号：低置信、活跃候选关联、关系度、source-backed 优先。
- 语义边界：本规划器不收集证据、不裁决事实、不改变 KU 状态。

## 类型分布

| 类型 | 数量 |
|---|---:|
| `events` | 9 |
| `institutions` | 14 |
| `persons` | 35 |
| `places` | 6 |
| `polities` | 3 |
| `procedures` | 1 |
| `publications` | 23 |
| `terms` | 16 |
| `works` | 13 |

## Topic 候选

| Topic | 维度 | 批次目标 | 全部成员 |
|---|---|---:|---:|
| `topics/design-under-political-economy.md` | E | 26 | 79 |
| `topics/design-history-institutionalization.md` | A | 19 | 26 |
| `topics/print-and-exhibition-culture.md` | D | 8 | 54 |
| `topics/design-definition-boundary.md` | B | 7 | 8 |
| `topics/margolin-global-design-history-project.md` | A | 3 | 8 |
| `topics/chinese-reception-of-global-design-history.md` | A | 2 | 6 |
| `topics/humanity-civilization-and-culture.md` | B | 2 | 6 |
| `topics/materials-tools-and-techniques.md` | C | 1 | 22 |

## Checkpoint

| Checkpoint | 排名范围 | 数量 |
|---:|---:|---:|
| 1 | 1–50 | 50 |
| 2 | 51–100 | 50 |
| 3 | 101–120 | 20 |
