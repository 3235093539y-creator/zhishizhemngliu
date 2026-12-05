# 台湾设计史 A 组来源关系复核小结

日期：2026-12-06
输入窗口：`source-relations-2026-12-06/` 下 1997、2010、2021、2016 四篇，共 158 段（38+40+40+40）。
输出：`reviewed/taiwan-a.jsonl`（仅通过条目，共 35 条）。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | created_by | associated_institution | located_at | occurred_at | influenced |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1997-wang-hongxiang-rethinking-design-history-taiwan | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2010-cross-developing-design-as-a-discipline | 40 | 15 | 7 | 3 | 1 | 5 | 5 | 1 | 0 |
| 2021-zhang-jiwen-bauhaus-craft-taiwan | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2016-weng-zhuzhong-design-culture | 40 | 20 | 6 | 14 | 2 | 2 | 0 | 0 | 2 |
| 合计 | 158 | 35 | 13 | 17 | 3 | 7 | 5 | 1 | 2 |

tier 分布：tier1 22 条，tier2 13 条。

通过窗口（按原文行号）：

- 2010：L127（9 条）、L19、L99、L25、L69、L91、L163（共 7 段）。
- 2016：L46、L54（5 条）、L17（5 条）、L84（5 条）、L56（3 条）、L72（共 6 段）。
- 1997、2021：无通过窗口。

同一条证据句支持多条条目：

- 2010 L127 的会议参与者与场地介绍生成 9 条：Radcliffe 与昆士兰大学、昆士兰大学—澳大利亚、Minneman 与 Xerox PARC、Xerox PARC—美国、IDEO—帕洛阿尔托、Leifer—斯坦福、斯坦福—帕洛阿尔托、Scheinman—斯坦福、Delft Protocols Workshop—代尔夫特。
- 2016 L54 生成 5 条：Cowan 著作 1 条、Cowan 对 Cockburn/Ormrod 的启发 2 条、Winner 著作 1 条、Whiteley 著作 1 条。
- 2016 L17 生成 5 条：Julier 著作 3 条、皇家艺术学院学生身份 1 条、V&A 任职 1 条。
- 2016 L84 的《The New Design Source Book》编撰者名单生成 5 条。
- 2016 L56 生成 3 条著作关系。

## 类型分布（合计）

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| authored_by | publication → person | 17 | “所著/撰写/发表/by/所编撰”等直接署名；含同一句 5 位共同编撰者 |
| associated_institution | person → institution | 7 | 括号所属机构、任职、就读、课程主持、from Stanford 等 |
| located_at | institution/work → place | 5 | 机构与地点以同位语、逗号地名或“in + 地名”直接给出 |
| created_by | work → person/institution | 3 | Sketchpad、IDEO method cards、盖里古根汉博物馆 |
| influenced | person → person | 2 | Cowan 对 Cockburn、Ormrod 的后继研究“饶富启发” |
| occurred_at | event → place | 1 | Delft Protocols Workshop 在代尔夫特举行 |
| published_by | publication → institution | 0 | 窗口内无同时具备双方 slug 与明确出版者谓词的条目 |

## 各篇判断与拒绝原因

### 1997（38 段全部拒绝）

| 主因 | 窗口数 | 说明 |
|---|---:|---|
| 参考文献条目，仅书目信息 | 16 | W02、W03、W05—W08、W13—W15、W18—W20、W33、W34、W36、W37；即使 L20 同时出现 `pevsner` 与 `pioneers-of-modern-design`，按既有先例仍不把纯书目行当关系陈述 |
| 史学理论/方法论泛论，无具名关系谓词 | 17 | Pevsner、Banham、Giedion、Hadjinicolaou、Kubler 等多为论述对象，且对应 slug 常缺失或仅有姓氏 |
| 摘要、标题、作者单位、关键词、收稿日期 | 5 | W00、W16、W21、W22、W29 |

边界判断：

- L04“他的学生班汉”“伍夫林的学生纪迪恩”仅为师生关系，未达到 `influenced` 的明确表述，拒绝。
- L28“英国设计协会（Britain Design Council）”中的 `design-council` 与 `united-kingdom` 虽在候选，但“英国”是机构名的一部分，不是定位陈述，拒绝 `located_at`。
- L26 的 CUSA、COID 与来台专家无可用受控关系；Helfgott 与 Schiavo-Campo 合著书缺 publication slug。

### 2010（40 段中 33 段拒绝）

| 主因 | 窗口数 | 说明 |
|---|---:|---|
| 第一人称研究自述/泛论，无明确关系谓词 | 24 | 设计方法、CAD、设计认识论等大段论述，或仅出现人名/年份 |
| 端点缺失或 slug 类型不符 | 8 | Carnegie Mellon、MIT、Negroponte、RCA、Edinburgh 等未入候选；`archer` 是 procedure、`simon` 是出版社、`cross` 是“十字架”symbol、`ba` 是布雷达 Ba.88 |
| 编辑会议论文集，不宜记 authored_by | 1 | L127“the book of proceedings on Analysing Design Activity (Cross, Christiaans and Dorst, 1996)”为会议论文集，未按著作署名处理 |

边界判断：

- L127 的括号所属机构（David Radcliffe、Scott Minneman）按 `associated_institution` 收入，列 tier2；`from Stanford` 同理。
- 机构—地点只取原文另行给出的地名：`University of Queensland, Australia`、`Xerox ... Center, USA`、`IDEO ... in Palo Alto`、`Stanford University in Palo Alto`、`University of Technology, Sydney` 均通过；`Xerox Palo Alto Research Center` 中的 Palo Alto 属机构名内部，不另记 `located_at`。
- `Delft` 在 L127 中作为工作坊举办地，取 `occurred_at`；同一段“for their PhDs at Delft”不把 `delft`（place）误作 `associated_institution` 目标。
- L19 的 `j-christopher-jones → umist` 依据“course ... run by ... at UMIST”，列 tier2。

### 2021（40 段全部拒绝）

| 主因 | 窗口数 | 说明 |
|---|---:|---|
| 参考文献、作者单位、标题页 | 31 | 大量 APA 式书目、译者、出版地；著作 slug 或作者 slug 多不在候选 |
| 论证段落、图表与作品清单 | 9 | 摘要、表格、图注、作品说明；无同时具备双方 slug 的受控谓词 |

边界判断：

- 国立台湾工艺研究发展中心（NTCRI）未入知识库；候选 `nati` 是“娜蒂研究所”，非同一机构，拒绝。
- `ba` 是“布雷达 Ba.88”，不是 Bauhaus；`ford` 是福特公司，不是 Whitford；`goethe` 是人物歌德，不是 Goethe-Institut；均按同形/同名误配拒绝。
- L34 虽有 `walter-gropius` 与“首任校长”，但 `bauhaus` 不在该窗候选，未生成 `associated_institution`。
- L20 的 `deutscher-werkbund` 仅出现在书目条目，缺 publication slug，无法建立著作或出版关系。

### 2016（40 段中 34 段拒绝）

| 主因 | 窗口数 | 说明 |
|---|---:|---|
| 参考文献条目 | 21 | 书目、译者、出版地；`sp` 是“SP 霍罗”、`stone` 是“斯通和金博尔公司”，均非 Sparke/Anne Stone |
| 论证/泛论，无可抽关系 | 13 | 设计文化、视觉文化、STS 等理论段落；或 `v-margolin` 为截断重复 slug、`william` 为同名异人 |

边界判断：

- L84“所编撰”按编撰责任记 `authored_by`，5 位署名者各 1 条，因“编撰”可能含编辑性质，统一列 tier2。
- L54《More Work for Mother》以书名、“（Cowan,1983）”与“Cowan这部巨作”确认作者，列 tier1；Cowan 对 Cockburn/Ormrod 的“饶富启发”按 `influenced` 收入，列 tier2。
- L17“其他相关著述包括”主语承前为 Julier，两条著作关系列 tier2；“就读英国皇家艺术学院”“任职于 Victoria & Albert Museum”列 tier1。
- L56 的 `Design History and History of Design` 与库中 `design-history-and-the-history-of-design` 为同一书（标题少一冠词），按候选 slug 收入。
- 编辑文集（Discovering Design、The Design Culture Reader、Design Anthropology）与纯书目行均不记 `authored_by`。

## 校验

- 35 条 JSONL 均可解析，字段齐全。
- 每条 `source_slug`、`target_slug` 均在该 `evidence_ref` 对应窗口的 `candidate_slugs` 内，且均存在于 `03-knowledge/units/_index.json`。
- 每条 `evidence_quote` 均为对应源文件行区间的逐字子串（已用脚本比对）。
- 关系方向与端点类型已按 `person/institution/place/publication/work/event` 校验：authored_by 17、created_by 3、associated_institution 7、located_at 5、occurred_at 1、influenced 2。
- 未修改知识库，未提交 Git。
