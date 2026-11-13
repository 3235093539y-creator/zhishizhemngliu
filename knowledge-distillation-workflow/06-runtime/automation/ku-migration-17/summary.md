# 257 KU → v7.0 17 类迁移摘要

> 日期：2026-11-11；台账：`ledger.csv`。

## 数量

- 迁移前 KU：257
- 归档重复：4
- 迁移后 KU：253
- 换 type：37
- 仅归一 sub_type：125
- 保持不变：91

## 迁移后类型分布

| type | 数量 |
|---|---|
| person | 41 |
| institution | 32 |
| place | 25 |
| polity | 10 |
| work | 18 |
| publication | 30 |
| term | 31 |
| procedure | 16 |
| event | 15 |
| carrier | 4 |
| device | 4 |
| period | 4 |
| movement | 11 |
| genre | 0 |
| symbol | 6 |
| series | 4 |
| infrastructure | 2 |

`genre` 为 0：现有 KU 都是具体文本，没有体裁级条目，未硬造。

## 迁入新类型的条目

### movement（11）

- `art-nouveau`
- `arts-and-crafts-movement`
- `avant-garde`
- `bauhaus-style`
- `berlin-dada`
- `dada`
- `de-stijl`
- `modernism`
- `neue-sachlichkeit`
- `streamlined-design`
- `world-history-movement`

### period（4）

- `bronze-age`
- `industrial-revolution`
- `interwar-period`
- `war-communism`

### series（4）

- `japanese-expansionism-1931-1941`
- `milan-triennale`
- `salon-exhibition`
- `worlds-fair`

### symbol（6）

- `hammer-and-sickle`
- `his-masters-voice-logo`
- `meili-cigarettes`
- `swastika`
- `tiger-balm`
- `tiger-balm-leaping-tiger-logo`

### carrier（4）

- `book-of-kells`
- `clay-tablet`
- `oracle-bone-fragment`
- `papyrus-scroll`

### device（4）

- `plow`
- `potters-wheel`
- `printing-press`
- `teotihuacan-clay-molds`

### infrastructure（2）

- `canadian-pacific-line`
- `london-underground-lines`

### publication（2）

- `bauhaus-manifest-1919`
- `dawes-plan-1924`

## 归档重复

| 保留 | 归档 |
|---|---|
| `events/1929-great-depression.md` | `03-knowledge/units/events/great-depression.md` |
| `events/bauhaus-1923-exhibition.md` | `03-knowledge/units/events/bauhaus-exhibition-1923.md` |
| `events/1851-crystal-palace-exhibition.md` | `03-knowledge/units/events/great-exhibition-1851.md` |
| `events/weissenhof-exhibition-1927.md` | `03-knowledge/units/events/weissenhof-estate-exhibition-1927.md` |

## 审计

- `total_units`：253
- `type_coverage`：16/17（genre 空）
- `required_field_missing`：0
- `unknown_type_dirs`：无
- `audit_rule_drift.py`：0
- relation index：529 条，broken target 0
- pytest：4 个与本次无关的既有失败（旧信息图表域 `topics/visualization-*`、`themes/c6-*` 结构文件缺失）

## 未改项

- 所有 KU 的 `confidence`/`consensus`/`evidence_status` 保持迁移前值。
- 未扩写正文、未改来源、未新增 KU。
