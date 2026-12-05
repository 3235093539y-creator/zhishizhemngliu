# 来源关系抽取小结：batch-h（2026-12-06 窗口）

## 范围

四个窗口文件共 160 段，逐段核对原文：

- `2020-margolin-whd2-ch35-asia-china-siam.jsonl`（40 段）
- `2020-margolin-whd1-ch09-exhibition-era-britain.jsonl`（40 段）
- `2020-margolin-whd1-ch04-medieval-europe-islam.jsonl`（40 段）
- `2020-margolin-whd2-ch24-western-southern-europe.jsonl`（40 段）

输出：`reviewed/batch-h.jsonl`（仅通过条目，共 7 条）。

## 通过数

**7 条**（tier1 6，tier2 1）。

| 来源 | 段数 | 通过 | 有条目段 | authored_by | located_at | influenced |
|---|---:|---:|---:|---:|---:|---:|
| 2020-margolin-whd2-ch35-asia-china-siam | 40 | 0 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd1-ch09-exhibition-era-britain | 40 | 4 | 3 | 3 | 0 | 1 |
| 2020-margolin-whd1-ch04-medieval-europe-islam | 40 | 1 | 1 | 1 | 0 | 0 |
| 2020-margolin-whd2-ch24-western-southern-europe | 40 | 2 | 2 | 1 | 1 | 0 |
| 合计 | 160 | 7 | 6 | 5 | 1 | 1 |

## 通过条目

| # | source | target | 类型 | tier | 证据行 |
|---:|---|---|---|---|---|
| 1 | grammar-of-ornament | owen-jones | authored_by | tier1 | ch09 L258 |
| 2 | wissenschaft-industrie-und-kunst | gottfried-semper | authored_by | tier1 | ch09 L91 |
| 3 | gottfried-semper | henry-cole | influenced | tier2 | ch09 L91 |
| 4 | pioneers-of-modern-design | nikolaus-pevsner | authored_by | tier1 | ch09 L254 |
| 5 | a-history-of-graphic-design | philip-b-meggs | authored_by | tier1 | ch04 L205 |
| 6 | fragile-innovation | artemis-yagou | authored_by | tier1 | ch24 L775 |
| 7 | sivitanidios-school | athens | located_at | tier1 | ch24 L717 |

- 第 1 条：原文“欧文·琼斯（Owen Jones）最重要的文献《装饰法则》（The Grammar of Ornament）”直接给出著作—作者归属。
- 第 2 条：“1852年，森佩尔用德语出版了一本小书《科学、工业与艺术》”为明确的作者—出版动作。
- 第 3 条：森佩尔的博物馆主张被称为“促使亨利·科尔建立产品博物馆……和之后南肯辛顿博物馆的原因”，属带“很可能”的推测性因果，降为 tier2。
- 第 4 条：“佩夫斯纳的《现代设计的先驱们……》是一本叙述体文献”，作者明确。
- 第 5 条：“菲利普·梅格斯（Philip Meggs）的《平面设计史》（A History of Graphic Design）”，作者明确。
- 第 6 条：“阿蒂米斯·亚戈（Artemis Yagou）的《脆弱的创新：希腊设计史》”，作者明确。
- 第 7 条：“1926年在雅典成立的斯维塔蒂斯工艺美术学校”，机构—地点关系明确。

## 类型与方向

| 类型 | 方向 | 条数 |
|---|---|---:|
| authored_by | publication → person | 5 |
| located_at | institution → place | 1 |
| influenced | person → person | 1 |

未产出 `created_by`、`associated_institution`、`occurred_at`、`published_by`：窗口内相关实体对缺少 slug 或明确谓词（详见下节）。

## 拒绝原因（按来源）

### ch35-asia-china-siam（40 段全部拒绝）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 24 | 作者或著作 slug 缺失；`design-issues` 为期刊而非王文；`guggenheim-museum`+“New York”、出版社地址等仅有出版信息的组合不作 located_at/published_by |
| 目标 slug 缺失 | 10 | 高剑父任职的工业美术委员会/学校、张光宇《近代工艺美术》、丰子恺相关著作、泰国艺术教育机构等均无对应 slug |
| 同名异实体 | 4 | `academy-of-art` 库内为清华大学美术学院，非上海美术专科学校；`industrial-art` 为《工业艺术》刊物，非工业美术委员会；`nati` 为娜蒂研究所等 |
| 并列列举/泛论 | 2 | L264 墨索里尼、希特勒并提；L338 泰国艺术教育泛述 |

### ch09-exhibition-era-britain（40 段拒绝 36）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献综述条目 | 26 | 作者或著作 slug 缺失；仅有“New Haven and London: Yale University Press”等出版地/出版社信息，不升级为 located_at/published_by |
| 并列列举 | 5 | L53 拉斯金、伊斯特莱克、莫里斯并列“支持”普金原则；L125 装饰研究作者并列；L258 多位学者并列 |
| 同名异实体/截断 | 3 | 无 `pugin` 人物 slug，仅有 `contrasts-pugin` 出版物；`ch11-polity-199` 实为“水晶宫”而非政体；`ford` 为福特公司 |
| 图注/OCR 残片 | 2 | L199、L205 等大幅 OCR 乱码，无可用实体对 |

边界：L258 “作者分别是……麦肯德里克、布鲁尔、普拉姆”与随后“还包括了《消费社会的诞生》”分属两句，作者与具体书名的对应需跨句推断，按“不确定即拒绝”未建 authored_by。L57-59 一类“版权信息：Victoria and Albert Museum, London”属图注版权行，按 batch-f 口径不作 located_at。

### ch04-medieval-europe-islam（40 段拒绝 39）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/图注条目 | 22 | 作者或著作 slug 缺失；图注仅版权与收藏信息 |
| 目标 slug 缺失 | 9 | 吉姆佩尔《中世纪机器》《大教堂建设者》、皮雷纳著作、林堡兄弟、格罗斯泰斯特等无 slug |
| 并列列举/泛论 | 5 | L82 维拉尔与培根并列比较；L90 三座大教堂并列；L173 摩尔陶器传播泛述 |
| 同名异实体 | 3 | `muhammad` 与巴努·穆萨兄弟无关；`william` 与威廉·莫里斯不符；`ch11-movement-264` 为“现实主义” |

边界：L119 “这类书籍的装饰美学启发了……威廉·莫里斯”中，施动端为“这类书籍”（手抄本），无对应 work slug，无法建 influenced。

### ch24-western-southern-europe（40 段拒绝 38）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献综述条目 | 30 | 绝大多数为著作与展览目录条目，作者或著作 slug 缺失（如《设计现代性》《风格派环境》《我的生活故事》等） |
| 目标 slug 缺失 | 5 | L459 马克斯·比尔在包豪斯学习，但该段候选无 `bauhaus`；L598 珀尔茨希的门徒、L625 谢雷特对里巴斯的影响，受影响端均无 slug |
| 同名异实体 | 2 | L324 的 `expo` 库内为“1958 年布鲁塞尔万国博览会”，非文中 1925 年巴黎装饰艺术博览会；`ch18-polity-233` 实为“装饰艺术” |
| 并列列举 | 1 | L761 多位编者/作者并列，且多为书目信息 |

## 校验

- 每条 `source_slug`、`target_slug` 均在该窗口记录的 `candidate_slugs` 内，并在 `03-knowledge/units/_index.json` 核对存在性与类型。
- 每条 `evidence_quote` 已用脚本逐条验证为对应 `text` 及 `02-sources` 原文对应行的逐字子串。
- `evidence_ref` 统一为 `source_file#Lx-Ly`，行号取窗口 `line_start`/`line_end`。
- 未改动知识库，未执行 Git 操作。
