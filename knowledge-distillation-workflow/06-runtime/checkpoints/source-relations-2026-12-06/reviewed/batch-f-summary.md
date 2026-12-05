# 来源关系抽取小结：batch-f（2026-12-06 窗口）

## 范围

四个窗口文件共 124 段，逐段核对原文：

- `2020-margolin-whd2-ch33-africa.jsonl`（40 段）
- `1919-gropius-bauhaus-manifesto-en.jsonl`（4 段）
- `2020-margolin-whd2-ch21-weimar.jsonl`（40 段）
- `2020-margolin-whd2-ch27-italy-germany-ussr-portugal.jsonl`（40 段）

输出：`reviewed/batch-f.jsonl`（仅通过条目）。

## 通过数

**4 条**（tier1 3，tier2 1）。

| 来源 | 段数 | 通过 | 有条目段 | influenced | created_by |
|---|---:|---:|---:|---:|---:|
| 2020-margolin-whd2-ch33-africa | 40 | 0 | 0 | 0 | 0 |
| 1919-gropius-bauhaus-manifesto-en | 4 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd2-ch21-weimar | 40 | 3 | 2 | 3 | 0 |
| 2020-margolin-whd2-ch27-italy-germany-ussr-portugal | 40 | 1 | 1 | 0 | 1 |
| 合计 | 124 | 4 | 3 | 3 | 1 |

## 通过条目

| # | source | target | 类型 | tier | 证据行 |
|---:|---|---|---|---|---|
| 1 | catherine-beecher | grete-schutte-lihotzky | influenced | tier1 | ch21 L319 |
| 2 | christine-frederick | grete-schutte-lihotzky | influenced | tier1 | ch21 L319 |
| 3 | ludwig-hohlwein | john-heartfield | influenced | tier2 | ch21 L35 |
| 4 | futura-typeface | paul-renner | created_by | tier1 | ch27 L419 |

- L319 一句话支持 2 条 influenced：许特·利霍茨基的合理化家居观点“受……凯瑟琳·比彻……和克里斯汀·弗雷德里克……的激发”，两位影响者各自建边。
- L35 以“出于年轻时对……霍尔韦恩海报艺术的仰慕”说明哈特菲尔德赴慕尼黑学习商业艺术，属仰慕—动机链，未出现“影响”一词，降为 tier2。
- L419 明确 Futura 为保罗·伦纳的字体，由鲍尔铸字厂发布。

## 类型与方向

| 类型 | 方向 | 条数 |
|---|---|---:|
| influenced | person → person | 3 |
| created_by | work → person | 1 |

未产出 `authored_by`、`associated_institution`、`located_at`、`occurred_at`、`published_by`：窗口内缺少同时具备双方 slug 与明确谓词的条目（详见下节）。

## 拒绝原因（按来源）

### ch33-africa（40 段全部拒绝）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 28 | 作者或著作 slug 缺失；“New York: Yale University Press”等仅有出版地/出版社，按既有口径不作 located_at/published_by |
| 并列列举或泛论 | 6 | L395 卡桑德拉/科林/卡路仅并列比较；L237 祖鲁工艺泛述 |
| 同名异实体 | 4 | `thomas`（托马斯·巴洛）≠ Lynn M. Thomas；`fernand-braudel`（史学家）≠ Roger Broders；`william`（特威德）≠ George Alfred Williams；`roy` 仅存名 |
| 目标 slug 缺失 | 2 | L340 报纸编辑受华盛顿/杜波依斯激励，受影响端为“许多编辑”无 person slug；L346 阿尔帕萨尼、Claridade 创始人及刊物均无 slug |

### 1919-bauhaus-manifesto-en（4 段全部拒绝）

宣言正文仅有“艺术学校”“工匠”“行会”“建筑”等通名 slug，无 person/institution/publication 实体对，也没有受控关系谓词两端，全部拒绝。

### ch21-weimar（40 段拒绝 38）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献综述条目 | 26 | 作者或著作 slug 缺失；`das-neue-frankfurt` 为期刊而非论著，`merz-magazine` 为《墨茨》杂志而非“Merz to Emigre”一书 |
| 图注/OCR 残片 | 3 | L115、L39、L393 图注仅版权与收藏信息 |
| 并列列举/泛论 | 6 | L275 瓦西里椅/西斯卡椅无 work slug；L431 斯坦科夫斯基为“他的一名学生”缺机构 slug；L566 四人编者并列 |
| 同名异实体或类型不符 | 3 | L550 `museum-of-modern-art` 为出版社/收藏机构，无 publication slug；L545 `utopia` 在库中为另一《乌托邦》出版物，非《乌托邦的奋斗》；L496 书名含魏玛/德绍/柏林/芝加哥不作 located_at |

另：L188 佩特里“为 KPM 提供的设计”属委托设计而非明确任职，按既有口径（“仅为……设计”不作 associated_institution）拒绝。

### ch27-italy-germany-ussr-portugal（40 段拒绝 39）

| 原因 | 段数 | 说明 |
|---|---:|---|
| 书目/文献条目 | 25 | 作者或著作 slug 缺失；`visual-design`、`element` 等为术语而非书名/字体作品 |
| 并列列举 | 5 | L145 七人组成员逐人并列（且 `gruppo` 在库中为“四九集团”，同名异实体）；L327 莱帕普/宾德尔/霍尔韦恩/马特为受影响者举例 |
| 同名异实体/截断 | 5 | `alexander`（泛指）≠ Lavrentiev/De Grand；`victoria`（V&A）≠ Victoria E. Bonnell；`georges-lepape` 为 VOGUE 封面 work 而非人物 |
| 目标 slug 缺失或类型不符 | 4 | L24 墨索里尼创办《意大利人民》无 publication slug；L333 Officine Grafiche Ricordi 所在米兰不在候选；L351 “威尼斯体”无 work slug；L15 马里内蒂/巴尔博无 slug |

## 边界处理

- `utopia`（L545）虽与书名《乌托邦的奋斗》字面重合，但库内该 KU 为 1938 年包豪斯文献语境下的另一出版物，按同名异实体拒绝，不建 `published_by`。
- `gruppo`（L145）库内标题为“四九集团”，与文中 Gruppo 7 不符，成员关系亦属并列列举，整体拒绝。
- `georges-lepape`（L327）在库中类型为 work（1927 年《VOGUE》封面），不能作 influenced 的 person 端点，拒绝。
- `house`（L350）库内为“阿姆霍恩住宅”，与图根德哈特住宅同名异实体，拒绝 located_at。
- 仅出现于书名/文章标题、或仅有出版地/出版社信息的实体，不升级为 `located_at`/`published_by`。

## 校验

- 每条 `source_slug`、`target_slug` 均在该窗口 `candidate_slugs` 内，并在 `03-knowledge/units/_index.json` 核对类型（person/work）。
- 每条 `evidence_quote` 已用脚本逐条验证为对应窗口 `text` 的逐字子串。
- `evidence_ref` 统一为 `source_file#Lx-Ly`，行号取窗口 `line_start`/`line_end`。
- 未改动知识库，未执行 Git 操作。
