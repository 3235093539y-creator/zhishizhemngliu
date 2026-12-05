# 台湾/设计史 B 组来源关系复核小结

日期：2026-12-06
输入窗口：`source-relations-2026-12-06/` 下 4 个来源，共 130 段（40 + 40 + 10 + 40）。
输出：`reviewed/taiwan-b.jsonl`（仅通过条目，共 12 条）。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 命中窗口 | authored_by | created_by | published_by | located_at | influenced | associated_institution |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2006-feng-yonghua-design-style-factors | 40 | 3 | 2 | 2 | 0 | 1 | 0 | 0 | 0 |
| 2016-palmer-dodson-aesthetics | 40 | 5 | 5 | 1 | 2 | 0 | 1 | 1 | 0 |
| 2025-li-jie-zheng-ke-bauhaus-china | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2001-cross-designerly-ways-of-knowing-discipline-science | 40 | 4 | 4 | 3 | 0 | 0 | 0 | 0 | 1 |
| 合计 | 130 | 12 | 11 | 6 | 2 | 1 | 1 | 1 | 1 |

通过窗口：

- Feng：L25、L354（共 2 段）。
- Palmer：L70、L172、L57、L59-60、L140（共 5 段）。
- Cross：L15、L89、L135、L49（共 4 段）。
- Li：无。

## 类型分布（合计）

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| authored_by | publication → person | 6 | “曾在其……一文中”“Pevsner, Nikolaus, 1949, …”“edited by”“Herbert Simon’s …”等直接署名或编著 |
| created_by | work → person | 2 | “旧圣彼得大教堂，由君士坦丁大帝建造”“Tea trolley … Aalto Alvar. Designed 1936” |
| published_by | publication → institution | 1 | “Pioneers of Modern Design …, MO M A, New York” |
| located_at | institution → place | 1 | “the Geffrye Museum in London” |
| influenced | movement → movement | 1 | 工艺美术运动原则被现代主义运动领导者改造吸收 |
| associated_institution | person → institution | 1 | “Eder … also formed ‘The International Society for Design Science’” |

Tier 分布：tier1 5 条，tier2 7 条。tier2 主要对应书目缩写、图注署名、编著、创立和未使用 influence 一词的改造关系。

## 拒绝原因（按来源）

### 2006 Feng（40 段，拒绝 38）

| 原因 | 窗口数（约） |
|---|---:|
| 书目/注释条：作者或出版物 slug 缺失，或仅有截断串 | 24 |
| 同名异实体：`morris` 为莫里斯公司、`marks` 为玛莎百货、`white` 为怀特、`thomas` 为托马斯·巴洛、`stone` 为斯通和金伯尔、`pioneer` 为先驱者号飞船 | 7 |
| 摘要、关键词、图注、收稿日期等非关系文本 | 5 |
| 理论论述无允许谓词：黑格尔—贡布里希、普列汉诺夫、拉斯金/莫里斯“思想奠基”、杜斯伯格/蒙得里安并列 | 2 |

典型未采纳：

- L103：仅并列“莫里斯、拉斯金”“杜斯伯格、蒙得里安”，无允许的关系谓词；且无工艺美术运动/风格派 slug。
- L77：`morris` 在库中为“莫里斯公司”，并非 William Morris 本人，拒绝同名异实体。
- L354 的 `w-morris`、`w-gropius` 只出现在书名副标题中，不能构成关系。

### 2016 Palmer & Dodson（40 段，拒绝 35）

| 原因 | 窗口数（约） |
|---|---:|
| 书目条：作者或出版物 slug 缺失/误配（如《The Birth of a Consumer Society》作者不在候选，Buckley、Maffei、Sudjic 无 slug） | 17 |
| 理论论述无允许谓词或仅为并列/泛论 | 12 |
| 同名异实体或类型不符：`harvard-university` ≠ Harvard University Press；`chair` 为泛称椅子；`marxism-2 → frankfurt-school-2` 目标为 institution 而非 movement | 4 |
| 图注/索引词条/版权信息 | 2 |

典型未采纳：

- L78：“马克思主义……特别是法兰克福学派”是明确影响，但 `frankfurt-school-2` 类型为 institution，`influenced` 仅允许 person/movement 端点，故拒绝。
- L68：“their overview of design and aesthetics in this volume”中 design and aesthetics 为普通名词，未明确指著作《Design and Aesthetics》，不据此建立 authored_by。
- L39/L122：`harvard-university`、`yale-university-press` 与出版者“Harvard University Press”“Yale University Press”非同一实体；且无对应出版物 slug。
- L21/L150：《The Birth of a Consumer Society》三位作者均无候选 slug，`mc`/`l-j`/`w-e`/`d-j` 分别指其他实体，不能套用。

### 2025 Li Jie & Zheng Ke（10 段，全部拒绝）

- 7 段为图片或纯图片链接，无关系文本。
- L85-86、L123-125：图注仅题“郑可《灯具》/《收音机设计图》”，郑可无候选 slug。
- L19：“师从著名雕塑家让·布夏（Jean Boucher）”是“师从”关系，不在允许类型内；且郑可无 slug。
- L43：“威廉·莫里斯发起的‘新艺术运动’”中 `ch14-polity-528` 为 polity（新艺术运动），不是 movement，`created_by` 亦仅允许 work 端点，类型不符。

### 2001 Cross（40 段，拒绝 36）

| 原因 | 窗口数（约） |
|---|---:|
| 无允许谓词的理论/引文段落（舍恩批评西蒙、富勒提出术语、德斯蒂尔“protagonist”等） | 15 |
| 书目条：作者/出版物 slug 缺失，或仅有缩写（Jacques & Powell、Hubka、Pahl & Beitz 等） | 12 |
| 同名异实体/截断：`cross` 为“十字架”、`simon` 为 Simon & Schuster、`alexander` 为泛称“亚历山大”、`fuller` 为泛称“富勒”、`john-a-walker` ≠ 引文中的 Walker, D | 6 |
| 事件—地点类型不符：Design+Research Symposium 的举办地 `milan-polytechnic` 为 institution；`design-methods-movement` 为 movement 而非 event | 3 |

典型未采纳：

- L63：舍恩“批评”西蒙的设计科学观，属批评/论辩，不是允许的影响或创作关系。
- L85：`alexander` 单元名仅为“亚历山大（Alexander）”，无法确认即 Christopher Alexander，故《Notes on the Synthesis of Form》的作者关系拒绝。
- L5：Design+Research 研讨会确在 Politecnico di Milano 举行，但 `occurred_at` 端点为 place，`milan-polytechnic` 是 institution。
- L97：`Design Council, London` 属书目出版地格式，未建立独立的 institution→place 断言，未收。

## 校验

- 12 条均使用对应窗口 `candidate_slugs` 中的 slug，且 source/target 均存在于 `03-knowledge/units/_index.json`。
- 每条 `evidence_quote` 均已用脚本逐条验证为对应窗口原文的逐字子串；`evidence_ref` 的行号与窗口 line_start/line_end 一致。
- relation_type 均限定在允许的 7 类内。
- 未改动知识库，未执行 Git 提交。
