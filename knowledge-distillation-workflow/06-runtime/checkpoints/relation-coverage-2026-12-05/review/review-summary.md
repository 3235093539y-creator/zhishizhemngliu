# 关系候选复核总结（2026-12-05）

- 复核对象：`desc/candidates.jsonl`（127 条） + `source/candidates.jsonl`（256 条），共 383 条。
- 通过标准：`evidence_quote` 原句同时涉及 source 与 target；target 名称与引文一致；关系类型方向正确。
- 复核产物：`review/reviewed.jsonl`（仅通过条目，保留原字段并追加 `review_note`）。

## 一、总体统计

| 批次 | 候选 | 通过 | 拒绝 | 通过率 |
|---|---:|---:|---:|---:|
| desc | 127 | 19 | 108 | 15.0% |
| source | 256 | 10 | 246 | 3.9% |
| **合计** | **383** | **29** | **354** | **7.6%** |

## 二、通过条目按关系类型分布

| 关系类型 | 通过数 | 其中 desc | 其中 source |
|---|---:|---:|---:|
| `authored_by`（publication→person） | 7 | 7 | 0 |
| `created_by`（work→person） | 6 | 6 | 0 |
| `located_at`（institution→place） | 6 | 0 | 6 |
| `influenced_by`（person→movement/publication） | 4 | 4 | 0 |
| `occurred_at`（event→place） | 4 | 1 | 3 |
| `influenced`（person→term） | 1 | 1 | 0 |
| `published_by`（publication→institution） | 1 | 0 | 1 |
| **合计** | **29** | **19** | **10** |

> 校验：desc 通过 19 = authored_by 7 + created_by 6 + influenced_by 4 + influenced 1 + occurred_at 1；source 通过 10 = located_at 6 + occurred_at 3 + published_by 1。

## 三、拒绝条目按关系类型分布

| 关系类型 | 拒绝数 |
|---|---:|
| `published_by` | 99 |
| `located_at` | 88 |
| `created_by` | 49 |
| `authored_by` | 47 |
| `instantiates` | 40 |
| `occurred_at` | 20 |
| `influenced` | 5 |
| `influenced_by` | 4 |
| `associated_institution` | 2 |
| **合计** | **354** |

## 四、典型拒绝原因

1. **target 名称仅为子串 / 截断，实际是另一个人**（desc 批次最主要问题）
   - “莫里斯著”被判给 `卡米洛·莫里`（Camilo Mori）或 `伊丽莎白·里斯`（Elizabeth Reese）；
   - “格罗皮乌斯著/设计”被判给 `约翰·格罗`（John S. Gero）；
   - “乌尔姆设计”被判给 `爱德华·乌尔`（Edward Uhl）；
   - “索特萨斯设计”被判给 `亚历克·萨斯`；"帕克德" 被判给 `罗茨卡·帕克`；
   - “马克穆多设计”被判给 `弗朗茨·马克`。

2. **同名异人 / 同名异物**
   - 《Man-Made Futures》的编者 David Elliott 被判给 `T. S. Eliot`；
   - 张光宇“英美烟草公司艺术部”被判给苏联 `IZO（人民教育委员会艺术部）`；
   - Gordon Russell 所受“恩斯特·吉姆森”影响被判给 `Meret Ernst`；
   - “朱斯特·施密特设计”被判给 `Kurt Schmidt`（Joost vs Kurt）；
   - “布鲁尔设计（UNESCO 秘书处）”被判给 `John Brewer`。

3. **source 未出现在引文中，引文实际讨论其他对象**
   - 《更衣记》→商务印书馆，引文却是《中华民国实业志》；
   - 《尤利西斯》→兰登书屋，引文却是《老实人》；
   - 大量 `published_by` 由“出版这些著作的出版社，多为……”一类泛指句触发，无法确认 source 书名；
   - 《使徒行传》→莫斯科印刷厂，引文主语为“这份报纸”。

4. **仅同段 / 同列表共现，关系不成立**
   - 西班牙内战→哥本哈根：引文是 1966 年哥本哈根烟灰缸设计座谈会；
   - 1992 塞维利亚世博会→马德里：引文中的马德里指另一场庆典；
   - 中国银行香港分行大厦→华盛顿：引文只是列举贝聿铭多座建筑；
   - 鲍德温 / 波士顿机车厂→曼彻斯特：曼彻斯特指同句中的阿莫斯克亚格厂。

5. **关系方向或角色不符**
   - Charles Peignot 是 Bifur 的发布方而非设计者（`created_by` 不成立）；
   - 《香港制造》由香港市政局出版，香港博物馆只是“编制”方（`published_by` 指向错误）；
   - “普林斯顿大学出版社出版”被判给 `普林斯顿大学`（出版社≠大学）；
   - 纽约五人、Weeden & Mather、Warren 等机构被赋予其“设计的建筑”的所在地，而非机构自身所在地。

6. **地点同名 / 行政层级不符**
   - `leicester`（Leicester 市）≠ 伦敦 Leicester Square；
   - Pasadena 被判给 Los Angeles；Gödöllő 在布达佩斯附近而非布达佩斯市内；
   - “位于洛杉矶都会区帕萨迪纳市”被判给 `los-angeles`。

7. **引文残缺、无语义，无法构成关系**
   - “著（Gower”“著作（Richard D. Irwin”“编《Design History and the Histor”等被截断片段；
   - 仅有“编”字而无 target 姓名。

8. **`instantiates` 几乎全为泛论**
   - “詹克斯因此认为他们是典型的基本古典主义设计家”被重复套用到多座互不相关的建筑；
   - “这是一栋典型的现代主义建筑……”在原书中实指波特兰广场 BBC 大厦，却被判给胡佛工厂、奥迪塞特广场奥迪安、里奇蒙奥迪安等。

## 五、说明

- `desc` 批次的 `evidence_quote` 取自知识元自身的“描述”字段（regex 从 desc 抽取），并非逐字来自所引 source 行；本次按“描述是否明确指认该 source→target”判定，未把 `#L1` 视为逐字引文锚点。
- 通过条目中 `authored_by` 的“编/统稿”角色按该关系词表的最宽语义保留，并在 `review_note` 中注明（如 `王树良` 为中译本统稿者，非原著作者）。
- 未修改知识库，未执行 Git 提交。
