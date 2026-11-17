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
| `events` | 10 |
| `institutions` | 26 |
| `persons` | 23 |
| `places` | 12 |
| `polities` | 3 |
| `procedures` | 4 |
| `publications` | 12 |
| `terms` | 17 |
| `works` | 13 |

## Topic 候选

| Topic | 维度 | 批次目标 | 全部成员 |
|---|---|---:|---:|
| `topics/print-and-exhibition-culture.md` | D | 47 | 1017 |
| `topics/industrial-production-and-craft.md` | C | 34 | 3474 |
| `topics/design-under-political-economy.md` | E | 32 | 1516 |
| `topics/design-history-institutionalization.md` | A | 6 | 151 |
| `topics/design-definition-boundary.md` | B | 5 | 112 |
| `topics/empires-colonies-and-nation-states.md` | E | 1 | 30 |
| `topics/humanity-civilization-and-culture.md` | B | 1 | 6 |

## Checkpoint

| Checkpoint | 排名范围 | 数量 |
|---:|---:|---:|
| 1 | 1–50 | 50 |
| 2 | 51–100 | 50 |
| 3 | 101–120 | 20 |
