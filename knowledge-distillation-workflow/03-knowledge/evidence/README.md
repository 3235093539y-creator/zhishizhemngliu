# evidence/ · 证据层

> 本目录存**行级证据表与判读记录**；`../quality/` 存 registry / index / verification-log。两者分工，不互相替代。

## 文件

| 文件 | 粒度 | 内容 |
|---|---|---|
| `_review.yml` | 证据行级 | `evidence_id` → `claim_ids` / `stance` / `support_review` |
| `_claim_reviews.jsonl` | 陈述句级 | `claim_id` → `outcome`（supported/partial/unsupported/unverifiable） |
| `_support_bundles.yml` | 组合级 | `claim_id` → 多证据合证 + 各自角色 |
| `_claim_history.jsonl` | 历史 | 失效判读归档 |
| `_relation_reviews.jsonl` | 关系门禁 | `verdict` / `reviewed` / 方法 / 依据 / 理由 |
| `<类型>/<slug>.md` | 卡片级 | 证据表（9 列） |

## 证据 9 列

```text
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
```

完整规则见 [`../../01-rules/05-evidence.md`](../../01-rules/05-evidence.md)、[`../../01-rules/05-evidence-record.md`](../../01-rules/05-evidence-record.md)、[`../../01-rules/05-claim-scope.md`](../../01-rules/05-claim-scope.md)、[`../../01-rules/05-independence.md`](../../01-rules/05-independence.md)、[`../../01-rules/05-status-derivation.md`](../../01-rules/05-status-derivation.md)。

## 边界

- collect 阶段只写 evidence，不改 KU；apply 走 `05-scripts/verify_apply_evidence.py`。
- 页面存在 ≠ 验证通过；QID 存在 ≠ `externally_verified`；API success ≠ 知识成立。
- 空文件/空列表表示本便携副本尚未登记证据，不代表已核实。
