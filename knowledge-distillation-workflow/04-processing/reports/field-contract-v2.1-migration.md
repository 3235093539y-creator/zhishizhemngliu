# KU 字段规范 v2.1 迁移报告

> 日期：2026-11-11
> 规范：`01-rules/02-fields.md` v2.1、`01-rules/02-fields.schema.yml`
> 机检契约：`.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md` v2.1
> 变更集：`04-processing/reports/field-migration-v2.1.json`

## 一、范围

- 对象：`03-knowledge/units/**/*.md` 下 253 个 KU。
- 只改字段名、字段值与正文 bullet 名；不改章节正文语义、不改关系、不改层级归属。
- 迁移脚本：`05-scripts/migrate_ku_fields.py`（默认 dry-run，`--apply` 写入，幂等）。

## 二、字段映射与执行量

| 弃用字段 | 替代字段 | 替换处数 |
|---|---|---:|
| `name_original_language` | `language_original` | 20 |
| `title_original_language` | `language_original` | 32 |
| `title_zh` | `name_zh` | 32 |
| `term_zh` | `name_zh` | 36（frontmatter 18 + 正文 bullet 18） |
| `academic_translation_status` | `translation_status` | 18 |
| `language_original` 值 `English` / `中文` | `en` / `zh` | 40 |
| **合计** | | **178 处 / 110 个文件** |

另有 5 个 place 卡把重复的 `modern_name` 从 frontmatter 移除，保留正文 `## 核心内容` 中的同值字段（`berlin`、`dessau`、`frankfurt-am-main`、`shanghai`、`weimar`）。

## 三、验证

| 检查 | 结果 |
|---|---|
| KU 总数 | 253（不变） |
| 12 机械必填覆盖 | 253/253，`required_field_missing=0` |
| 弃用字段 | 0 |
| `source_count` 与去重来源不符 | 0 |
| 非法日期格式 | 0 |
| 非法枚举（type / evidence_status / verification_level / translation_status） | 0 |
| 未知顶层字段 | 0 |
| 重复 YAML 键 / YAML 解析失败 | 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| `pytest tests/test_field_contract.py tests/test_governance_state_honesty.py` | 10 passed |
| 迁移脚本二次运行 | 0 文件、0 变更 |

## 四、同步文件

- `01-rules/02-fields.md`、`01-rules/02-fields.schema.yml`、`01-rules/02-content-fields.md`、`01-rules/README.md`、`01-rules/03-content.md`、`01-rules/08-quality.md`、`01-rules/00-十七类知识元细分通用规则.md` §16。
- `.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md` v2.1、`body-template.md` v4.1、`taxonomy.md`。
- `05-scripts/audit_repo.py`、`build_translation_index.py`、`pre_commit_check.py`、`migrate_ku_fields.py`；`.agents/settings.json`。
- `06-runtime/automation/build_*.py` 4 个历史生成器。
- 派生文件：`03-knowledge/quality/translation-index.yml`（152 条）、`06-runtime/state/current-health.json`、`06-runtime/governance/governance-backlog.md`、`06-runtime/state/generated-projections-manifest.json`。
- 版本入口：`AGENTS.md`、`README.md`、`pyproject.toml` → v1.2.1；升级记录追加 v7.2。

## 五、剩余内容债务（不在本轮范围）

1. **层级字段**：119/253 个 KU 缺 `primary_dimension` / `primary_theme` / `topic_memberships`；需要逐条语义归属，不能机械推断。
2. **17 类正文专有字段**：各类均有缺口（如 publication 240 个字段位、person 179 个字段位），属内容债务，脚本只统计不判错。
3. **翻译覆盖**：works 9/18、publications 8/30、terms 11/31 有 `*_original`；institutions 12/32 缺原文名；terms 全部缺 `language_original`。
4. **空来源卡**：6 个 KU 为 `sources: []`、`source_count: 0`、`evidence_status: unverified`（4 个 procedure、2 个 series）。
5. **`genre` 类型**：仍为 0 个 KU。

## 六、回归

```bash
cd knowledge-distillation-workflow
uv run python 05-scripts/audit_repo.py --strict --summary
uv run python 05-scripts/pre_commit_check.py
uv run --extra dev python -m pytest tests/test_field_contract.py tests/test_governance_state_honesty.py -q
```

已知既有失败（与字段迁移无关，源于 KDS 目录重命名后测试仍用 `scripts/` 路径）：`test_build_isolated_unit_ledger.py` 1 项、`test_audit_rule_drift.py` 1 项、`test_build_relation_index.py` 2 项、`test_plan_relation_candidates.py` 2 项。
