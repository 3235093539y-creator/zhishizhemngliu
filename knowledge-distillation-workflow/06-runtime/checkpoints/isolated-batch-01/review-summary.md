# isolated-batch-01 孤立单元关系候选复核摘要

日期：2026-11-30
复核范围：`desc-relations/candidates.jsonl`（53 条）+ `source-relations/candidates.jsonl`（105 条），共 158 条。
判定依据：描述或原句是否明确表达 source 与 target 的同一关系；方向是否正确；source/target 是否确为同一作者/设计者/出版者/地点/运动。凡姓氏误配、同名异人异书、引文主语为相邻实体、target 仅并列列举、泛泛"影响"者一律拒绝。

## 一、总体结论

| 指标 | 数量 |
|---|---|
| 候选总数 | 158 |
| 通过（候选条目） | 20（描述 14 + 来源 6） |
| 通过（去重后唯一关系边） | 19 |
| 拒绝 | 138（描述 39 + 来源 99） |

说明：`ch36-publication-450 → shiseido (published_by)` 同时出现在描述候选与来源候选中，两个文件各有一条且均通过，合并后只保留 1 条唯一边（保留证据更完整的来源句子），故候选条目通过数为 20、唯一边为 19。

产物：`06-runtime/checkpoints/isolated-batch-01/reviewed.jsonl`（仅通过条目，保留原字段并新增 `review_note`）。

## 二、通过条目的类型分布

### 2.1 按 relation_type

| relation_type | 候选数 | 通过（条目） | 通过（唯一边） |
|---|---:|---:|---:|
| authored_by | 28 | 7 | 7 |
| created_by | 22 | 5 | 5 |
| published_by | 64 | 5 | 4 |
| instantiates | 23 | 2 | 2 |
| located_at | 21 | 1 | 1 |
| 合计 | 158 | 20 | 19 |

### 2.2 按 source_type → target_type（唯一边）

| 关系方向 | 数量 |
|---|---:|
| publication → person | 7 |
| work → person | 5 |
| publication → institution | 4 |
| work → movement | 2 |
| work → place | 1 |

### 2.3 按来源文件

| 文件 | 候选数 | 通过 | 拒绝 |
|---|---:|---:|---:|
| desc-relations | 53 | 14 | 39 |
| source-relations | 105 | 6 | 99 |

## 三、通过条目清单（19 条唯一边）

- work → person（created_by，5）：
  - 雅科布森茶壶 → Arne Jacobsen
  - 贝伦斯电水壶 → Peter Behrens
  - 吹塑椅子 → Roger Dean
  - 汉密尔顿干衣机 → Brooks Stevens
  - 瓦兰丁打字机 → Ettore Sottsass
- publication → person（authored_by，7）：
  - 《装饰之道》《造物之美》 → 李砚祖（2 条）
  - 《形式与功能》 → Horatio Greenough
  - 《妇女馆的艺术与工艺》 → Maud Howe Elliott
  - 《家具设计与制造》 → 小暮穰一
  - 《商店设计选择》 → 室田库造
  - 《关于艺术的精神》 → Wassily Kandinsky
- publication → institution（published_by，4）：
  - 《工业艺术指南》 → 工业艺术研究所（IARI）
  - 《家庭日历》 → 资生堂
  - 《小伙子》(The Chap Book) → 斯通和金博尔公司
  - 《老实人》限量版 → 兰登书屋
- work → movement（instantiates，2）：
  - BBC 大厦 → 现代主义建筑
  - 莫里斯墙纸 → 自然主义
- work → place（located_at，1）：
  - 斯托克雷特宫 → 布鲁塞尔

## 四、特别检查结果

- publication 的 target 是否为该书作者/出版者：命中的最大问题是 target 取到了同一句中的**另一人物或另一出版物**。凡证据原句中的"著/编/出版"主语或出版者与 target 不能对齐者（如《结构人类学》→Sarah West、《艺术与社会主义》→Camilo Mori、《反美学》→Johann Fust、《现代主义以后的艺术》→Elizabeth Reese、《哈佛设计杂志》→Lampugnani 仅为编委），全部拒绝。
- work 的 target 是否为设计者/所在地：大量 target 与备注中的人名仅是**译名近形**（Ulm/乌尔姆 vs Uhl/乌尔、Sottsass/索特萨斯 vs Alek Sass、Rietveld vs Jack Little、Tigerman vs Lionel Tiger、Matteo Thun vs Herbert Matter、Henry Dreyfuss vs Lucien Henry、Otis Wiese vs Harry Weese），或"位于"的主语其实是相邻的另一作品/机构（Schröder House、Wolf House、Art Center、Palais Stoclet、Hoover 工厂、Richmond Odeon、Stewart Building、Egyptian Theatre、Pruitt-Igoe 等），均拒绝。
- work → movement 是否明确点名该作品：只有 BBC 大厦、莫里斯墙纸两处原句直接点名作品并给出运动/风格判断；其余多为"詹克斯认为他们是基本古典主义设计家""解构主义和新现代主义"等**不点名作品的泛泛陈述**，拒绝。
- 同名异机构：`ch29-publication-175/176 → monbush` 的证据是墨西哥"公共教育部（SEP）"，而目标单位 `monbush` 实为日本文部省（Monbushō），属同名异机构，拒绝。

## 五、典型拒绝原因（138 条）

| 拒绝原因 | 数量 | 典型示例 |
|---|---:|---|
| 人名/机构身份误配（同姓异人、译名近形、同名异人/异机构） | 39 | 萨拉·维斯特 vs 列维-斯特劳斯；卡米洛·莫里 vs 莫里斯；爱德华·乌尔 vs 乌尔姆；Alek Sass vs 索特萨斯；Harry Weese vs Otis Wiese；Hassovon Wedel vs Joanna Weddell；Geoffroy Tory vs J. Attfield；S.A. Gregory vs D. Whitehouse；墨西哥公共教育部 vs 日本文部省 |
| 证据中的出版者属于另一本书/另一出版物 | 24 | 《更衣记》→商务印书馆（实为《中华民国实业志》）；《天鹏》→中国摄影学会（实为《中国摄影学会画报》）；《黄面志》《莎乐美》→斯通（实为《小伙子》）；《白鲸记》《尤利西斯》→兰登书屋（原句只提《老实人》） |
| 泛指/并列列举/未点名本书 | 30 | "出版这些著作的出版社，多为……商务印书馆、中华书局和世界书局"；"哈珀兄弟公司……旗下拥有一大批杂志"；"生活·读书·新知三联书店……参与进来"；"ABC 丛书……世界书局出版"（未点名《摄影学 ABC》） |
| work → movement 未点名该作品（泛泛运动陈述） | 13 | "解构主义和新现代主义"；"詹克斯因此认为他们是典型的基本古典主义设计家"；"勒·科布西耶……代表的现代主义建筑" |
| work → place 的"位于"主语为相邻作品或机构（含工厂、设计学院） | 19 | Aubette/Red-Blue Chair/Unie Cafe→Utrecht（实为 Schröder House）；Sitzmachine→Brussels（实为 Palais Stoclet）；Tugendhat House/玻璃大楼模型→Guben（实为 Wolf House）；Alessi 水壶→Maggiore（实为工厂）；Nylon→Italy（实为 Ivrea 设计学院） |
| work → movement 主语为相邻人物或另一作品 | 7 | 罗森泰尔茶具→有机风格（主语为沙隆）；闻一多速写/篆刻→清华学派（主语为闻一多本人）；Carlo Felice Theater/Casa Maggi/Seagram→现代主义建筑（原句为波特兰公共服务中心） |
| 方向相反/否定关系 | 2 | 罗森泰尔茶具→国际主义（原句为"摆脱……国际主义风格"）；黑皮书→热门图形工作室（实为成员为该出版社绘插图） |
| 非作者角色（编委≠作者） | 1 | 《哈佛设计杂志》→Lampugnani（仅为编委会成员） |
| 评论者/非设计者 | 1 | 瑟耐特椅子→Grcic（原句为"格尔齐茨视为智慧设计"） |
| 城市错配 | 1 | 中国银行香港分行大厦→华盛顿（原句"位于华盛顿"指国家美术馆东馆） |
| 来源书名异常（多机构拼合） | 1 | ch37-publication-824 书名为"《信号》编辑部、伊斯库斯托出版社、纳粹党出版社"拼接 |
| 合计 | 138 | |

## 六、边界说明

- 未通过条目一律不写入 `reviewed.jsonl`，也未修改任何知识单元或 `03-knowledge/`。
- `published_by` 通过项中，《老实人》为 Adler 在兰登书屋设计的限量版，原句足以支持"兰登书屋为该版本出版者"。
- 《妇女馆的艺术与工艺》通过项中，Maud Howe Elliott 为该目录的**编者**，按 `authored_by` 记为作者角色，已在 `review_note` 注明。
