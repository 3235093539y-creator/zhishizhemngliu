# 来源关系抽取小结：batch-i（2026-12-06 窗口）

## 范围

四个窗口文件共 160 段，逐段核对原文：

- `2020-margolin-whd2-ch22-france.jsonl`（40 段）
- `2020-margolin-whd2-ch32-near-middle-east.jsonl`（40 段）
- `2020-margolin-whd1-ch05-asia-africa-americas.jsonl`（40 段）
- `2020-margolin-whd2-ch30-latin-america-chile-argentina.jsonl`（40 段）

输出：`reviewed/batch-i.jsonl`（仅通过条目）。

## 通过数

**1 条**（tier1 1，tier2 0）。

| 来源 | 段数 | 通过 | 有条目段 | created_by |
|---|---:|---:|---:|---:|
| 2020-margolin-whd2-ch22-france | 40 | 1 | 1 | 1 |
| 2020-margolin-whd2-ch32-near-middle-east | 40 | 0 | 0 | 0 |
| 2020-margolin-whd1-ch05-asia-africa-americas | 40 | 0 | 0 | 0 |
| 2020-margolin-whd2-ch30-latin-america-chile-argentina | 40 | 0 | 0 | 0 |
| 合计 | 160 | 1 | 1 | 1 |

## 通过条目

| # | source | target | 类型 | tier | 证据行 |
|---:|---|---|---|---|---|
| 1 | futura-typeface | paul-renner | created_by | tier1 | ch22 L307 |

- L307：“佩尼奥并没有像保罗·伦纳的‘未来体’（Futura）……相似的现代主义无衬线字体，因此他购买了‘未来体’的法国版权”。所有格“保罗·伦纳的‘未来体’”明确 Futura 的设计者；同句只是把佩尼奥的字体与 Futura、Gill Sans 作比较，并述其购买法国版权，不影响作者归属。
- 该关系在 ch27、ch28、ch12 等既有窗口已有独立证据；本条为 ch22 本窗口的独立来源行，不是同段共现推断。

## 类型与方向

| 类型 | 方向 | 条数 |
|---|---|---:|
| created_by | work → person | 1 |

未产出 `authored_by`、`associated_institution`、`located_at`、`occurred_at`、`influenced`、`published_by`：窗口内缺少同时具备双方 slug 与明确谓词的条目（详见下节）。

## 拒绝原因（按来源）

四个窗口以章末参考书目、图注和文献综述为主，共 159 段拒绝。候选 slug 中含大量二字碎片（如 `be`、`ma`、`er`、`in`）及同名异实体，按“只用 candidate_slugs、拒绝姓氏截断/同名异人/并列列举/泛论、不确定即拒绝”处理。

### ch22-france（40 段拒绝 39）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 21 | L333—L415 的作者、著作多无对应 slug；L415 仅书名提及 `le-corbusier`，L400 仅有泛称 `robinson`（非 Julian Robinson），均不建 authored_by。 |
| 图注/版权行 | 3 | L148-150、L166-168、L188-190 仅有作品名、年代与版权信息，无受控关系两端。 |
| 叙述段缺端点或为并列/合作 | 15 | L17 公司成员列举但公司无 slug；L19 福洛“为迈耶-格雷夫设计”非明确任职，按既有口径不作 associated_institution；L69 勒·柯布西耶与奥泽方共同创办/撰文，刊物无 slug 且无方向性关系；L98 马莱特-史提文斯受麦金托什/霍夫曼启发（二者无 slug），德劳内夫妇为婚姻/合作；L119 创始成员并列且联盟无 slug；L259 卡皮耶罗影响后辈（无 slug），立体主义/纯粹主义非候选；L286 师生列举且柯林非候选；L301 奥里奥尔体在乔治·佩尼奥领导下由造字厂生产，乔治非候选、查尔斯非作者。 |

边界：L19 `paul-follot` 与 `la-maison-moderne` 同段出现，但原文只说“福洛为迈耶-格雷夫设计铜器、珠宝和纺织品”，且“拉麦森现代”是迈耶-格雷夫的工作室；设计委托不等于任职，拒绝。

### ch32-near-middle-east（40 段全部拒绝）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 31 | L1018—L1259 的作者与著作多无 slug；L1028 虽同段出现 `charles-robert-ashbee`、`palestine`、`tel-aviv`，但为人—地并列，located_at 不适用于 person，且无机构端点。 |
| 叙述段缺端点或同名异实体 | 9 | L7 奥斯曼帝国为 polity、伊斯坦布尔为 place，无受控方向；L192 报纸创办人/出版商无 slug；L200 `al-hilal` 为刊物《新月》，而原文“新月出版公司（Dar al-Hilal）”是出版社，同名异实体/类型不符；L208 `alexander` 为泛称，非 Alexander Saroukhan；L326 仅提及拉斯金对中世纪的赞美，无关系谓词；L447 拉维夫与康定斯基、阿尔博斯“一起学习”，非影响关系且拉维夫无 slug，`dessau-bauhaus` 为 period 非 institution；L552 移民设计师并列；L621 斯坦伯格兄弟影响特拉维夫艺术家，两端均无 slug；L645 埃沙依字体设计无对应 work slug。 |

边界：L1026 `worlds-fair` + `new-york` 对应“1939—1940 年纽约世界博览会”，但 `worlds-fair` 是 series（泛指世界博览会），不是该届 event，按同名/泛化拒绝，不建 occurred_at。

### ch05-asia-africa-americas（40 段全部拒绝）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 21 | L211—L269 作者、著作多无 slug；L265 `thomas` 为托马斯·巴洛，非 Thomas Christensen，按同名异人拒绝；L269 `metropolitan-museum-of-art` + `new-york` 仅为“New York: The Metropolitan Museum of Art”出版/网站信息，按既有口径不作 located_at。 |
| 图注/版权行 | 9 | L108-110 “版权信息：Victoria and Albert Museum, London”属图注版权行，按 batch-f/h 口径不作 located_at；L193-195 芝加哥艺术学院无城市 slug；其余图注无实体对。 |
| 叙述段缺端点/类型不符 | 10 | L33、L41、L67、L120、L128、L136、L157、L163、L169 无同时具备 slug 的关系两端；L140 `ashoka` 为“阿育王台灯”work，非阿育王本人，类型不符。L169 `ch28-publication-546`《财富》只是与泛词“财富”字面重合，非该刊。 |

### ch30-latin-america-chile-argentina（40 段全部拒绝）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献综述条目 | 14 | L475—L563 作者、著作多无 slug；L523 `caras-y-caretas` + `buenos-aires` 出自书名“Caras y Caretas as a Reflection of Buenos Aires”，且 located_at 不接受 publication→place；L557 文章与作者均无 slug，`design-issues` 仅为期刊。 |
| 叙述段缺端点/同名/类型不符 | 26 | L71 伊斯米特创办的学校无 institution slug；L93 `broadway` 为“百老汇大街”place，非 Benton 设计的 Broadway 字体，类型不符；L107 蜿蜒出版社由爱德华兹创办，创办人无 slug；L112 `william` 为 William “Boss” Tweed，非 William Phillips；L211 `chair` 为泛称椅子，非 BKF 椅，三位建筑师无 slug；L232 曹无对应刊物 slug（`caras-y-caretas` 不在该段候选）；L275 罗西“为逃离墨索里尼”非受控关系；L367 加拉加斯学校无 slug；L465 洛克威尔为《星期六晚邮报》绘制封面，属 illustrated_by（不在允许类型内），且该刊为 publication 非 institution；L475/L505 `henry` 为亨利·阿诺德，非 Henry Hirsch/Kirsch。 |

## 边界处理

- 仅出现于书名/文章标题的实体不升级为关系端点（如 ch22 L415 的 Le Corbusier、ch30 L523 的 Caras y Caretas）。
- 版权行、出版地/出版社信息不作 `located_at`/`published_by`（ch05 L108 的 V&A+London、L269 的 Met+New York；与 batch-f/h 口径一致）。
- 并列列举、共同创办、婚姻/合作关系不转写为 `influenced`（ch22 L69、L98、L119；ch32 L447、L552）。
- 类型不符即拒绝：polity 不作 institution（ch22 L140 贝尔·盖迪斯）、place 不作 work（ch30 L93 Broadway）、period 不作 institution（ch32 L447 德绍包豪斯）、series 不作 event（ch32 L1026 世界博览会）。

## 校验

- 每条 `source_slug`、`target_slug` 均在该段 `candidate_slugs` 内，并在 `03-knowledge/units/_index.json` 核对类型（work、person）。
- `evidence_quote` 已用脚本逐条验证为对应段 `text` 的逐字子串。
- `evidence_ref` 为 `source_file#L307-L307`，行号取窗口 `line_start`/`line_end`。
- 未改动知识库，未执行 Git 操作。
