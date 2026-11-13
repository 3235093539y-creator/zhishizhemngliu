# 知识元字段规范 v2.1

> 本文件是 KU 字段的完整语义规范。机读镜像为 [`02-fields.schema.yml`](02-fields.schema.yml)；脚本硬校验的 12 个机械必填字段另见 `../.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md` v2.1。三者冲突时：字段名与取值以本文件为准，脚本行为以 schema 为准，schema 必须与本文件同步。
>
> 类型与 `sub_type` 取值以 [`../01-domain/taxonomy-registry.md`](../01-domain/taxonomy-registry.md) v7.0 为准；本文件不重复词表。

## 一、字段分层

| 层级 | 含义 | 缺失后果 |
|---|---|---|
| 机械必填 | 12 个字段，脚本硬校验 | 结构错误 |
| 推荐 | `sub_type`、`tags`、`evidence_status` | 健康分扣减，不阻断 |
| 条件必填 | `verification_level` 等 | 触发条件不满足即结构错误 |
| 条件可选 | 身份、验证、层级、关系字段 | 有真实内容才写；缺失算内容债务 |
| 类型专有 | 17 类正文 `## 核心内容` 字段 | 内容债务，不是结构错误 |
| 弃用 | 见 §九 | 出现即字段错误 |

字段推荐顺序：身份 → 分类 → 来源 → 层级 → 关系 → 生命周期 → 验证。重排字段必须伴随语义变更，不制造无语义 diff。

## 二、机械必填字段（12 项）

```yaml
title: 中文名（English Name）
name_en: English Name
type: person | institution | place | polity | work | publication | term | procedure | event | carrier | device | period | movement | genre | symbol | series | infrastructure
sources:
  - citation: "Chicago 17th 可引用条目"
    location: "章 / 页 / 图 / 行段"
    evidence_ref:
      doc_id: "<实际来源标识>"
      source_file: "<实际来源文件路径>"
      chapter_id: "<章 id>"
      chunk_id: null
created: YYYY-MM-DD
updated: YYYY-MM-DD
confidence: low | medium | high
consensus: confirmed | disputed | tentative
source_count: 1
last_verified: YYYY-MM-DD
review_due: YYYY-MM-DD
version: 1
```

| 字段 | YAML 类型 | 规则 |
|---|---|---|
| `title` | string | 中文通行名 + 括号英文名；避免整串加引号 |
| `name_en` | string | 优先取来源或可审查权威来源，不得只由 slug 推断 |
| `type` | enum | 17 类之一，且必须与所在目录匹配 |
| `sources` | list | 每项含 `citation`、`location`、`evidence_ref`；可为空数组，但须与 `evidence_status: unverified` 和 `source_count: 0` 同时出现 |
| `created` / `updated` / `last_verified` / `review_due` | date | 固定 `YYYY-MM-DD`；不得补成 1 月 1 日 |
| `confidence` | enum | `low` / `medium` / `high` |
| `consensus` | enum | `confirmed` / `disputed` / `tentative` |
| `source_count` | int | ≥ 0；必须等于 `sources` 去重后的条目数 |
| `version` | int | ≥ 1 |

### 来源去重键

`source_count` 的去重键为 `citation + location + evidence_ref.doc_id + source_file + chapter_id + chunk_id`。六项全同视为同一条来源。

### 来源定位

- `evidence_ref.doc_id` 必须对应 `02-sources/` 下的真实来源目录。
- `evidence_ref.source_file` 只能写真实存在的仓库路径，不得假设固定 `original.md`。
- 无法精确定位时不写伪路径，在该 source 内写 `source_file_status: needs_precise_source_file`，并记录原因。`source_file_status` 是 `sources[]` 的子字段，不是顶层字段。

## 三、推荐与条件必填字段

| 字段 | YAML 类型 | 规则 |
|---|---|---|
| `sub_type` | string | 推荐；取值必须在 taxonomy-registry 对应类型词表内 |
| `tags` | list[string] | 推荐；主题标签，不替代层级字段 |
| `evidence_status` | enum | 推荐；`unverified` / `source_backed` / `partially_verified` / `externally_verified` / `model_supported` |
| `verification_level` | enum | `consensus != tentative` 时必填；`L1`–`L7` |

## 四、身份与命名字段

| 字段 | YAML 类型 | 规则 |
|---|---|---|
| `name_original` | string | 原文名：person、institution、place、polity、event、device、period、infrastructure、procedure |
| `title_original` | string | 原文题名：work、publication、carrier、series |
| `term_original` | string | 原文术语：term、movement、genre |
| `language_original` | string | **统一语言字段**；优先 ISO 639-1（`en`、`zh`、`de`、`fr`、`ja`…） |
| `name_zh` | string | **统一中文名字段**；所有类型可用，须与 `title` 的中文部分一致 |
| `script_original` | string | 原文书写系统，如 `Latn`、`Hans`、`Hant`、`Arab` |
| `name_latinized` | string | 拉丁转写 |
| `name_ascii` | string | ASCII 形式 |
| `aliases` | list[string] | 异体译名、英文名、缩写、改名、OCR 异写 |
| `authority_sources` | list[string] | 权威名称来源 |
| `translation_status` | enum | `original` / `source_established` / `provisional` / `disputed` / `machine_suggested` |
| `translation_note` | string | 译名依据、不确定性与决策记录 |
| `uncertainty_note` | string | 来源内部矛盾、纪年疑误、版本冲突；不用于同名异指 |
| `disambiguation` | string | 同名异指消歧说明 |
| `doc_id` | string | 来源文档标识 |

规则：

1. 标准名用中文通行译名；其他写法全部入 `aliases`，不另建卡。
2. 同名不同人/物分建，用 `disambiguation` 说明差异。
3. `name_zh` / `title_original` / `term_original` 等字段有内容才写，不写“待补/None”。
4. 类型不同不构成重复建档理由；同一现实对象不得因类型标签差异重复建卡。

## 五、验证字段

| 字段 | YAML 类型 | 规则 |
|---|---|---|
| `evidence_status` | enum | 见 §三 |
| `verification_level` | enum | `L1`–`L7`；条件必填 |
| `verification_methods` | list[string] | 实际执行的验证方法与结果 |

- `evidence_status`、`confidence` 不手填，按 [`05-status-derivation.md`](05-status-derivation.md) 派生。
- `externally_verified` 只能人工赋值；脚本不得自动晋级。
- 新建 KU 的推荐初始状态：`confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`。
- 单一来源、QID 或脚本分数不得自动晋级。

## 六、层级字段

| 字段 | YAML 类型 | 规则 |
|---|---|---|
| `primary_domain` | string | 主 Domain 引用 |
| `secondary_domains` | list[string] | 次级 Domain |
| `primary_dimension` | string | 主 Dimension 代码 |
| `secondary_dimensions` | list[string] | 次级 Dimension |
| `primary_theme` | string | 主 Theme 代码 |
| `secondary_themes` | list[string] | 次级 Theme |
| `primary_civilization` | string | 可选导航字段 |
| `primary_culture` | string | 可选导航字段 |
| `role_in_theme` | string | 在主题中的角色 |
| `topic_memberships` | list[{topic, role, primary, scope_note}] | Topic 多对多归属；每项 role 取自 17 值受控词表，同一 KU 至多一个 `primary: true` |
| `hierarchy_scope_note` | string | 层级适用的范围说明 |

层级值与 membership role 见 `.agents/skills/01-intake/ingest/references/hierarchy-field.md`。role 受控词表为 17 值，含 `key_work`、`key_publication`；同一 KU 至多一个 `primary: true`。层级缺失是内容债务，不是字段错误。

## 七、关系字段

| 字段 | YAML 类型 | 规则 |
|---|---|---|
| `relations` | list[{target, relation_type, note, evidence}] | 正式关系镜像；`relation_type` 必须在 `predicates.yml` 内 |
| `weak_associations` | list | 弱关联；正式关系图的排除信号 |
| `related` | list | 历史兼容，不是正式 relation 权威 |
| `conflicts` | list | 历史兼容；现行冲突记录在工作包 |

正式关系以 `03-knowledge/quality/relation-index.yml` 为准，`relations` 只是镜像。`related`、`conflicts` 不得作为新增关系的依据。

## 八、17 类类型专有字段

位置：正文 `## 核心内容`，不写入 frontmatter。下列字段是“有来源才写”的语义提示；缺失默认是内容债务，不是机械结构故障。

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

正文去重规则：

- 亲缘、师承、creator、commission、成员、收藏等关系进关系层，不写成正文关系字段。
- `birth`/`death`、`date`/`year` 等分析层拆分只在 `00-十七类知识元细分通用规则.md` §16.2 保留；正式卡用合并字段。
- 正文每个值可追溯；句末带来源与定位。

## 九、弃用字段

| 弃用字段 | 替代字段 | 说明 |
|---|---|---|
| `name_original_language` | `language_original` | 原 institutions 写法 |
| `title_original_language` | `language_original` | 原 works/publications/carriers 写法 |
| `title_zh` | `name_zh` | 原 works/publications/carriers 写法 |
| `term_zh` | `name_zh` | 原 terms/movements 写法 |
| `academic_translation_status` | `translation_status` | 原 terms/movements 写法 |

弃用字段出现在 frontmatter 或正文 bullet 中即字段错误。迁移映射见 `05-scripts/migrate_ku_fields.py`。

## 十、格式硬规则

1. 每个 KU 只有一组起止 `---` frontmatter；UTF-8；正文不得残留第二段 YAML。
2. 字段名使用 lower_snake_case；不得使用 `name`、`url`、`source_url` 等别名。
3. 日期字段固定 `YYYY-MM-DD`；正文日期允许 ISO 或明确精度（`约 1600`、`1650?`）。
4. 空值不写 `待补` / `None`；未知三选一：`未核 / 未载 / 不适用`。
5. 文件名是稳定 kebab-case slug，不用中文名，不加 type 标签。
6. 列表字段用 YAML 块列表或合法内联数组；不得混用导致解析歧义。
7. 同一字段不得重复出现；重复键是结构错误。

## 十一、派生与写入权限

| 字段 | 写入方式 |
|---|---|
| `evidence_status` | 按 `05-status-derivation.md` 派生 |
| `confidence` | 按证据强度派生，不手填 |
| `source_count` | 从 `sources` 去重派生 |
| `updated` / `last_verified` | 只在验证 apply 阶段更新 |
| `externally_verified` | 仅人工赋值 |

## 十二、校验矩阵

| 检查 | 脚本 | 级别 |
|---|---|---|
| 12 必填存在性 | `audit_repo.py` | 结构错误 |
| `type` 与目录匹配 | `audit_repo.py` | 结构错误 |
| `confidence` / `consensus` 枚举 | `audit_repo.py` | 结构错误 |
| `type` / `evidence_status` / `verification_level` / `translation_status` 枚举 | `audit_repo.py` | 结构错误 |
| 日期格式 | `audit_repo.py` | 结构错误 |
| `source_count` 等式 | `audit_repo.py` | 结构错误 |
| 弃用字段 | `audit_repo.py`、`pre_commit_check.py` | 结构错误 |
| 未知顶层字段 | `audit_repo.py` | 警告 |
| `verification_level` 条件必填 | `audit_repo.py` | 结构错误 |
| 推荐字段缺口 | `audit_repo.py` | 警告 |
| 17 类正文覆盖 | `audit_repo.py` | 内容债务 |
| 正文空值/占位/缺章节 | `audit_content_quality.py` | 内容债务 |
| 来源路径可解析 | `audit_repo.py` | 结构错误 |
| 关系谓词与端点 | `audit_relation_consistency.py` | 结构错误 |
