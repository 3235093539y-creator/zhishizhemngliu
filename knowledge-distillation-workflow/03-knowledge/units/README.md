# units/ · 知识卡目录

> 一个类型一个文件夹。当前已迁入源项目 **253 个 KU**；`_index.json` 为派生索引，含 17 类计数与 253 条条目。

## 17 类目录

| type | 目录 |
|---|---|
| `person` | `persons/` |
| `institution` | `institutions/` |
| `place` | `places/` |
| `polity` | `polities/` |
| `work` | `works/` |
| `publication` | `publications/` |
| `term` | `terms/` |
| `procedure` | `procedures/` |
| `event` | `events/` |
| `carrier` | `carriers/` |
| `device` | `devices/` |
| `period` | `periods/` |
| `movement` | `movements/` |
| `genre` | `genres/` |
| `symbol` | `symbols/` |
| `series` | `series/` |
| `infrastructure` | `infrastructures/` |

## 不单独建目录

- 概念 → `terms/`（`sub_type: concept`）
- 文化/文明 → `../structure/cultures/`、`../structure/civilizations/`（结构节点，不是 KU）
- 建筑 → `works/`（`sub_type: architecture`）
- 政治实体 → `polities/`

## 规则

1. 一个 KU 只放一个主类型目录；多重身份用 `sub_type` + relation 表达。
2. 文件名为稳定 slug（小写、连字符），不用中文名做文件名。
3. 正式字段见 `../../01-rules/02-fields.md` v2.1（机读镜像 `02-fields.schema.yml`）；类型与子类见 `../../01-domain/taxonomy-registry.md`。字段名统一使用 `language_original`、`name_zh`、`translation_status`，不再写 `name_original_language`、`title_zh`、`term_zh`、`academic_translation_status`。
4. 空类型目录保留 `.gitkeep`；不写占位 KU。
