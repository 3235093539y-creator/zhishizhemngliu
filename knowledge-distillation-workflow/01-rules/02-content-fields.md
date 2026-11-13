# 17 类正文专有字段

> 完整字段规范见 [`02-fields.md`](02-fields.md)。本页只列 17 类 KU 正文 `## 核心内容` 中的类型专有字段，不涉及 frontmatter。
>
> 位置：这些字段写在正文，不提升到 frontmatter。缺失算内容债务，不是结构错误；没有来源支持的不填，不写“待补/None”。

| type | 正文专有字段 |
|---|---|
| `person` | `birth_death`、`nationality`、`occupation`、`contribution_scope`、`representative_works`、`associated_institutions` |
| `institution` | `official_name`、`institution_type`、`location`、`active_period`、`parent_institution`、`collections` |
| `place` | `modern_name`、`historical_names`、`coordinates`、`spatial_scope`、`administrative_context`、`related_events` |
| `polity` | `polity_type`、`period_active`、`capital`、`territory`、`government_form`、`sovereignty`、`ruling_house`、`predecessor`、`successor`、`related_peoples`、`related_places`、`related_events` |
| `work` | `title_original`、`creator`、`year`、`medium`、`format`、`collection`、`image_assets`、`visual_features` |
| `publication` | `title_original`、`author`、`publication_year`、`publisher`、`doi`、`isbn`、`worldcat`、`archive_url`、`edition` |
| `term` | `term_original`、`name_zh`、`definition`、`scope_note`、`broader_terms`、`narrower_terms`、`related_terms` |
| `procedure` | `action_name`、`steps`、`inputs`、`outputs`、`constraints`、`example_works`、`historical_context` |
| `event` | `date`、`location`、`participants`、`cause`、`result`、`associated_works`、`source_basis` |
| `carrier` | `carrier_type`、`material`、`inscribed_text`、`collection`、`dimensions` |
| `device` | `device_type`、`inventor`、`year`、`power_source`、`related_works` |
| `period` | `period_type`、`start_year`、`end_year`、`region`、`related_events` |
| `movement` | `movement_type`、`period_active`、`key_persons`、`key_works`、`key_publications` |
| `genre` | `genre_type`、`medium`、`typical_length`、`examples` |
| `symbol` | `symbol_type`、`creator`、`year`、`owner`、`visual_features` |
| `series` | `series_type`、`start_year`、`end_year`、`organizer`、`editions` |
| `infrastructure` | `infrastructure_type`、`route`、`year`、`operator`、`related_places` |

## 规则

1. **一字段一属性**：生卒、生地、创作者、委托人分开，禁止合并。
2. **有内容才写**：无支撑的字段整段不出现；未知用 `未核 / 未载 / 不适用`。
3. **每个值可追溯**：句末带来源与定位，如 `[S1，L338]`。
4. **关系进关系层**：亲缘、师承、创作者、委托、成员、收藏等关系写入 `relations`，不写成正文路径字段。
5. **正式卡用合并字段**：`birth_death` 不拆成 `birth`/`death`；`year` 不写成分析层 `date`。分析层拆分见 `00-十七类知识元细分通用规则.md` §16.2。
6. **身份字段以 frontmatter 为准**：`name_original`、`title_original`、`term_original`、`language_original`、`name_zh` 等身份字段在 frontmatter 定义一次；正文如需展示，用同一名称引用，不另造 `*_zh` / `*_language` 变体，也不在正文写出第二个权威值。
