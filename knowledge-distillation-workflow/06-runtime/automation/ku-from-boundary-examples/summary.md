# 边界模糊例 → KU 工作包摘要

> 生成日期：2026-11-11；来源：`My-Agent/00-分析/00-十七类知识元细分通用规则.md` §15.1/§15.2。

## 计数

- 候选行：155
- 新建 KU：123
- 已存在、跳过：14
- 延后/不建：18

### 新建按类型

| type | 数量 |
|---|---|
| term | 34 |
| work | 21 |
| place | 18 |
| procedure | 16 |
| institution | 12 |
| event | 7 |
| publication | 7 |
| polity | 7 |
| person | 1 |

## 审计结果

- `required_field_missing`：0
- `body_only_field_issues`：0
- `recommended_field_missing.sub_type`：0
- `evidence_ref`：251 条有 evidence_ref，146 条可解析，105 条不可解析（非第 21 章缺 `02-sources` 目录，已标 `needs_precise_source_file`）
- `units_missing_hierarchy_assignment`：123（全部新建 KU 尚未归入 domain/dimension/theme/topic）
- 全部新建 KU：`confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`，无 confirmed/verified

## 跳过（已存在）

- Futura → `futura-typeface`
- 包豪斯校舍 → `bauhaus-dessau-building`
- 《柏林画报》 → `berliner-illustrierte-zeitung`
- 蒙太奇 → `photomontage`
- 照片蒙太奇 → `photomontage`
- 包豪斯 → `bauhaus`
- 新法兰克福 → `new-frankfurt-program`
- 第一次世界大战 → `first-world-war`
- 西班牙内战 → `1936-spanish-civil-war`
- 工艺美术运动 → `arts-and-crafts-movement`
- 德意志制造联盟 → `deutscher-werkbund`
- 法兰克福厨房 → `frankfurt-kitchen`
- 苏联 → `soviet-union`
- 批量生产 → `mass-production`

## 延后/不建

- 某博览会国家馆（work，第 22、37 章）：`work`（exhibition_design）
- 某期封面（work，第 21 章）：`work`（periodical_issue）
- 无名“设计师们”（无类型，第  章）：不建
- 博物馆建筑（work，第 28 章）：`work`（architecture）
- 车站（work，第 23 章）：`work`（infrastructure）
- 古埃及文明（无类型，第 2 章）：`civilization` 结构节点
- 仰韶文化（无类型，第 2 章）：`culture` 结构节点
- 美索不达米亚文明（无类型，第 2 章）：`civilization` 结构节点
- 国家馆（work，第 22、37 章）：`work`（exhibition_design）
- 展陈（work，第 22、37 章）：`work`（exhibition_design）
- 该片首映（event，第 30 章）：`event`（premiere）
- 某车站（work，第 14、31 章）：`work`（architecture/infrastructure）或 `place`
- 某展览展陈（work，第 22、37 章）：`work`（exhibition_design）
- 德国人（term，第 term：18、25；work：21 章）：回原文核对：族群 → term；若为海报标题 → work
- 大产汽车（institution，第 36 章）：回原文核对：公司 → institution；车型 → work
- 萨克斯博石器（institution，第 26 章）：回原文核对：工厂/机构 → institution；器物 → work
- 印度工业会议（event，第 event：16；institution：34 章）：会议/届次 → event；常设组织 → institution
- 加拿大太平洋铁路（institution，第 14、31 章）：公司 → institution；线路/车站 → work（infrastructure）；沿线 → place

## 文件

- `candidate-ledger.csv`：解析初稿
- `candidate-ledger-deduped.csv`：去重后
- `candidate-ledger-reviewed.csv`：审核后（最终台账）
- `slug-map.csv`、`generated.csv`、`skipped-existing.csv`、`deferred.csv`

## 待办

1. 把第 1–20、22–37 章原文接入 `02-sources/`，替换 `needs_precise_source_file`。
2. 为 123 个新 KU 归入 domain/dimension/theme/topic。
3. 裁决 §15.2 延后项（德国人、大产汽车、萨克斯博石器、印度工业会议、加拿大太平洋铁路等）。
4. 为新建 KU 补关系（目前 `## 相关知识元` 均为待补）。
