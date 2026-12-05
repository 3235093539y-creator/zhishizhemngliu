# 来源关系抽取小结：margolin-d（2026-12-06 窗口）

## 范围

四个窗口文件共 146 段（zhu 26、huang 40、margolin ch11 40、lees 40）。逐段核对原文，仅保留原文明确表述、且 source/target 均在该行 `candidate_slugs` 内的关系。

## 通过数

**28 条**（tier1 7，tier2 21）。

| 来源 | 通过 | tier1 | tier2 |
|---|---:|---:|---:|
| 2018-zhu-shuai-century-chinese-design-research-sample | 1 | 0 | 1 |
| 2019-huang-jianping-bauhaus-visual-design-taiwan | 2 | 2 | 0 |
| 2020-margolin-whd1-ch11-exhibition-era-europe | 1 | 1 | 0 |
| 2016-lees-maffei-design-history-state-of-the-art | 24 | 4 | 20 |

## 关系类型分布

- authored_by 14（含 8 条编者署名，按既有口径记 authored_by 并降为 tier2）
- associated_institution 7
- located_at 5
- influenced 1
- occurred_at 1

## 主要保留依据

- 2016 文末参考文献与正文书目条提供了大量可核实的作者—著作、人物—机构、机构—地点关系（如 Papanek 的两部著作、Lees-Maffei/Houze 编《The Design History Reader》、奥斯陆大学/斯威本/诺里奇等院校归属）。
- 2016 正文第 85 段以括号集中标注多位学者的所属机构，属明确人物—机构证据。
- 2019 第 31 段明确《Mixed methodology》为 Tashakkori 与 Teddlie 合著。
- 2020 ch11 第 203 段明确汉斯·路德维卡为泰脱拉公司车型首席设计师。
- 2018 第 452 段明确拉斯金“引领”艺术与手工艺美术运动。

## 拒绝情况（要点）

- 大量候选 slug 为子串噪声（如 `in`、`er`、`ma`、`ba`），或把无关实体（布雷达 Ba.88、H.A. 埃尔等）误挂到段落，均未使用。
- 并列列举（如拉斯金/莫里斯、布尔迪厄/桑塔格、闻一多/沈从文等）不构成关系，拒绝。
- 仅出现在书名/文章标题中的实体（如“William Morris and Yen Shui-Long”），无独立关系句，拒绝。
- 无对应候选 publication slug 的著作（如 Thonet: 150 Years、History of Design、World History of Design 等）无法建 authored_by，拒绝。
- 同名异人：`thomas`（托马斯·巴洛）与 Thomas Geisler 不符，拒绝。
- 机构隶属关系仅有出版地/出版社信息（如 New York: Pantheon、Yale University Press）时不作 located_at/published_by，拒绝。
- 2020 ch11 的米兰理工、应用艺术博物馆等仅有机构沿革或名称内含地名，未构成明确的 located_at/created_by，拒绝。
- 2019 第 394 段 Bauhaus 与 Weimar 仅见于机构全名括注，未作 located_at。

## 备注

- 2018 第 452 条目标 slug `ch13-polity-526` 在库中类型为 polity（标题“工艺美术运动”），按运动实体用于 influenced，已降 tier2。
- evidence_ref 一律采用 `source_file#Lx-Ly`（窗口行号为单行）。
