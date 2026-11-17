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
| `events` | 8 |
| `institutions` | 13 |
| `persons` | 25 |
| `places` | 4 |
| `polities` | 5 |
| `procedures` | 5 |
| `publications` | 23 |
| `terms` | 24 |
| `works` | 13 |

## Topic 候选

| Topic | 维度 | 批次目标 | 全部成员 |
|---|---|---:|---:|
| `topics/industrial-production-and-craft.md` | C | 37 | 123 |
| `topics/print-and-exhibition-culture.md` | D | 35 | 140 |
| `topics/design-under-political-economy.md` | E | 21 | 100 |
| `topics/design-history-institutionalization.md` | A | 14 | 37 |
| `topics/design-definition-boundary.md` | B | 9 | 20 |
| `topics/empires-colonies-and-nation-states.md` | E | 1 | 30 |
| `topics/margolin-global-design-history-project.md` | A | 1 | 8 |
| `topics/chinese-reception-of-global-design-history.md` | A | 1 | 6 |
| `topics/humanity-civilization-and-culture.md` | B | 1 | 6 |

## Checkpoint

| Checkpoint | 排名范围 | 数量 |
|---:|---:|---:|
| 1 | 1–50 | 50 |
| 2 | 51–100 | 50 |
| 3 | 101–120 | 20 |
