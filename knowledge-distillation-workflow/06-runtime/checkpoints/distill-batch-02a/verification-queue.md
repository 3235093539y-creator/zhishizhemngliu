# 置信度与证据状态审计

- 审查范围：03-knowledge/units/**/*.md
- 审查对象：448
- 优先级：P0=0，P1=6，P2=442，P3=0
- 状态边界：本审计未修改任何 KU 或状态字段。

## 原因分布

| 原因 | 数量 |
|---|---:|
| `low_or_missing_confidence` | 7 |
| `missing_verification_level` | 412 |
| `single_source` | 285 |
| `tentative_or_missing_consensus` | 448 |
| `unverified_evidence` | 6 |
| `zero_or_missing_source_count` | 4 |

## 边界

- 单来源、到期或字段缺失只产生复核信号，不自动降级或晋升。
- Topic membership 是组织关系，不是新的独立证据。
- 本次范围未发现同时缺少 relation、primary_theme 与 topic_memberships 的对象。
