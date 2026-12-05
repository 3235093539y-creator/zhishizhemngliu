# Margolin C 组来源关系复核小结

日期：2026-12-06
输入窗口（各 40 段，共 158 段）：

- `2020-margolin-whd1-ch15-early-industrialization.jsonl`
- `2020-margolin-whd1-ch12-art-nouveau.jsonl`
- `2020-margolin-whd1-ch16-asia-africa-preindustrial.jsonl`
- `2020-margolin-whd1-ch19-world-war-one.jsonl`

输出：`reviewed/margolin-c.jsonl`（仅通过条目，15 条）。

## 总览

- 通过 15 条，涉及 9 个窗口（ch15 3 段、ch12 2 段、ch16 3 段、ch19 1 段）。
- tier1 11 条，tier2 4 条。
- 未产出 `occurred_at`、`published_by`、`located_at`（除 1 条出版物—地点）之外的类型；窗口内多数明确谓词缺少对应端点 slug。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | created_by | associated_institution | located_at | influenced | occurred_at | published_by |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020-margolin-whd1-ch15-early-industrialization | 40 | 6 | 3 | 2 | 0 | 0 | 1 | 3 | 0 | 0 |
| 2020-margolin-whd1-ch12-art-nouveau | 40 | 4 | 2 | 0 | 1 | 3 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd1-ch16-asia-africa-preindustrial | 40 | 3 | 3 | 0 | 2 | 1 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd1-ch19-world-war-one | 38 | 2 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 合计 | 158 | 15 | 9 | 2 | 4 | 5 | 1 | 3 | 0 | 0 |

## 通过条目

| # | source | target | 类型 | tier | 来源行 |
|---:|---|---|---|---|---|
| 1 | as-aventuras-de-nho-quim | angelo-agostini | authored_by | tier2 | ch15 L232 |
| 2 | as-aventuras-de-ze-caipora | angelo-agostini | authored_by | tier2 | ch15 L232 |
| 3 | max-klinger | julio-ruelas | influenced | tier1 | ch15 L46 |
| 4 | franz-von-stuck | julio-ruelas | influenced | tier1 | ch15 L46 |
| 5 | arnold-bocklin | julio-ruelas | influenced | tier1 | ch15 L46 |
| 6 | abou-naddara | egypt | located_at | tier1 | ch15 L455 |
| 7 | octave-maus | societe-les-vingt | associated_institution | tier1 | ch12 L29 |
| 8 | henry-van-de-velde | societe-les-vingt | associated_institution | tier2 | ch12 L29 |
| 9 | futura-typeface | paul-renner | created_by | tier1 | ch12 L371 |
| 10 | paul-renner | debschitz-school | associated_institution | tier1 | ch12 L371 |
| 11 | calcutta-mechanics-institution-and-school-of-arts | frederick-corbyn | created_by | tier1 | ch16 L61 |
| 12 | serampore-mission-press | william-carey | created_by | tier1 | ch16 L115 |
| 13 | dr-dan-beach-bradley | abcfm | associated_institution | tier2 | ch16 L230 |
| 14 | george-creel | committee-on-public-information | associated_institution | tier1 | ch19 L71 |
| 15 | division-of-pictorial-publicity | george-creel | created_by | tier1 | ch19 L71 |

一条证据句支持多条的窗口：ch15 L46 的“受……影响”句生成 3 条 influenced；ch12 L371 同时支持 Futura 设计与德布茨学校学生 2 条；ch19 L71 生成 2 条。

## 类型与 tier

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| associated_institution | person → institution | 5 | 秘书、加入团体、学生、传教士隶属、机构负责人 |
| created_by | institution/work → person | 4 | 机构创立 3 条、字体设计 1 条；端点类型符合 `DOMAIN`（institution→person 允许） |
| influenced | person → person | 3 | “受到……的影响”直接句 |
| authored_by | publication → person | 2 | “他发表了……故事/绘画作品”；未用“创作”一词，降 tier2 |
| located_at | publication → place | 1 | “于 1877 年在埃及出版” |

tier2 共 4 条：两条 Agostini 的 `authored_by`（“发表”不等于显式“创作”）、van de Velde 的“加入了这个团体”（代词回指“二十人”）、Bradley 的“代表公理会”（隶属需由“代表”推定）。

## 拒绝原因（按窗口主因计）

### ch15-early-industrialization（37 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 歌谣/OCR/重复插图段 | 15 | calavera 歌谣与残句，无可抽实体关系 |
| 书目/参考文献条目 | 14 | 作者、出版社多无对应 publication slug，或作者 slug 不在候选 |
| 目标 slug 缺失或类型不符 | 5 | Manilla 所属印刷企业无 slug；政府印刷局、平版印刷所、A Laterna Mágica、《西人制衣图》均无 slug |
| 非受控谓词 | 2 | 竞赛获奖（Malagrida 等）；Guimard 字体“启示”指向的是字体/海报而非人物 |
| 作者/编辑混淆 | 1 | Yaqub Sanu 是 Abou Naddara 的“编辑”，不按 authored_by 收录 |

另：L46 的 Ruelas“首席插画家”未收，因为 `ch15-publication-210` 是 publication，不能作 `associated_institution` 的目标。

### ch12-art-nouveau（38 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 22 | 书名—作者/出版社格式，缺作品或作者 slug |
| 目标 slug 缺失/类型不符 | 13 | 格拉斯哥艺术学院、建筑公司、证券交易所、伯恩斯、霍塔等未入候选；Metlicovitz 仅为利卡迪“设计海报”，按委托关系而非任职拒绝 |
| 并列列举 | 2 | “创立成员包括 Behrens 等”缺机构 slug；“六人集团包括 A、B、C”按并列列举规则整体拒绝 |
| OCR/版面残片 | 1 | L307 德文展签 |

### ch16-asia-africa-preindustrial（37 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 26 | 作者—书名—出版社，端点 slug 多缺失 |
| 目标 slug 缺失/类型不符 | 11 | Hunter 的学校、James Low 的书、Mongkut 的皇室出版社、东印度公司、Basantak 等无对应 slug 或类型不符 |

另：L115 文本明确“卡玛卡加入了赛兰普·米申出版社”，但 `panchanan-karmakar` 未出现在该窗口的 `candidate_slugs`（仅出现在 L113 窗口），按“只使用 candidate_slugs”规则未收；同段 Carey 创立出版社仍通过。

### ch19-world-war-one（37 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 书目/参考文献条目 | 10 | 书目与展览说明，缺 publication slug |
| 目标 slug 缺失/非受控谓词 | 27 | 宣传机构、海报作品、飞艇/坦克型号均无独立 slug；Leete→Flagg 影响因 Flagg 不在候选而放弃；Northcliffe“拥有《伦敦时报》”无 ownership 受控类型 |

## 边界处理说明

- “并列列举”从严：Les Six、Behrens 等创立成员名单均未逐人建边，即使句中有“包括”。
- `created_by` 用于机构创立（Calcutta 学校、Serampore 出版社、绘画宣传部）符合审计脚本 `DOMAIN` 对 institution→person 的允许；未按 `associated_institution` 反向处理，以免把“创立者”误作“任职者”。
- `located_at` 只收“在埃及出版”这类出版物—地点直述；未把“游学欧洲”“带回波斯”等行程句升级为所在地。
- 未改动 `03-knowledge/`，未执行 Git 操作。
