# 来源关系抽取小结：batch-g（2026-12-06 窗口）

## 范围

四个窗口文件共 160 段，逐段核对原文：

- `2020-margolin-whd1-ch02-early-civilizations.jsonl`（40 段）
- `2020-margolin-whd2-ch23-britain.jsonl`（40 段）
- `2020-margolin-whd1-ch17-euro-american-modern.jsonl`（40 段）
- `2020-margolin-whd2-ch31-commonwealth.jsonl`（40 段）

输出：`reviewed/batch-g.jsonl`（仅通过条目）。

## 通过数

**10 条**（tier1 7，tier2 3）。

| 来源 | 段数 | 通过 | 有条目段 | authored_by | influenced | associated_institution |
|---|---:|---:|---:|---:|---:|---:|
| 2020-margolin-whd1-ch02-early-civilizations | 40 | 0 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd2-ch23-britain | 40 | 0 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd1-ch17-euro-american-modern | 40 | 6 | 6 | 2 | 2 | 2 |
| 2020-margolin-whd2-ch31-commonwealth | 40 | 4 | 3 | 1 | 2 | 1 |
| 合计 | 160 | 10 | 9 | 3 | 4 | 3 |

## 通过条目

| # | source | target | 类型 | tier | 证据行 |
|---:|---|---|---|---|---|
| 1 | american-design-ethic | arthur-pulos | authored_by | tier1 | ch17 L651 |
| 2 | objects-of-desire | adrian-forty | authored_by | tier1 | ch17 L643 |
| 3 | aubrey-beardsley | paul-iribe | influenced | tier2 | ch17 L297 |
| 4 | erhard-ratdolt | william-morris | influenced | tier1 | ch17 L437 |
| 5 | frank-pick | london-underground | associated_institution | tier1 | ch17 L342 |
| 6 | duncan-grant | omega-workshops | associated_institution | tier1 | ch17 L338 |
| 7 | charles-robert-ashbee | guild-of-handicraft | associated_institution | tier1 | ch31 L77 |
| 8 | art-and-industry | herbert-read | authored_by | tier1 | ch31 L299 |
| 9 | william-morris | jeh-macdonald | influenced | tier2 | ch31 L658 |
| 10 | john-ruskin | jeh-macdonald | influenced | tier2 | ch31 L658 |

- L651：原文“亚瑟·普罗（Arthur Pulos）的《美国设计理论》（American Design Ethic）”直接署名；该 KU 全称即 *American Design Ethic: A History of Industrial Design to 1940*（原句把书名拆成两部，仍为同一著作）。
- L643：原文“埃德里安·富迪（Adrian Forty）……《欲望……》（Objects of Desire…）”直接署名；副题“from Wedgwood to IBM”与库内“since 1750”版本不同，但作者与主书名一致，KU 自身亦记有 `authored_by → adrian-forty`。
- L297：艾里布绘画“带有……比亚兹莱插画风格的痕迹”，属风格影响，未用“影响”一词，降为 tier2。
- L437：原文明确拉特多尔特的书是莫里斯的“灵感源头”。
- L342：原文称弗兰克·皮克为伦敦地铁“宣传主任”，属明确任职。
- L338：原文称欧米茄工坊由邓肯·格兰特与瓦妮莎·贝尔“共同指导”。
- L77：原文称“阿什比的手工艺行会（Guild of Handicraft）”，明确人物与行会的从属/创办关系。
- L299：原文“赫伯特·里德（Herbert Read）的《艺术与工业》（Art and Industry）”直接署名。
- L658/869：所引史泰西文章标题 *The Influence of Morris, Ruskin, and Crane on J.E.H. Macdonald* 明示影响；因属文献标题而非正文叙述，且三位影响者并列，降为 tier2，仅取有 slug 的莫里斯、拉斯金两条（克兰无 slug）。

## 类型与方向

| 类型 | 方向 | 条数 |
|---|---|---:|
| authored_by | publication → person | 3 |
| influenced | person → person | 4 |
| associated_institution | person → institution | 3 |

未产出 `located_at`、`occurred_at`、`published_by`、`created_by`：窗口内缺少同时具备双方 slug 与明确谓词的条目（详见下节）。

## 拒绝原因（按来源）

### ch02-early-civilizations（40 段全部拒绝）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 16 | 作者或著作 slug 缺失；仅有“London: Chatto & Windus”“New York: Harry N. Abrams”等出版地/出版社，不升级为 `located_at`/`published_by` |
| 图注/版权信息 | 12 | 仅藏品名、版权方（如 The Metropolitan Museum of Art、The Art Archive/Alamy），无关系谓词 |
| 无实体对或泛论 | 8 | L29 工匠/祭司阶层泛述；L140 米诺斯陶器；L146 线形文字；L152 哈拉帕城市；L109 纸莎草；均无可连接的 person/institution 双方 slug |
| 同名异实体 | 4 | `henry` 为亨利·阿诺德≠Henry Hodges；`edward-lucie-smith` 仅书名出现，著作无 slug；`metropolitan-museum-of-art` 仅版权方，非著作出版者 |

### ch23-britain（40 段全部拒绝）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献综述条目 | 27 | 作者或著作 slug 缺失；`view-from-the-interior` 为编著文集且原文为“eds.”（编辑而非著述），无 `edited_by` 类型；`design-council` 等仅出版者 |
| 图注/版权信息 | 4 | 仅 The Wolfsonian 藏品号与摄影者，无关系谓词 |
| 并列列举/泛论 | 6 | L9 十余位海报艺术家并列；L380 传记丛书作者并列；L384、L390 文献作者并列；L128 库珀/克利夫并列比较；L313 字体列表 |
| 同名异实体/截断 | 3 | `henry-cole` 为亨利·科尔≠Eric Kirkham Cole；`william` 为威廉·特威德≠William Lyons/Stanfield；`lyons` 为地名≠William Lyons；`mars` 为罗马神≠MARS 组织 |

另：L70 P.E.L. 仅“雇用伯纳德设计椅子”、L176 捷豹创立者无 slug、L282 莫里森/弗莱隆学会无 slug，均因缺一端 slug 拒绝。

### ch17-euro-american-modern（40 段拒绝 34）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献综述条目 | 20 | 作者或著作 slug 缺失；`objects-of-desire` 等已单列通过；`house` 为“阿姆霍恩住宅”≠《The English House》，同名异著作 |
| OCR 残片/乱码 | 5 | L169—171、L568、L588—592、L594—600 为无法识读的 OCR 片段，无有效实体对 |
| 图注/版权信息 | 2 | L181—182、L173—175 仅 Wolfson 藏品与摄影者 |
| 并列列举 | 4 | L547 五位插画家并列；L242 贝尔维/克莱肯斯并列；L289 德洛内/巴克斯特/斯特拉文斯基等并列；L222 艺术家群像 |
| 同名异实体/类型不符 | 3 | `bell` 为无身份“贝尔（Bell）”，不能坐实 Vanessa Bell；`georges-lepape` 为 1927 年《VOGUE》封面 work，不能作 influenced 人物端点；`j-c` 为 J C 琼斯≠J.C. Leyendecker |

另：L133 `kunstgewerbeschule` 虽字面吻合“工艺美院”，但库内为霍夫曼、莫泽语境下的通用“应用艺术学院”，非贝伦斯任董事的杜塞尔多夫分校，按同名异实体拒绝；L645 贝伦斯与 AEG 仅共现于书名，未作 `associated_institution`。

### ch31-commonwealth（40 段拒绝 36）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献条目 | 22 | 作者或著作 slug 缺失；`ecole-du-meuble`、`canadian-handicrafts-guild` 等仅作书名主题出现，非关系谓词；出版者/出版地不作 `published_by`/`located_at` |
| 图注/版权信息/乱码 | 3 | 无有效实体对 |
| 并列列举/泛论 | 6 | L449 十余位海报艺术家并列；L483 艺术家并列；L192 七人画派成员并列；L198 布里格登艺术家并列；L654 文献作者并列；L662 专著作者并列 |
| 同名异实体/截断 | 5 | `william` 为威廉·特威德≠William Grenfell/William Grant；`henry` 为亨利·阿诺德≠Henry Gordon Green；`wright` 为赖特≠Virginia Wright；`simon` 为 Simon & Schuster≠Simon Jackson；`cecil` 为塞西尔·怀特≠Cecil Hartt；`nash` 为纳什汽车≠Arthur Nash |

另：L216 乔治·哈姆“任宣传部门主管”一句未在本段明示该部门属 CPR，需跨句补全，按不明确拒绝；L351 格里芬夫妇“曾为赖特工作”因夫妇无 slug 而目标缺失，拒绝。

## 边界处理

- `kunstgewerbeschule`（ch17 L133）库内为通用“应用艺术学院”，描述指向霍夫曼、莫泽 1900 年任教语境，与杜塞尔多夫工艺美院非同一实体，拒绝 `peter-behrens → kunstgewerbeschule`。
- `bell`（ch17 L338）库内仅“贝尔（Bell）”，无名字/身份信息，不能等同于 Vanessa Bell，拒绝其 `associated_institution`。
- `georges-lepape`（ch17 L297）库内类型为 work（1927 年《VOGUE》封面），不能作 `influenced` 的人物端点；同句莱帕普对波烈画册的设计亦因 work 无 slug 未建边。
- `american-design-ethic`、`objects-of-desire` 的原文副题与库内标题有版本差异，但作者与主书名一致，且 KU 正文已载 `authored_by`，按同一著作接受。
- 仅出现于书名/文章标题、或仅有出版地/出版社信息的实体，不升级为 `located_at`/`published_by`（如 ch23 L435 Open University Press、L492 Design Council）。
- ch31 L658 为所引文章标题明示的影响，属文献标题证据，统一降为 tier2，并注明出处性质。

## 校验

- 每条 `source_slug`、`target_slug` 均在该行 `candidate_slugs` 内，并在 `03-knowledge/units/_index.json` 核对类型（person/publication/institution）。
- 每条 `evidence_quote` 已用脚本逐条验证为对应窗口 `text` 的逐字子串（10/10 通过）。
- `evidence_ref` 统一为 `source_file#Lx-Ly`，行号取窗口 `line_start`/`line_end`。
- 未改动知识库，未执行 Git 操作。
