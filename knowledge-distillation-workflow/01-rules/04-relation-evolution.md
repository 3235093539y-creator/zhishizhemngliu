# 候选关系池

## 入池条件

出现以下情况时，不临时新增正式谓词，先入候选关系池：

- 现有谓词无法表达真实角色；
- 同一新关系在 ≥2 张卡出现；
- 关系方向或 domain/range 不明确；
- 来源只给出弱关联（共现、同章、同主题）。

## 转正门槛

- 同类候选 ≥5 条，或跨 3 个独立来源；
- 能写清 domain、range、方向、反义谓词与允许的角色；
- 不与现有谓词重复或包含；
- 经关系治理复核。

## 记录位置

候选池记入工作包（`06-runtime/automation/<work-package>/`），不直接写入 `predicates.yml`。转正时：

1. 修改上游 `../.agents/skills/01-intake/ingest/references/relation-types.yml`；
2. 同步 `predicates.yml`；
3. 更新 `04-relations.md` 的规则说明；
4. 对已有关系做 dry-run，确认无冲突再迁移。
