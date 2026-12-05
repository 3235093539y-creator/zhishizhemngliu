# Zhu / Dohmen 来源关系复核汇总

- 日期：2026-12-06
- 输入窗口：
  - `06-runtime/checkpoints/source-relations-2026-12-06/2018-zhu-shuai-century-chinese-design-research.jsonl`（26 窗口）
  - `06-runtime/checkpoints/source-relations-2026-12-06/2020-dohmen-art-history-design-dialogue.jsonl`（40 窗口）
- 输出：`06-runtime/checkpoints/source-relations-2026-12-06/reviewed/zhu-dohmen.jsonl`
- 结论：通过 **15** 条关系

## 一、每篇窗口数 / 通过数

| 来源 | 窗口数 | 通过窗口 | 通过关系数 |
|---|---:|---:|---:|
| 2018-zhu-shuai-century-chinese-design-research | 26 | 1 | 1 |
| 2020-dohmen-art-history-design-dialogue | 40 | 8 | 14 |
| **合计** | **66** | **9** | **15** |

## 二、通过类型分布

| relation_type | 数量 |
|---|---:|
| located_at | 7 |
| associated_institution | 3 |
| created_by | 3 |
| influenced | 1 |
| occurred_at | 1 |
| **合计** | **15** |

按 tier：tier1 10 条，tier2 5 条。

## 三、通过条目一览

| # | source_slug | target_slug | 类型 | tier | 证据位置 |
|---:|---|---|---|---|---|
| 1 | john-ruskin | ch13-polity-526 | influenced | tier1 | 2018-zhu…md#L452 |
| 2 | nick-levinson | bbc | associated_institution | tier2 | 2020-dohmen…md#L2058 |
| 3 | sir-jamsetjee-jeejeebhoy-school-of-art | mumbai | located_at | tier1 | 2020-dohmen…md#L506 |
| 4 | mayo-school-of-art | lahore | located_at | tier1 | 2020-dohmen…md#L506 |
| 5 | villa-savoye | corbusier | created_by | tier1 | 2020-dohmen…md#L2287 |
| 6 | robie-house | frank-lloyd-wright | created_by | tier1 | 2020-dohmen…md#L2287 |
| 7 | william-dyce | board-of-trade | associated_institution | tier2 | 2020-dohmen…md#L478 |
| 8 | ecole-nationale-superieure-des-arts-decoratifs-2 | paris | located_at | tier1 | 2020-dohmen…md#L230 |
| 9 | society-of-arts | london | located_at | tier2 | 2020-dohmen…md#L439 |
| 10 | summerly-tea-service | minton | created_by | tier2 | 2020-dohmen…md#L439 |
| 11 | suits-and-saris | leicester | occurred_at | tier1 | 2020-dohmen…md#L170 |
| 12 | new-walk-museum | leicester | located_at | tier1 | 2020-dohmen…md#L170 |
| 13 | nicole-lotz | open-university | associated_institution | tier2 | 2020-dohmen…md#L170 |
| 14 | canadian-center-for-architecture | montreal | located_at | tier1 | 2020-dohmen…md#L174 |
| 15 | centro-cultural-de-belem | portugal | located_at | tier1 | 2020-dohmen…md#L174 |

## 四、拒绝统计

窗口级拒绝：66 个窗口中有 57 个未产出关系（2018-zhu 25 个、2020-dohmen 32 个）。另有若干“窗口已通过但同段其他候选关系被拒”的情况，见第四节重点拒绝。

### 2018-zhu（25 个拒绝窗口）

| 原因 | 窗口数 | 窗口示例 |
|---|---:|---|
| 缺端点 slug（实体不在候选） | 10 | L798 包豪斯不在候选；L812《新建筑与包豪斯》/中国建筑工业出版社不在候选；L382 蒯世勋、陈之佛不在候选 |
| 仅并列列举 / 比较提及，无关系断言 | 5 | L482 拉斯金、莫里斯并列；L356 叶浅予等并列；L502 康有为等并列 |
| 无关系断言 / 泛论 | 5 | L424 Icograda 年会无对应地点 slug；L862 学科归属泛论；L728 匿名审稿制泛论 |
| 页脚 / 无关噪声 | 3 | L35、L45、L47 出版社联系方式 |
| 仅噪声 slug（in/er/sign 等） | 2 | L862、L734 |

### 2020-dohmen（32 个拒绝窗口）

| 原因 | 窗口数 | 窗口示例 |
|---|---:|---|
| 缺端点 / 具体机构 slug | 16 | L112 Santos/Mignolo 不在候选；L2301 Paulo Freire 不在候选；L232 Paris 不在候选；L1013 Live Works 等不在候选 |
| 无关系断言 / 泛论 | 7 | L2583 设计教育通论；L2191 MOOC 泛论；L2478 工作室教学法泛论 |
| 关系粒度 / 类型不符 | 5 | L252 布隆代尔为《百科全书》单篇文章作者；L247 狄德罗为主编/条目作者；L410 机构更名无对应类型 |
| 实体误配 / 同名异指 | 3 | L218 lasalle 为 LaSalle 汽车；L2347 bicycle 为出版物；L566 david 为米开朗基罗《大卫》 |
| 作品无 slug | 1 | L1404 Jan van Duppen 照片作品不在候选 |

## 五、重点拒绝（关系级）

| source → target | 类型 | 拒绝原因 |
|---|---|---|
| form-and-function → granada | published_by | `granada` 是地名（格拉纳达），原文 “published by Granada” 指 Granada 出版社，同名异指。 |
| geoffrey-baker → newcastle | associated_institution | `newcastle` 类型为 place；原文 “Newcastle University” 是机构，端点类型不符。 |
| henry-cole → society-of-arts；summerly-tea-service → henry-cole | associated_institution / created_by | `henry-cole` 不在 L439 窗口 candidate_slugs（原文只写 “Cole”），按规则不得引入。 |
| academie-royale… → paris；founded-in-paris-in → paris | located_at / occurred_at | `paris` 不在 L232 窗口候选（仅有 `france`），不能据 “in Paris” 直接改用国家级 slug。 |
| royal-college-of-art → william-dyce | created_by | `created_by` 要求 work 端，RCA 为 institution；且原文是 1837 年 School of Design 于 1897 年更名，跨机构沿革。 |
| lasalle → lyons | located_at | `lasalle` 是 LaSalle 汽车 slug，与 Philippe de Lasalle 同名异指；且 person→place 不在允许类型。 |
| bicycle → mark-sanders | created_by | `bicycle` 是出版物《The Bicycle: Considering Design in Use》，非原文的折叠自行车实体。 |
| encyclopedie → denis-diderot | authored_by | 狄德罗为《百科全书》主编及条目作者，非整书作者，关系粒度过粗。 |
| david → 无 | — | `david` 是米开朗基罗《大卫》，原文 “David Ramsay Hay” 为人物引文，同名误配。 |
| sandra-millikin / chambers → IET | associated_institution | Institute of Educational Technology (IET) 不在候选 slug。 |

## 六、校验说明

- 每条关系均满足：`source_slug`、`target_slug` 同时出现在同一窗口的 `candidate_slugs` 中。
- `evidence_quote` 均为对应窗口 `text` 的逐字子串（含弯引号）。
- `evidence_ref` 使用 `source_file#Lx-Ly`，与窗口的 `line_start/line_end` 对齐。
- 已用脚本对 15 条逐条复核，结果 `ALL OK`。
- 未改动知识库，未提交 Git。
