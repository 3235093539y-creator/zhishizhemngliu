# 01-rules · 知识蒸馏规则契约层

> 本目录是 COPYS 工作流的规则层。字段规范以本目录 `02-fields.md` 为完整语义落点；其他主题仍以现有权威文档为准，冲突时以下列顺序回查。

## 权威顺序

1. **字段与存储（语义）**：`02-fields.md` v2.1（机读镜像 `02-fields.schema.yml`）
2. **具体分类判定**：`00-十七类知识元细分通用规则.md`（17 类、边界、例举）
3. **类型与子类**：`../01-domain/taxonomy-registry.md` v7.0
4. **受控谓词**：`predicates.yml`（镜像 `../.agents/skills/01-intake/ingest/references/relation-types.yml`）
5. **技能流程**：`../.agents/skills/**/SKILL.md`
6. **机检必填契约**：`../.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md` v2.1，只保留脚本硬校验的 12 个机械必填字段

## 文件索引

| 想了解 | 去读 |
|---|---|
| 八条总原则 | [`00-principles.md`](00-principles.md) |
| 17 类定义 | [`01-taxonomy.md`](01-taxonomy.md) |
| 边界判定 | [`01-boundary.md`](01-boundary.md) |
| 受控子类 | [`01-sub-types.md`](01-sub-types.md) |
| 类型演化 | [`01-evolution.md`](01-evolution.md) |
| 认识论角色 | [`roles.md`](roles.md) |
| 准入四问 | [`admission.md`](admission.md) |
| 字段规范（完整） | [`02-fields.md`](02-fields.md)、[`02-fields.schema.yml`](02-fields.schema.yml) |
| 17 类正文专有字段 | [`02-content-fields.md`](02-content-fields.md) |
| 内容写法 | [`03-content.md`](03-content.md) |
| 关系与谓词 | [`04-relations.md`](04-relations.md)、[`predicates.yml`](predicates.yml) |
| 候选关系池 | [`04-relation-evolution.md`](04-relation-evolution.md) |
| 证据模型 | [`05-evidence.md`](05-evidence.md) |
| 证据 9 列 | [`05-evidence-record.md`](05-evidence-record.md) |
| 证据范围五级 | [`05-claim-scope.md`](05-claim-scope.md) |
| 独立性分组 | [`05-independence.md`](05-independence.md) |
| 状态派生 | [`05-status-derivation.md`](05-status-derivation.md) |
| 知识发现五层 | [`06-discovery.md`](06-discovery.md) |
| 涌现与候选池 | [`06-emergence.md`](06-emergence.md) |
| 休眠与复活 | [`06-dormancy.md`](06-dormancy.md) |
| 工作流 | [`07-pipeline.md`](07-pipeline.md) |
| 质量门禁 | [`08-quality.md`](08-quality.md) |
| 详细 17 类规则 | [`00-十七类知识元细分通用规则.md`](00-十七类知识元细分通用规则.md) |

## 17 类口径

`person`、`institution`、`place`、`polity`、`work`、`publication`、`term`、`procedure`、`event`、`carrier`、`device`、`period`、`movement`、`genre`、`symbol`、`series`、`infrastructure`。

前 9 类为基础类；后 8 类为边界提升类。文明、文化、家族、建筑空间等不是 KU 类型：文明/文化是 structure node；家族作为群体归 `term(group)`；建筑空间归 `work(architecture/interior)`（或按参考包口径归 `place.building`，以本项目规则为准）。

## 边界声明

本目录是规则阅读层，不是已建 KU、不是 claim、不是 verified。所有示例均为判定示意，不构成事实核实。
