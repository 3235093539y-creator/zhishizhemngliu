# Domain Workflow Overrides

本文件只保存“世界设计史”实例的领域级覆盖规则。通用 workflow、编码执行、system-upgrade 与 Git 规则分别由 `.agents/pipeline.md`、相关 Skill 和治理 reference 定义，不在这里复制。

## 一、对象与层级

1. 当前基础对象为 **17 类 KU（9 基础 + 8 边界提升）**、6 类 structure node 与 assertion/evidence 层；能用 `sub_type` 表达的问题优先不晋升为新类型，边界提升须经用户明确批准。
2. canonical hierarchy 为 `domain -> dimension -> theme -> civilization -> culture -> topic -> KU`。
3. 当前 Level 1 是“世界设计史”；A–E 是 Level 2 维度，不是五个 domain。
4. A.1/B.2 等稳定代码是 Level 3 Theme；Civilization 是 Level 4 文明综合体，Culture 是 Level 5 考古学/区域文化，Topic 是 Level 6 可研究问题，KU 可以通过多个 `topic_memberships` 支持多个 Topic。
5. Cluster 是带 `target_level`、`scope` 与 `basis` 的发现候选，可以跨任意层级，但不是 structure node。
6. 新 KU 或重构 KU 必须能映射完整七级字段；历史 KU 只能通过语义分批审查回填。
7. `polity` 是 2026-11-04 经用户确认正式晋升的第 9 类，不适用“先用 sub_type”的默认约束；政权归 `polity`，领土/首都归 `place`，王朝/时期仍归 `term`。
8. v7.0 保留 8 个语义独立的边界提升类（`carrier`、`device`、`period`、`movement`、`genre`、`symbol`、`series`、`infrastructure`）；v6.0 的其余 9 个候选类（`type_name`、`architecture`、`knowledge_system`、`social_group`、`political_entity`、`organization`、`regime`、`assertion`、`civilization_entity`）降回 sub_type/旧 type。本轮只加类型与目录，不迁移现有 KU。
8. `civilization` 与 `culture` 是 2026-11-04 正式晋升的结构节点类型，不是 KU；文明可包含文化，文化不能自动升级为文明；主干预 `parent_*` 字段，跨切面关系才用 `part_of` / `located_at` / `overlaps_with`。

## 二、候选与冲突

1. 新来源使用 compact-v4；历史 legacy 包只读保留，不作为新任务模板。
2. 每个候选必须检索现有 KU、claim、relation 和权威索引，识别既有目标、潜在重复与潜在冲突。
3. 重复/冲突筛查是候选决策的一部分；完整 `reconcile` 仅由可复现冲突信号触发。
4. 无法归类的对象进入 type、dimension、topic 或其他相应候选账本，不得直接扩张正式 taxonomy。

## 三、维度演化

1. 先判断新知识是否可由现有 Topic 承载，再考虑新增 Topic；多个 Topic 形成稳定问题群时新增 Theme，最后才考虑新增 Dimension 或 Domain。
2. 新维度候选至少需要 5 个不可归类 KU，或至少 2 个长期跨 Theme 且无法由现有结构解释的成熟 Theme。
3. 新维度至少能稳定组织 2 个 Theme；每个 Theme 至少具有可操作 Topic 与可审查 KU/claim/evidence 支撑。
4. 正式变更必须记录 evidence、boundary test、hierarchy impact、迁移映射和 unresolved items。

## 四、状态诚实

1. health、backlog、hooks 与脚本输出只是运行信号，不替代语义阅读、类型判断、冲突裁决或层级挂载。
2. 覆盖证明、候选决策、正式写回、知识成熟度和 output file-back 必须分别记录。
3. 当前层级挂载缺口是研究债务；不得用自动分类或健康满分掩盖。
