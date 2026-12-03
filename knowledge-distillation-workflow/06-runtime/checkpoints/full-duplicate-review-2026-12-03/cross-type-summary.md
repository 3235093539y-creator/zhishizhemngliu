# 跨类型近义候选复核（cross-type）— 2026-12-03

- 输入：`04-processing/reports/near-duplicate-audit-2026-12-03.json` 中 `same_type: false` 的 216 对
- 交叉核对：`04-processing/reports/fuzzy-boundary-audit-2026-11-29.json` 的 17 组（全部与上述 216 对有重叠，已并入本复核）
- 输出：`06-runtime/checkpoints/full-duplicate-review-2026-12-03/cross-type.jsonl`
- 本复核只做判定：未修改 `03-knowledge/`，未提交 Git。

## 统计

| 动作 | 数量 | 占比 |
|---|---:|---:|
| merge | 17 | 7.9% |
| disambiguate | 15 | 6.9% |
| keep | 184 | 85.2% |
| 合计 | 216 | 100% |

### 按类型对

| type_a / type_b | merge | disambiguate | keep | 小计 |
|---|---:|---:|---:|---:|
| publication / term | 0 | 0 | 30 | 30 |
| institution / event | 0 | 0 | 19 | 19 |
| institution / work | 0 | 1 | 14 | 15 |
| institution / publication | 0 | 1 | 7 | 8 |
| person / institution | 0 | 0 | 7 | 7 |
| publication / movement | 0 | 0 | 7 | 7 |
| place / polity | 0 | 4 | 2 | 6 |
| publication / event | 0 | 0 | 6 | 6 |
| work / publication | 0 | 0 | 6 | 6 |
| institution / place | 0 | 0 | 5 | 5 |
| polity / place | 0 | 3 | 2 | 5 |
| term / publication | 0 | 0 | 5 | 5 |
| institution / symbol | 0 | 0 | 4 | 4 |
| institution / term | 0 | 0 | 4 | 4 |
| term / device | 0 | 0 | 4 | 4 |
| term / event | 0 | 0 | 4 | 4 |
| work / event | 2 | 0 | 2 | 4 |
| institution / device | 0 | 0 | 3 | 3 |
| movement / term | 2 | 0 | 1 | 3 |
| person / work | 0 | 0 | 3 | 3 |
| place / work | 2 | 1 | 0 | 3 |
| term / movement | 3 | 0 | 0 | 3 |
| work / person | 0 | 1 | 2 | 3 |
| work / term | 1 | 0 | 2 | 3 |
| institution / person | 0 | 1 | 1 | 2 |
| movement / publication | 0 | 0 | 2 | 2 |
| person / event | 0 | 0 | 2 | 2 |
| person / publication | 0 | 0 | 2 | 2 |
| publication / institution | 0 | 0 | 2 | 2 |
| publication / series | 1 | 0 | 1 | 2 |
| publication / symbol | 0 | 0 | 2 | 2 |
| term / series | 2 | 0 | 0 | 2 |
| term / work | 0 | 0 | 2 | 2 |
| work / institution | 0 | 0 | 2 | 2 |
| work / procedure | 0 | 0 | 2 | 2 |
| device / institution | 0 | 0 | 1 | 1 |
| device / term | 0 | 1 | 0 | 1 |
| device / work | 0 | 0 | 1 | 1 |
| event / device | 0 | 0 | 1 | 1 |
| event / institution | 0 | 0 | 1 | 1 |
| event / period | 0 | 1 | 0 | 1 |
| event / place | 0 | 0 | 1 | 1 |
| event / series | 0 | 0 | 1 | 1 |
| event / work | 0 | 0 | 1 | 1 |
| institution / infrastructure | 0 | 0 | 1 | 1 |
| institution / movement | 1 | 0 | 0 | 1 |
| movement / period | 0 | 0 | 1 | 1 |
| period / movement | 0 | 0 | 1 | 1 |
| place / event | 0 | 0 | 1 | 1 |
| place / infrastructure | 1 | 0 | 0 | 1 |
| place / institution | 0 | 1 | 0 | 1 |
| place / publication | 0 | 0 | 1 | 1 |
| polity / period | 0 | 0 | 1 | 1 |
| polity / publication | 0 | 0 | 1 | 1 |
| procedure / event | 0 | 0 | 1 | 1 |
| procedure / genre | 0 | 0 | 1 | 1 |
| procedure / term | 1 | 0 | 0 | 1 |
| procedure / work | 0 | 0 | 1 | 1 |
| publication / device | 0 | 0 | 1 | 1 |
| publication / genre | 0 | 0 | 1 | 1 |
| publication / period | 0 | 0 | 1 | 1 |
| publication / place | 0 | 0 | 1 | 1 |
| publication / procedure | 0 | 0 | 1 | 1 |
| series / event | 0 | 0 | 1 | 1 |
| series / term | 0 | 0 | 1 | 1 |
| term / procedure | 1 | 0 | 0 | 1 |
| work / genre | 0 | 0 | 1 | 1 |
| work / period | 0 | 0 | 1 | 1 |
| work / symbol | 0 | 0 | 1 | 1 |
| **合计** | **17** | **15** | **184** | **216** |

## merge（17 对）

保留主类卡，删除冗余卡；来源、关系与别名应在执行合并时吸收。

| # | 类型边界 | keep | drop | 依据摘要 |
|---:|---|---|---|---|
| 1 | movement → institution | `bauhaus` | `bauhaus-movement` | 同一机构/运动；institution 卡 sub_type 已含 movement、71 来源，movement 仅 1 来源 |
| 2 | term → movement | `avant-garde` | `avant-garde-2` | 同一概念“先锋派/前卫”；term 无独立义项 |
| 3 | term → movement | `high-tech-3` | `high-tech-style` | 同一风格；term 同出第39篇且仅 1 来源 |
| 4 | infrastructure → place | `str-get` | `str-get-2` | 同一街道“斯特鲁根步行街”；place/infrastructure 同源同述 |
| 5 | place → work | `dessau-torten-2` | `dessau-torten` | 同一住宅区；place 卡描述即 work 卡对象 |
| 6 | place → work | `forbidden-city-2` | `forbidden-city` | 同一建筑群“故宫/紫禁城” |
| 7 | term → procedure | `ethnographic-techniques` | `ethnography` | 同一方法“民族志”；procedure aliases 直接含 ethnography |
| 8 | publication → series | `bauhausbucher-2` | `bauhausbucher` | 同一丛书；publication 卡 sub_type 已是 publication_series |
| 9 | term → movement | `high-tech-3` | `high-tech-2` | 同一风格异名“高技派/高科技风格” |
| 10 | term → movement | `l-esprit-nouveau-3` | `l-esprit-nouveau-2` | 同一运动/概念“新精神” |
| 11 | term → movement | `machine-aesthetics-2` | `machine-aesthetics` | 同一概念“机器美学”；term 无独立义项 |
| 12 | procedure → term | `photogram` | `photogram-2` | 同一技法“物影照片”；term/procedure 重复 |
| 13 | term → series | `bauhaus-dances-2` | `bauhaus-dances` | 同一活动系列“包豪斯舞会/舞蹈” |
| 14 | term → series | `kite-festival-2` | `kite-festival` | 同一活动系列“包豪斯风筝节” |
| 15 | event → work | `bk` | `bk-2` | 同一对象 BK-651 公交车；event 卡即设计事件，描述/来源与 work 全同 |
| 16 | event → work | `house` | `house-2` | 同一对象“阿姆霍恩”住宅；event 卡仅记建成，同源 |
| 17 | term → work | `universal-type` | `universal-type-2` | 同一字体；term 卡同源（MoMA 1938）且即指拜耳通用字体 |

## disambiguate（15 对）

两卡均保留，需补/确认双向 `disambiguation`；`drop_slug` 留空，配对写在 JSONL 的 reason 末尾。

| # | A（keep_slug） | B | 区分点 |
|---:|---|---|---|
| 1 | `pc` | `personal-computer` | 具体机器（device）vs 设计工具类型（term） |
| 2 | `world-war-i` | `world-war-i-2` | 战争事件（event）vs 历史分期（period） |
| 3 | `ocr-2` | `walter-gropius` | OCR=台湾工艺机构；Gropius 的 OCR alias 为“沃尔特·格罗（OCR 截断）”噪声 |
| 4 | `olivetti` | `olivetti-3` | 公司（institution）vs 研究专著（publication） |
| 5 | `olivetti` | `olivetti-2` | 公司（institution）vs 打字机产品（work） |
| 6 | `harvard-2` | `harvard-university` | 大学城地点（place）vs 大学（institution）；A 的 dis 指向不存在 slug |
| 7 | `italy` | `italy-2` | 地理区域（place）vs 政体（polity） |
| 8 | `mexico` | `mexico-2` | 地理区域（place）vs 政体（polity） |
| 9 | `prussia` | `prussia-2` | 地理区域（place）vs 王国政体（polity） |
| 10 | `uganda` | `uganda-2` | 地理区域（place）vs 政权（polity） |
| 11 | `ronchamp` | `ronchamp-chapel` | 教堂所在地（place）vs 朗香教堂（work） |
| 12 | `east-germany` | `east-germany-3` | 政体（polity）vs 地理区域（place）；B 的 dis 指向不存在的 east-germany-2 |
| 13 | `soviet-union` | `soviet-union-2` | 政体（polity）vs 地理区域（place） |
| 14 | `west-germany` | `west-germany-3` | 政体（polity）vs 地理区域（place）；B 的 dis 误指另一 place 卡 |
| 15 | `ocr` | `walter-gropius` | 神庙（work）vs 人物；Gropius 的 OCR alias 为 OCR 截断噪声 |

## 重点结论

1. **缺 disambiguation 的跨类型对共 18 对**（全库 44 对中的其余 26 对属 same_type，不在本次范围）。18 对已全部收口：5 对判 merge（bauhaus / avant-garde / high-tech-style / ethnography / machine-aesthetics），13 对判 disambiguate；无遗留未处理项。
2. 另发现 2 对已有消歧但**指向错误或指向不存在的 slug**，一并列入 disambiguate：`harvard-2` 的 dis 指向 `harvard`（应为 `harvard-university`）、`place/west-germany-3` 的 dis 误指 `west-germany-2`（另一 place 卡，应为 `west-germany`）。另 `place/east-germany-3` 指向不存在的 `east-germany-2`，已在对应条目的 reason 中标出。
3. **未强行合并机构/出版物、公司/产品、事件/机构**：institution/event 19 对全部 keep；institution/work 15 对中 14 对 keep、1 对 disambiguate（Olivetti 公司/打字机）；institution/publication 8 对中 7 对 keep、1 对 disambiguate（Olivetti 公司/专著）。公司与其产品、机构与其出版物均保留双卡并确认消歧。
4. **fuzzy 17 组**全部与 216 对有重叠，组内配对共 17 条：16 条 keep、1 条 merge（universal-type term→work）。其中 l-esprit-nouveau 组的 publication/term 配对为 keep，但 term 卡另行并入 movement（#182），执行 merge 后该配对消解，仅余 publication/movement 区分。原 fuzzy 审计的 12 个 disambiguate 组经描述与来源核对均为不同对象且已双向消歧，无需再改；5 个 review 组中 4 个 keep、1 个 merge。
5. **3 对链式条目**（`publication high-tech` / `term high-tech-2`、`publication l-esprit-nouveau` / `term l-esprit-nouveau-2`、`work photo-gram` / `procedure photogram-2`）的一方已在 merge 中并入他卡。执行时应先应用 merge，再把这些 keep 读作“出版物/作品 vs 存续的 movement/term”之区分；JSONL 的 reason 已注明。
6. **别名噪声导致的假阳性**保留但需后续清理 alias：`walter-gropius`（OCR 截断）、`term/institution`（以 IBM 为例）、`p-h`（PH 台灯）、`lucky-strike-2`（人名）、`whitehouse`（D. Whitehouse）。这些不是同一对象，不应合并。

## 判定口径

1. merge 仅用于同一可识别对象/概念的跨类型重复：movement/term、procedure/term、place/infrastructure、place/work、publication/series、term/series、event/work 等；判据是描述、来源、别名与 sub_type 同指，而非仅标题相似。
2. disambiguate 用于同名/近名但对象或层级不同（公司/产品、机构/事件、出版物/概念、place/polity、事件/时期、具体物/类型概念），且至少一方缺 disambiguation 或指向错误。
3. keep 用于不同对象且已有有效双向消歧；不因同名合并，也不把上下位（类型名 vs 具体器物/作品）强行合并。
4. 对 publication/term 一律保留双卡（文献载体 vs 概念），沿用 2026-11-29/30 两次 fuzzy 清理的既有口径。

## 文件

- 判定：`06-runtime/checkpoints/full-duplicate-review-2026-12-03/cross-type.jsonl`（216 行）
- 同批复核：`same-type.jsonl` / `same-type-summary.md`（27 对，另一份判定）
- 输入审计：`04-processing/reports/near-duplicate-audit-2026-12-03.json`、`04-processing/reports/fuzzy-boundary-audit-2026-11-29.json`
