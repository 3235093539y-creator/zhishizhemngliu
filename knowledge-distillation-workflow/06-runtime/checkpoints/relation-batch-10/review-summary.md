# relation-batch-10 关系候选复核汇总

- 批次：D11（四篇包豪斯相关文献）
- 输入：`desc/candidates.jsonl` 33 条 + `source/candidates.jsonl` 8 条，共 41 条
- 输出：`reviewed.jsonl`，仅保留通过条目
- 结论：通过 27 条，拒绝 14 条

## 通过类型分布

| relation_type | 通过数 |
|---|---:|
| authored_by | 15 |
| created_by | 6 |
| published_by | 4 |
| associated_institution | 1 |
| located_at | 1 |
| **合计** | **27** |

按 tier：tier1 21 条，tier2 5 条，source 1 条。

说明：《世界美术》→ 美术研究杂志社 同时由 desc 与 source 两类候选命中（同一关系、两层证据），按候选条目分别保留，故 published_by 计 4 条、总数为 27 条；落库时可合并为一条关系并保留 source 层证据。

## 拒绝统计

共拒绝 14 条，按类型：published_by 7、created_by 3、influenced 2、authored_by 1、located_at 1。

| source → target | 类型 | 拒绝原因 |
|---|---|---|
| publication-108 → john-s-gero | authored_by | 姓氏前缀误配。《新建筑与包豪斯》描述为“格罗皮乌斯著”，被截为“格罗”匹配到 John S. Gero；实为 Walter Gropius（格罗皮乌斯）。 |
| bauhaus-building → john-s-gero | created_by | 同一前缀误配。“格罗佩斯与师生设计”指格罗佩斯，非 Gero。 |
| design-for-a-program → sarah-worthington-king-peter | created_by | 同名异人误配。引文为“彼得·勒尔 1921 年节目设计”，与 19 世纪美国人 Sarah Worthington King Peter 无关。 |
| page-layout → lucia-moholy | created_by | 同名异人误配。图注为“L. Moholy-Nagy: Page layout”，作者是拉斯洛·莫霍利-纳吉；露西娅·莫霍利为摄影家，非版面作者。 |
| publication-066 → institution-032（desc） | published_by | 出版者与编制者混淆。引文“香港博物馆编制、香港市政局 1988 年出版”，出版者是香港市政局，香港博物馆仅为编制者。 |
| publication-066 → institution-032（source） | published_by | 同上，来源句同一条证据，target 应为香港市政局。 |
| john-ruskin → camilo-mori | influenced | 引文主语为威廉·莫里斯与工艺美术运动，target 卡米洛·莫里未出现；且泛泛“影响”不建。 |
| john-ruskin → elizabeth-reese | influenced | 同上，target 伊丽莎白·里斯未出现。 |
| publication-097 → institution-062（source） | published_by | 证据句主语错位。句中“美术研究杂志社出版”的宾语是《世界美术》，不是《现代绘画简史》；后者实际由上海人民美术出版社出版。 |
| publication-098 → institution-062（source） | published_by | 证据句未提及《中国美术史》，仅并列出现王伯敏，不能据此建立出版关系。 |
| publication-099 → institution-062（source） | published_by | 《西方现代美术流派简介》是刊于《世界美术》杂志的文章；句中出版关系属于杂志社与《世界美术》，非该文直接出版者。 |
| publication-101 → institution-062（source） | published_by | 证据句未提及《德国的书籍艺术》，属共用无关证据。 |
| publication-102 → institution-062（source） | published_by | 证据句未提及《装帧》，属共用无关证据。 |
| bauhaus → copenhagen | located_at | 引文主语错位。“位于哥本哈根”的主语是合作协会 Den Permanente，与包豪斯无关。 |

## 特别检查结论

- publication 的 target：通过的 15 条 authored_by 均为该书作者/主编；通过的 4 条 published_by 均指向实际出版者（上海人民美术出版社、美术研究杂志社、香港市政局）。香港博物馆因仅“编制”被拒。
- work 的 target：通过的 6 条 created_by 均指向图注或原句明确的设计者（布劳耶、拜耳、施密特、莫霍利-纳吉、贾延良）；Gero 与 Lucia Moholy 两条因误配被拒。
- institution 的 target：pottery-workshop → dornburg 有“设于多恩堡”及“Dornburg pottery-workshop”佐证，方向为机构—所在地，通过。
