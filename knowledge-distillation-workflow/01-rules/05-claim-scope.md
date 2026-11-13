# claim_scope 五级

| 级别 | 能证明什么 | 典型用途 |
|---|---|---|
| `entity_identity_only` | 只证明对象存在/身份 | 同名消歧、身份锚点 |
| `basic_fact` | 一个基本事实（生卒、地点、年代） | 人物/地点基本字段 |
| `bibliographic_fact` | 书目信息 | 出版年、出版社、ISBN |
| `source_claim` | 来源里这样说了 | 来源观点、评价 |
| `interpretive_claim` | 解释性主张 | 学术解释、因果判断 |

## 封顶规则

- 单源 evidence 一律封顶 `source_backed`，不能越级到 `partially_verified` / `externally_verified`。
- `entity_identity_only` 不能单独把 `consensus` 提升到 `confirmed`。
- 解释性主张优先保留归属（谁的解释），不写成事实。
