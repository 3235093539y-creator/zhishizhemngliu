# 独立性分组

| 分组 | 成员 |
|---|---|
| `wikimedia` | Wikipedia、Wikidata（互相派生，不算独立） |
| `book_<doc_id>` | 某本原书（同书不同章节同组） |
| `authority_record` | 权威规范档（GND、DBI、BnF 等） |
| `scholarly_independent` | 独立学术著作 |
| `archive_original` | 档案原件 |
| `independent_web` | 独立非学术网页 |

## 规则

1. 同组不算独立第二来源。
2. 分组不同也不自动证明独立；须 `independence_reviewed` + 具体依据。
3. 每条 evidence 必须提供 `source_independence_group`；缺失则不能用于状态提升。
4. 转引、同一出版社的系列、同一作者的后续著作，按实际依赖关系归组，不按 URL 域名机械分组。
