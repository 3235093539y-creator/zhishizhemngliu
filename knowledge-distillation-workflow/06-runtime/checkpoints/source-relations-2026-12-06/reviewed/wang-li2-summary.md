# 王受之、李砚祖（第二卷）两篇来源关系复核小结

日期：2026-12-06
输入窗口：`source-relations-2026-12-06/` 下 2002、2006-vol2 两篇，各 40 段。
输出：`reviewed/wang-li2.jsonl`（仅通过条目，共 11 条）。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | created_by | associated_institution | located_at |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2002-wang-shouzhi-history-of-modern-design | 40 | 2 | 2 | 1 | 0 | 0 | 1 |
| 2006-li-yanzu-foreign-design-classics-vol2 | 40 | 9 | 8 | 1 | 5 | 3 | 0 |
| 合计 | 80 | 11 | 10 | 2 | 5 | 3 | 1 |

通过窗口：

- 2002：L9733、L8846（共 2 段）。
- 2006-vol2：L2402、L2408（同段 2 条）、L1762、L1818、L2304、L2156、L3818、L4187（共 8 段）。

## 类型分布（合计）

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| created_by | work → person/institution | 5 | “X 是某人的设计”“某小组设计的 X”等直接指认 |
| associated_institution | person → institution | 3 | “任……负责人”“合伙人”“该院教员”等明确任职/身份 |
| authored_by | publication → person | 2 | “X 所著的《……》”“X 编辑的《……》”直接署名 |
| located_at | work → place | 1 | “巴塞罗那的奥林匹亚村(Vila Olimpica, Barcelona)”同位语 |
| occurred_at / published_by / influenced | — | 0 | 窗口内无同时具备双方 slug 且谓词明确的条目 |

## 拒绝原因（按窗口计）

同一窗口可能存在多重原因，下表按主要原因归类。

| 原因 | 2002 | 2006-vol2 | 合计 |
|---|---:|---:|---:|
| A 端点缺失或子串误配：作品/机构/地点/人物未进入 candidate_slugs，或仅命中 `er/ma/ge/in/ar` 等截断噪声 | 14 | 17 | 31 |
| B 仅并列列举或泛论，无明确关系谓词 | 7 | 4 | 11 |
| C 同名异人/同名异实体 | 2 | 0 | 2 |
| D 关系类型不符或语义不足（出生地、求学、任职期刊、person→movement、起草宣言等无受控类型或不足以成立） | 4 | 6 | 10 |
| E 书目、图注或外文残片，无陈述关系 | 6 | 5 | 11 |
| F 主体不明：代词“他/他们”指代对象未给 slug | 5 | 0 | 5 |
| 合计拒绝窗口 | 38 | 32 | 70 |

典型拒绝样例：

- 2002 L1612：`nash` 是“纳什汽车公司”，与建筑师 John Nash 同名异实体。
- 2002 L9062：`museum-of-modern-art` 指纽约 MoMA，原文是“旧金山现代艺术博物馆”，同名异机构。
- 2002 L4096：布鲁诺·陶特“起草该组织宣言”不足以直接认定组织归属，按 D 拒绝（未收入）。
- 2006 L2265：`scelari` 实为“斯科拉里、杜比诺、罗马茨、德·帕斯”四人合并 slug，不单独作为 person 端点。
- 2006 L2632：`brazil` 为“巴西”，系 Branzi 的子串误配。
- 2006 L3117：`nati` 为“娜蒂研究所”，非 NASA；`aeron` 为办公椅而非宇航局。
- 2006 L3702：`briner` 实为 Briner、Geddes、Hasting 三人合并 slug。

## 说明

- 仅使用对应窗口 `candidate_slugs` 中的 slug；每条 `evidence_quote` 均为原文逐字子串，已用脚本逐条校验。
- 未改动知识库，未执行 Git 提交。
