# 证据 9 列

```text
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
```

| 字段 | 要求 |
|---|---|
| `evidence_id` | 全局唯一，`evd-<slug>-<NNN>` |
| `ku_id` | 被支持的 KU |
| `field` | 被支持的字段/陈述 |
| `source_id` | 精确等于卡 `sources[].doc_id` |
| `source_span` | 可回访粒度：章/印刷页/行段，或网页小节 + 访问日期 |
| `original_quote` | 原书来源必填逐字；外部网页按需摘引 |
| `claim_scope` | 五级之一，见 [`05-claim-scope.md`](05-claim-scope.md) |
| `independence_group` | 独立性分组，见 [`05-independence.md`](05-independence.md) |
| `accessed_date` | 外部来源必填 |

## 规则

- 一条证据只支持一个字段/陈述；多字段分条。
- 不连续位置分条记录；不把整本书写成一条证据。
- 外部网页不伪造本地路径；无法精确定位时用 `source_file_status: needs_precise_source_file`。
