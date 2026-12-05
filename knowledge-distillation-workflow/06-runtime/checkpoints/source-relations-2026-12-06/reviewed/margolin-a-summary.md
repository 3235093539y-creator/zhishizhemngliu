# Margolin A 组来源关系复核小结

日期：2026-12-06
输入窗口：`source-relations-2026-12-06/` 下 margolin 四篇，各 40 段，共 160 段。
输出：`reviewed/margolin-a.jsonl`（仅通过条目，24 条）。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | created_by | associated_institution | located_at | published_by | occurred_at | influenced |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020-margolin-whd2-ch37-world-war-two | 40 | 13 | 8 | 0 | 2 | 11 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd2-ch28-america | 40 | 3 | 1 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd1-ch13-america | 40 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2020-margolin-whd2-ch36-asia-japan | 40 | 6 | 1 | 0 | 0 | 6 | 0 | 0 | 0 | 0 |
| 合计 | 160 | 24 | 12 | 2 | 3 | 19 | 0 | 0 | 0 | 0 |

通过窗口（按原文行号）：

- ch37：L94、L45、L260、L189、L461、L621、L758、L49（8 段）。
- ch28：L935（1 段）。
- ch13：L891、L885（2 段）。
- ch36：L35（1 段）。

多处一条证据句支持多个条目：L94 的 Ba.88 句生成 2 条 created_by；L461 的 Cranbrook 句生成 2 条 associated_institution；L758 的霍肯成员名单生成 4 条；L35 的无相成员句生成 4 条。

## 类型分布（合计）

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| associated_institution | person → institution | 19 | 首席设计师、负责人、教授、学生、党派领导人、团体成员等直接任职/成员表述 |
| created_by | work → person | 3 | Ba.88 联合设计者 2 条；Futura 设计者 1 条 |
| authored_by | publication → person | 2 | “X 的《Y》/X 的经典之作《Y》”直接署名 |
| located_at / published_by / occurred_at / influenced | — | 0 | 窗口内无同时具备双方 slug 与明确受控谓词的条目 |

tier 分布：tier1 22 条，tier2 2 条（Sol Hess、津田信夫—无相，均因需回指/句法略绕降级）。

## 拒绝原因（按窗口主因计）

### ch37-world-war-two（32 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 泛论/背景/纯列举，无可抽受控谓词 | 13 | 公司清单、海报比赛、设计师生平群像等 |
| 目标 slug 缺失（机构/事件未入候选） | 9 | N.W. Ayer、新闻部、OSS、OWI、TsAGI、Tohosha、包豪斯等 |
| 回指/间接，证据不足 | 3 | Grachev“这支设计团队”、Page 与 CW-20、Porsche 与 KDF |
| 非受控谓词（命名/师承/提议成立） | 3 | 霍巴特坦克命名、Villemot 为 Colin 学生、海报工作室提议 |
| 同形 slug 误配 | 1 | `sp` 是“SP 霍罗”，不是喷火战斗机 |
| 目标 slug 类型不符 | 1 | `dmwd-2` 为 event（DMWD 成立），不能作 associated_institution 目标 |
| slug 截断/仅姓氏 | 1 | `burova` |
| 同事实另段已取 | 1 | L96-97 Ba.88 图注与 L94 正文重复 |

### ch28-america（39 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 参考文献条目，仅书目信息 | 23 | 作者—书名—出版社格式，作品或作者 slug 多不在候选 |
| 传主/被论述对象而非作者 | 6 | Russel Wright、Kem Weber、Eva Zeisel、Ford、Stuart Chase、Will Burtin |
| 目标 slug 缺失 | 4 | 黑人报纸、Foster and Kleiser、BB&S、H.R. Mallinson |
| OCR/泛论段 | 3 | 1960 公路、Futurama 旁白 |
| 目标 slug 类型不符 | 1 | `ch28-polity-678`（贝尔·盖迪斯）类型为 polity，不作 person 目标 |
| 回指/证据不足 | 1 | “许多为这个项目工作的艺术家”中“这个项目”指向窗口外 FAP |
| slug 截断 | 1 | `mc`（McMurtrie） |

### ch13-america（38 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 词典/OCR/文学噪声 | 26 | “hare”词条、竖排 OCR 乱码、引文等，非设计史正文 |
| 参考文献/书目，slug 缺失 | 7 | 作者或著作 slug 未入候选；编辑文集不计 authored_by |
| 目标 slug 缺失 | 2 | Stone & Kimball 公司 slug 未入该窗候选；Graham's 等 |
| 同名异人 | 1 | 原文 Steven Loring Jones 与候选 `j-christopher-jones` 非同一人 |
| 非受控谓词（发明） | 1 | Senefelder 发明石版术、Hoe 发明轮转机，无对应作品 slug |
| 泛论/纯列举 | 1 | 小杂志海报作者群像 |

### ch36-asia-japan（39 段拒绝）

| 原因 | 窗口数 | 说明 |
|---|---:|---|
| 参考文献条目，仅书目信息 | 37 | 作者、著作、出版社 slug 多不在候选；含 ed. 文集 |
| 目标 slug 缺失 | 2 | Wolfsonian—FIU 无对应机构 slug；三越/Ruhlmann 等家具无作品 slug |

## 典型未采纳项与边界判断

- **DMWD**：`dmwd`（institution）存在于库中，但该窗 `candidate_slugs` 只给 `dmwd-2`（event，“DMWD 成立”）。按“只使用 candidate_slugs”且目标类型须满足方向语义，Goodeve、Nevil Shute Norway 两条均拒绝，未改挂 `dmwd`。
- **喷火战斗机图注**：`sp` 在库中是“SP 霍罗”，与 Spitfire 无关，按同形误配拒绝，未生成 `sp → r-j-mitchell`。
- **乡村出版社（Village Press）**：`village` 在库中是包豪斯图像《村庄》，不是出版社，拒绝 `village → frederic-goudy`。
- **被标为 polity 的人物**：`ch13-polity-537`（高迪）、`ch28-polity-678`（贝尔·盖迪斯）、`ch13-polity-549`（赖特）虽在候选，但类型为 polity，未作 person 关系端点。
- **师承/结识/命名**：Villemot 为 Paul Colin 学生、Yamazaki 结识 Jean Dunand、Hobart 坦克以其命名，均非受控关系或未达到 influenced 的明确表述，拒绝。
- **编辑文集**：Robert Judson Clark 编辑《美国的艺术和手工艺运动》、Tipton/Clark 合编、Benton 等编 Art Deco，均为编辑关系，不按 authored_by 处理（沿用 lees 小结先例）。
- **书目中的传主**：Russel Wright、Kem Weber、Will Burtin、Eva Zeisel、Stuart Chase 等是著作叙述对象而非作者，未误作 authored_by。
- **Ba.88 与 Futura**：`ba`（work）与 `futura-typeface`（work）类型与证据均成立，分别按 created_by 取帕拉诺/潘泽里、保罗·伦纳。
- **无相成员**：原文“其中的主要成员是……”明确列出高村丰周、内藤春治、山崎、松田冈，4 条均按成员关系通过；津田信夫“成立……无相”因主语为代词，列 tier2。

## 校验

- 24 条 JSONL 均可解析。
- 每条 `source_slug`、`target_slug` 均在该 `evidence_ref` 对应窗口的 `candidate_slugs` 内。
- 每条 `evidence_quote` 均为对应源文件行区间的逐字子串（已用脚本比对）。
- 未修改知识库、未提交 Git。
