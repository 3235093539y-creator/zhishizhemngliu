# 类型演化

> 迁移记录见 [`../06-runtime/governance/taxonomy-migration-map.json`](../06-runtime/governance/taxonomy-migration-map.json)。

## 允许的演化

| 情形 | 处理 |
|---|---|
| 新类型出现 | 先入 Other/候选池；攒够同类且语义独立，才评估提升 |
| 新子类出现 | 先入字段候选池；≥5 个对象或跨 3 来源再评估 |
| 旧子类废弃 | 映射到 canonical 值，保留 legacy 读取；不改历史 KU |
| 类型合并/拆分 | 先写迁移映射，dry-run + audit，再逐类迁移 |
| 单个案例无法归类 | 用 `other` 或 `defer`，不临时新增类型/子类 |

## 现行 17 类

9 基础类 + 8 边界提升类（`carrier`、`device`、`period`、`movement`、`genre`、`symbol`、`series`、`infrastructure`）。

## legacy 说明

- `event.movement` → `movement.design_movement`（或 `movement`）。
- `place.design_institution/museum/school` → `institution`。
- `place.political_entity` → `polity`。
- `work.carrier` → `carrier`；`work.machine/tool/vehicle/weapon` → `device`；`work.logo` → `symbol`；`work.infrastructure` → `infrastructure`。
- `term.period` → `period`；`term.design_movement/style/school_of_thought` → `movement`；`term.symbol_type/brand` → `symbol`；`term.series` → `series`；`term.genre` → `genre`。

## 原则

演化是“先记录、后迁移、可回滚”；不删除历史，不把候选当成已登记类型。
