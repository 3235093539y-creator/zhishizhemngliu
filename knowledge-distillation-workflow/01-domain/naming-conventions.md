# Naming Conventions v1.0

> 本文件定义仓库的目录、文件、Skill 与脚本命名规范。
> 所有新增与重构必须遵守。历史中文混名在后续迁移中逐步替换。

## 一、目录命名

```
数字前缀 + 英文主名（kebab-case）

根级:
  01-domain/        # 领域配置
  02-sources/       # 原始来源
  04-processing/    # 处理中间层
  03-knowledge/     # 知识库
  06-ui-preview/       # 输出产物
  06-runtime/       # 系统运行

Skill 阶段:
  00-coordination/
  01-intake/
  02-multisource/
  03-verification/
  04-relations/
  05-quality/
  06-growth/
  07-output/
  08-inspection/
  09-display/
```

**禁止**:
- 中文规则文件名
- 空格
- `phase` / `final` / `temp` / `old` / `new` 命名
- 阶段名和功能名混用

## 二、文件命名

统一 **kebab-case**。

```
correct: reading-ledger.md, claim-registry.yml, relation-governance.md
wrong:   Step6_Methodology_Report.md, old-settings.json, final-v2.md
```

## 三、Skill 命名

```
.agents/skills/<stage-id>-<stage-name>/<skill-name>/SKILL.md
.agents/skills/<stage-id>-<stage-name>/<skill-name>/references/<topic>.md

示例:
.agents/skills/00-coordination/system-upgrade/SKILL.md
.agents/skills/01-intake/ingest/SKILL.md
.agents/skills/01-intake/ingest/references/taxonomy.md
```

Skill 目录名使用 **英文 kebab-case**，不使用中文。触发词映射在 `AGENTS.md` 中维护。

## 四、Script 命名

| 前缀 | 含义 | 默认权限 |
|------|------|----------|
| `audit_*` | 只读审计/检查 | allow |
| `build_*` | 只读索引生成 | allow |
| `scan_*` | 只读扫描 | allow |
| `collect_*` | 证据收集 | confirm |
| `validate_*` | 只读校验 | allow |
| `apply_*` | 写回操作 | confirm/deny |
| `migrate_*` | 历史迁移（已完成） | deny |
| `repair_*` | 一次性修复（已完成） | deny |
| `backfill_*` | 一次性回填（已完成） | deny |
| `normalize_*` | 一次性规范化（已完成） | deny |

## 五、知识文件命名

```
Knowledge Unit: {slug}.md         # william-playfair.md
Structure Node:  {name}.md        # dimension-a.md
Claim Registry:  claim-registry.yml
Relation Index:  relation-index.yml
```

**禁止**:
- 在文件名中显式加 type 标签（如 `playfair-person.md`）
- 使用 `/` 连接独立概念
- 中文文件名

## 六、迁移规则

从中文混名迁移到英文时:
1. 先生成 `path-reference-map.md`
2. 逐目录移动（不一次全部迁移）
3. 全局 grep + replace 路径引用
4. 引用量最大的目录（`03-knowledge/`）放最后
5. 每步单独提交

## 七、Knowledge Unit 类型目录（taxonomy v7.0）

`03-knowledge/units/` 下固定 17 个类型目录，目录名用英文复数 snake_case：

```text
persons/ institutions/ places/ polities/ works/ publications/ terms/ procedures/ events/
carriers/ devices/ periods/ movements/ genres/ symbols/ series/ infrastructures/
```

- 前 9 个是基础类型；后 8 个是 §15.1 边界提升类（v7.0 保留的语义独立类）。
- 新目录不得与 `structure/civilizations/`、`quality/claim-registry.yml` 等现有路径重名。
- 类型目录与 frontmatter `type` 必须一一对应；见 `05-scripts/audit_repo.py` 的 `TYPE_DIR_MAP`。
