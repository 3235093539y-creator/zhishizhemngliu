# Margolin 四篇来源关系复核小结（B 组）

日期：2026-12-06
输入窗口：`source-relations-2026-12-06/` 下 Margolin 四篇，各 40 段。
输出：`reviewed/margolin-b.jsonl`（仅通过条目，共 18 条）。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | associated_institution | influenced |
|---|---:|---:|---:|---:|---:|---:|
| 2020-margolin-whd1-ch08-industrial-revolution | 40 | 5 | 2 | 5 | 0 | 0 |
| 2020-margolin-whd1-ch14-canada-australia-nz | 40 | 5 | 2 | 0 | 4 | 1 |
| 2020-margolin-whd2-ch29-latin-america-cuba-mexico-brazil | 40 | 2 | 2 | 1 | 0 | 1 |
| 2020-margolin-whd2-ch25-central-eastern-europe | 40 | 6 | 4 | 4 | 1 | 1 |
| 合计 | 160 | 18 | 10 | 10 | 5 | 3 |

通过窗口：

- ch08：L707、L705（共 2 段）。
- ch14：L74、L84（共 2 段）。
- ch29：L589、L310（共 2 段）。
- ch25：L730、L207、L60、L304（共 4 段）。

## 类型分布（合计）

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| authored_by | publication → person | 10 | “X 的《著作》”“共同编著”“由他主编”“经常刊登 X 的文章”等直接署名 |
| associated_institution | person → institution | 5 | “美术部雇用”“其他为公司工作的艺术家”“马列维奇的 UNOVIS 集团”等明确归属/任职 |
| influenced | person/movement → person/movement | 3 | “观念对他影响很深”“深受……影响”“曾受……影响”等明确影响谓词 |
| created_by / located_at / occurred_at / published_by | — | 0 | 窗口内无同时具备双方 slug 与明确谓词的条目 |

其中 `objects-of-desire -> adrian-forty` 在 Lees 篇与 ch08 中均出现，因原文证据与出处不同，分别保留。

## 拒绝原因（按窗口计）

同一窗口可能存在多重原因，下表按主要原因归类。

### ch08（40 窗口中拒绝 38）

| 原因 | 窗口数 |
|---|---:|
| 非陈述性内容：拉丁文/外文残片、广告页、图注、表格说明 | 27 |
| 书目或人名条：作者/作品 slug 缺失、截断，或同名异实体 | 11 |

### ch14（40 窗口中拒绝 38）

| 原因 | 窗口数 |
|---|---:|
| 书目/版权信息：作者或作品 slug 缺失，或逐条书单罗列 | 26 |
| 人名条或图注：人名/机构/地点 slug 缺失、同名异实体，或关系类型不符 | 7 |
| 仅并列列举人物，无关系谓词 | 3 |
| 图注、外文广告残片 | 2 |

### ch29（40 窗口中拒绝 38）

| 原因 | 窗口数 |
|---|---:|
| 书目/文献列表、URL 或文末引文：作者或作品 slug 缺失 | 29 |
| 仅并列列举人物/杂志，或泛论 | 7 |
| 人物/机构/地点 slug 缺失，或关系类型不符 | 2 |

### ch25（40 窗口中拒绝 36）

| 原因 | 窗口数 |
|---|---:|
| 书目/文献列表或链接：作者或作品 slug 缺失 | 23 |
| 仅并列列举人物、机构，或泛论 | 9 |
| 图注、外文残片 | 3 |
| 同名异实体或关系类型不符 | 1 |

## 典型未采纳项

- ch08 L709：大量书目仅以 `sb`、`stein`、`roy` 等截断 slug 出现，无法构成 authored_by。
- ch08 L481：slug `atlas` 在知识库中实为洛克菲勒中心“阿特拉斯神”雕像，与《商业与政治图解》同名异实体，拒绝。
- ch08 L189/L252 等：拉丁文排版样本，无实义关系。
- ch08 L707：`edward-lucie-smith` 的《家具简史》无对应作品 slug，未收。
- ch14 L370：大量“X 的《书名》”，但作者或作品 slug 缺失/为 `simon`、`mead`、`j-e` 等截断或误配。
- ch14 L223：仅并列列举 Chevalier、Carrington、Scott 等画家；《澳大利亚新闻画报》无 slug，未收。
- ch14 L49：罗素汽车公司“设在多伦多”，但 `toronto` 不在 candidate_slugs，且 institution→institution 创建不在允许类型内。
- ch14 L94：Grip Ltd“位于多伦多”同样缺 `toronto`；Grip 杂志无 slug，Bengough→Grip 无法成立。
- ch29 L589：其余书目（Chico Homem de Melo、Vicki Gold Levi、Julieta Ortiz Gaitán 等）作者/作品 slug 缺失。
- ch29 L571：J. Walter Thompson、N.W. Ayer 在巴西设工作室，但 `brazil` 不在候选，located_at 无法成立。
- ch29 L383：SOTPE→Mexico 仅靠段落语境，非直接谓词，拒绝。
- ch29 L283：Charles Gesmar 影响“对妇女的描绘方式”，受影响端无 person/movement slug，未收。
- ch25 L724：`art-deco-3` 是装饰艺术运动，不是 Crowley 发表文章的《中欧装饰艺术》出版物，同名异实体。
- ch25 L91：`social-democrats` 指德国社民党，非捷克“社会民主党工人学院”，同名异机构。
- ch25 L188：仅列举 Teige 的合作者，无关系谓词或作品 slug。
- ch25 L60：Itten→Weimar Bauhaus 因 `weimar` 是地点、无 Bauhaus 机构 slug，未收。

## 校验

- 仅使用对应窗口 `candidate_slugs` 中的 slug；每条 `evidence_quote` 均为原文逐字子串，已用脚本逐条校验。
- 所有 source/target slug 均已在 `03-knowledge/units/_index.json` 中核对类型与所指，排除同名异实体与截断噪声。
- 未改动知识库，未执行 Git 提交。
