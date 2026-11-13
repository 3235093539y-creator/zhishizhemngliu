# 证据模型

> 证据收集与写回以 [`../.agents/skills/03-verification/verify/SKILL.md`](../.agents/skills/03-verification/verify/SKILL.md) 为准。核心是两阶段：`collect → evidence JSONL → apply`。

## 四个子文件

| 文件 | 内容 |
|---|---|
| [`05-evidence-record.md`](05-evidence-record.md) | 证据 9 列 |
| [`05-claim-scope.md`](05-claim-scope.md) | claim_scope 五级 |
| [`05-independence.md`](05-independence.md) | 独立性分组 |
| [`05-status-derivation.md`](05-status-derivation.md) | 状态派生 |

## 基本原则

1. **页面存在 ≠ 验证通过**；QID 存在 ≠ `externally_verified`；API success ≠ 知识成立。
2. collect 阶段只产出 evidence，禁止直接改 KU。
3. apply 阶段才允许更新 `last_verified`、`updated`、`evidence_status`、`verification_level` 与正文“验证状态”。
4. 单一 evidence 不能把 `confidence` 提升到 `high`；`entity_identity_only` 不能单独把 `consensus` 提升到 `confirmed`。
5. `source_count` 从实际绑定且去重的来源派生，不自动递增。
6. 无数据要记录为 `no_wikipedia_page` / `no_wikidata_qid` / `external_not_found`，不删除、不否定 KU。
7. L7 模型内部知识只能作 `source_backed` 或 `model_supported`，不等于外部核实。

## 语义判读三件套

| 文件 | 粒度 | 存什么 |
|---|---|---|
| `_review.yml` | 证据行级 | evidence_id → claim_ids / stance / support_review |
| `_claim_reviews.jsonl` | 陈述句级 | claim_id → outcome（supported/partial/unsupported/unverifiable） |
| `_support_bundles.yml` | 组合级 | claim_id → 多证据合证 + 各自角色 |

规则：审阅完成 ≠ 支持成立。partial / unsupported / unverifiable 仍须修订或补证。
