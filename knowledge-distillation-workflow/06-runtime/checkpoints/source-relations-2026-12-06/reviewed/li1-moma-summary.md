# Li Yanzu Vol.1 + Bayer/Gropius/MoMA 两篇来源关系复核小结

日期：2026-12-06
输入窗口：`source-relations-2026-12-06/` 下 2006 李砚祖《外国设计经典》第一册、1938 Bayer/Gropius/Bauhaus/MoMA 两篇，各 40 段。
输出：`reviewed/li1-moma.jsonl`（仅通过条目，共 14 条）。

## 每篇统计

| 来源 | 窗口数 | 通过条目 | 有条目窗口 | authored_by | created_by | associated_institution |
|---|---:|---:|---:|---:|---:|---:|
| 2006-li-yanzu-foreign-design-classics-vol1 | 40 | 11 | 8 | 4 | 3 | 4 |
| 1938-bayer-gropius-bauhaus-moma | 40 | 3 | 2 | 0 | 0 | 3 |
| 合计 | 80 | 14 | 10 | 4 | 3 | 7 |

通过窗口：

- 2006 李砚祖：L1159、L981、L4044（2 条）、L2919（2 条）、L1267（2 条）、L1277、L4259、L4279，共 8 段 11 条。
- 1938 Bayer/Gropius/MoMA：L631（2 条）、L2098（1 条），共 2 段 3 条。

## 类型分布（合计）

| 类型 | 方向 | 条数 | 说明 |
|---|---|---|---:|---|
| associated_institution | person → institution | 7 | 创始人、院长、主席、系主任、原任职者等直接表述 |
| authored_by | publication → person | 4 | “《著作》由 X 所著/撰写”或“在《著作》中 X 提出” |
| created_by | work → person/institution | 3 | 赖特遗作 2 条；Matrix 团体著作 1 条（目标为机构，故不用 authored_by） |
| located_at / occurred_at / influenced / published_by | — | 0 | 窗口内无同时具备双方 slug 与明确谓词的条目 |

tier 分布：tier1 10 条，tier2 4 条。tier2 为依赖代词回指、作者回指、possessive 或轻微措辞歧义的条目（Conran、Banham、Gropius、van de Velde）。

## 拒绝原因（按窗口计）

80 个窗口中 70 个无通过条目；以下按每段的首要原因归类（同一段可能同时存在多种问题，只计首要项）。

| 原因 | 李砚祖篇 | MoMA 篇 | 合计 |
|---|---:|---:|---:|
| 仅有并列列举、泛论或背景陈述，无明确二元关系谓词 | 9 | 24 | 33 |
| 候选 slug 为截断/缩写、缺失或过于泛化，无法唯一定位实体 | 16 | 8 | 24 |
| 关系类型不在允许清单（并购、奖项、师生、人→地、策展、推崇、国别等） | 4 | 4 | 8 |
| 非知识文本（勘误表、PDF 元数据、图注、表格） | 3 | 1 | 4 |
| 同名异指（`next` 零售品牌 vs NeXT 电脑；`new-bauhaus-2` 与芝加哥 New Bauhaus） | 0 | 1 | 1 |
| 合计 | 32 | 38 | 70 |

## 典型未采纳项

- 李砚祖 L5：`history` 指向《现代建筑史》过于泛化；《哲学观点下的控制论》作者 slug 为缩写 `gk`，均不取。
- 李砚祖 L6：Maldonado 在皇家艺术学院演讲，人物 slug 缺失；`emergent-world` 是演讲/著作类型不确定，未强行套 occurred_at。
- 李砚祖 L9/L10/L18：Jencks、Koestler、Maldonado/Bonsiepe 的著作关系因作品或人物 slug 缺失而放弃。
- 李砚祖 L13：`next` 同时指零售品牌 Next 与 NeXT 电脑，按同名异指拒绝。
- 李砚祖 L19：《设计问题》（`issue`）仅为编辑身份，非 authored_by；slug 亦偏泛。
- MoMA L5：勘误表；“Marcel Breuer: Nest of four tables”等仅有 `table` 等泛化作品 slug，不取。
- MoMA L9/L27：包豪斯迁往德绍，`ba` 为截断 slug；`moved-to-dessau` 事件 slug 与地点同名，关系退化，不取。
- MoMA L11：Gropius“under the direction of”策展德国展区，属策展/组织而非 created_by。
- MoMA L31：Itten 在 Krefeld 创办纺织学校，机构 slug 缺失，`krefeld` 仅为地点，无法构成 allowed 类型。
- MoMA L2：Feininger/Kandinsky/Klee 与“pupils”为师生关系，不在允许清单；包豪斯机构 slug 亦被截断。

## 方法与边界

- 逐段阅读原文，只取原文明确表达的二元关系；同段共现、代词无法唯一回指、仅列举人名者一律不取。
- source_slug 与 target_slug 均须出现在该段 `candidate_slugs` 中；已用脚本校验 14 条全部满足，且 evidence_quote 为原文逐字子串。
- 未改动知识库，未提交 Git；仅新增本目录下 `li1-moma.jsonl` 与本小结。
