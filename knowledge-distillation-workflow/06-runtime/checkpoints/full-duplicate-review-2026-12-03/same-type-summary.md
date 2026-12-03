# 同类型近义候选复核（same_type）— 2026-12-03

- 输入：`04-processing/reports/near-duplicate-audit-2026-12-03.json`
- 范围：`same_type: true` 的 27 对（共 54 张卡）
- 输出：`06-runtime/checkpoints/full-duplicate-review-2026-12-03/same-type.jsonl`
- 本复核只做判定，未修改 `03-knowledge/`，未提交 Git。

## 统计

| 动作 | 数量 | 占比 |
|---|---:|---:|
| merge | 15 | 55.6% |
| disambiguate | 11 | 40.7% |
| keep | 1 | 3.7% |
| 合计 | 27 | 100% |

### 按类型

| 类型 | merge | disambiguate | keep | 小计 |
|---|---:|---:|---:|---:|
| device | 1 | 0 | 0 | 1 |
| event | 1 | 0 | 0 | 1 |
| institution | 3 | 3 | 0 | 6 |
| movement | 1 | 1 | 0 | 2 |
| period | 2 | 1 | 0 | 3 |
| person | 1 | 0 | 0 | 1 |
| place | 1 | 0 | 1 | 2 |
| polity | 1 | 0 | 0 | 1 |
| procedure | 1 | 2 | 0 | 3 |
| publication | 3 | 1 | 0 | 4 |
| term | 1 | 3 | 0 | 4 |
| 合计 | 15 | 11 | 1 | 27 |

## merge（15 对）

保留更完整/更早的卡，删除冗余卡。

| # | 类型 | keep | drop | 依据摘要 |
|---:|---|---|---|---|
| 0 | device | radio-2 | radio-set | 同为收音机/广播接收设备；A 为 v2 且已有消歧 |
| 1 | event | bauhaus-exhibition | bauhaus-exhibition-of | 同为 1923 年魏玛包豪斯展览 |
| 4 | institution | fad-spain | fomento-de-las-artes | 同为 1903 年 FAD（Fomento de las Artes Decorativas），B 为其简称并称 ADIFAD 母体 |
| 5 | institution | hfg-ulm | ulm-school-of-design | 同为 HfG Ulm / Ulm School of Design |
| 8 | movement | romantic-movement | romanticism | 同为浪漫主义；A 的 aliases 已含 Romanticism |
| 9 | period | interwar-period | interwar | 同为战间期；B 更早且 7 来源 |
| 11 | period | the-8 | paper-period-290 | 同为 1980 年代；the-8 有 12 来源 |
| 12 | person | heidegger | martin-heidegger | 同为马丁·海德格尔 |
| 13 | place | lyons | lyon | 同为里昂；lyons 卡别名含 Lyon 且描述更完整 |
| 15 | polity | federal-republic-of-germany | federal-republic | 同为战后西德（德意志联邦共和国） |
| 16 | procedure | 2018-zhu-shuai-century-chinese-design-research-procedure-339 | ch14-procedure-401 | 同为木刻/木刻版画；A 3 来源 |
| 19 | publication | a-history-of-graphic-design | history-of-graphic-design | 同为 Meggs《A History of Graphic Design》(1983) |
| 21 | publication | design-history-and-the-history-of-design | design-history-and-history-of-design | 同为 Walker (1989)，仅冠词差异 |
| 22 | publication | idee-und-aufbau-des-staatlichen-bauhauses-weimar | idee-und-aufbau-des-staatlichen-bauhauses | 同为格罗皮乌斯 1923 年著作，Weimar 为完整题名一部分 |
| 25 | term | designer | designers | 单复数同指设计师角色 |

## disambiguate（11 对）

两卡均保留，需补/确认双向 `disambiguation`。

| # | 类型 | A | B | 区分点 |
|---:|---|---|---|---|
| 2 | institution | art-center-college-of-design | art-center-college-of-design-2 | 美国主校 vs 1986 年瑞士欧洲分院 |
| 3 | institution | central-committee-of-the-communist-party | central-committee-of-the-russian-communist-party | 共产党中央委员会 vs 俄国共产党中央委员会 |
| 6 | institution | national-gallery | national-gallery-of-victoria | 伦敦国家美术馆 vs 墨尔本 NGV |
| 7 | movement | rationalism-2 | rationalism-3 | 泛指理性主义 vs 意大利理性主义 |
| 10 | period | late | late-3 | 19 世纪末 vs 20 世纪末 |
| 17 | procedure | collage | collage-2 | 一般拼贴技法 vs 后现代“历史动机拼贴”设计方法 |
| 18 | procedure | montage | photomontage-2 | 电影蒙太奇 vs 照相蒙太奇（柏林达达） |
| 20 | publication | ch13-publication-417 | ch15-publication-229 | 《时尚芭莎》(Harper's Bazaar) vs 《时尚》(Vogue) |
| 23 | term | anthropology | anthropology-of-consumption | 人类学 vs 消费人类学 |
| 24 | term | ch19-term-125 | ch20-term-071 | 宣传（概念/活动） vs 宣传海报（图像类型） |
| 26 | term | industrialization | industrialization-of-building | 一般工业化 vs 建造方法的工业化 |

## keep（1 对）

| # | 类型 | A | B | 理由 |
|---:|---|---|---|---|
| 14 | place | west-germany-2 | west-germany-3 | 两卡已分别写明“西德（政体/国家）”与“西德地理区域”，且 B 的 disambiguation 已指向 A，区分充分 |

## 判定说明

1. 不按英文名相似度直接合并；逐卡核对 title、描述、来源章节、aliases、disambiguation。
2. 判为 merge 的关键证据是两卡指向同一可识别对象（同一机构/人物/地点/出版物/概念），且来源差异只是同一对象的不同出处。
3. 判为 disambiguate 的关键证据是两卡虽同名或近名，但描述/来源指向不同对象或不同层级（主校/分院、不同政党机构、不同博物馆、不同时段、不同技法、不同期刊、分支学科）。
4. 判为 keep 的唯一一对已具备双向 disambiguation，无需改动。
5. 非 merge 条目在 JSONL 中 `drop_slug` 留空；`keep_slug` 记录配对中的 A 侧，B 侧完整 slug 写在 `reason` 末尾的“（配对：A / B）”。
