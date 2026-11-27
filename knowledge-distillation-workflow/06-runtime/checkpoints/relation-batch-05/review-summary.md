# Relation Batch 05 复核报告

- 候选总数：174
- 通过：38
- 拒绝：136

## 按类型计数

| 关系类型 | source → target | 候选 | 通过 | 拒绝 |
|---|---|---:|---:|---:|
| `associated_institution` | person → institution | 1 | 1 | 0 |
| `instantiates` | work → movement | 32 | 3 | 29 |
| `located_at` | institution → place | 20 | 3 | 17 |
| `located_at` | work → place | 38 | 10 | 28 |
| `occurred_at` | event → place | 17 | 12 | 5 |
| `published_by` | publication → institution | 66 | 9 | 57 |

## 通过条目类型分布

- `associated_institution`（person → institution）：1
- `instantiates`（work → movement）：3
- `located_at`（institution → place）：3
- `located_at`（work → place）：10
- `occurred_at`（event → place）：12
- `published_by`（publication → institution）：9

## 典型拒绝原因

1. **引文主语/对象不是 source，属相邻段落或同段其他实体**：如 BBC → 莱塞斯特广场/里奇蒙（引文讲奥迪安影院）、红色椅子 → 乌特列芝（引文讲什罗德住宅）、西班牙内战 → 西班牙（引文讲1990年代事件）、蓬皮杜中心 → 圣路易（引文讲普鲁蒂-艾戈）。这类最多。
2. **target 只是并列列举或泛称，未与 source 建立具体关系**：如各摄影专著 → 商务印书馆/世界书局（“多为……出版社”为泛称）、各摄影期刊 → 中国摄影学会（仅并列提及刊名）、《造物之美》→ 三联书店（仅泛列出版社）。
3. **source 作品与引文所指作品不一致（KU 错配）**：如《经济白皮书》→ 英国设计委员会（引文讲《设计》杂志）、《告白学》→ 商务印书馆（引文讲《广告须知》）、《陈叔亮文集》→ 工艺美术史论系（引文讲《设计艺术学研究》）、《工业设计》→ 芝加哥伊利诺伊大学（引文讲《设计问题》）。
4. **关系方向或归属错误**：如沃伦和威特莫尔（事务所）→ 第五大道（引文说的是其设计的斯图华特大厦所在地）、华尔·吉培尔（事务所）→ 佩里瓦尔（引文说的是胡佛工厂所在地）、BBC 大厦 → 莱塞斯特广场/里奇蒙/佩里瓦尔（BBC 大厦实位于波特兰广场）。
5. **泛化风格表述不能证明 work instantiates movement**：如 AT&T 大厦、西格莱姆大厦、温图利住宅等 → 古典主义，引文仅为“詹克斯因此认为他们是典型的基本古典主义设计家”之类的统称句，未点名该作品。
6. **事件本身未在引文出现**：如 1883 年高蒂接受圣家族教堂委托 → 巴塞罗那（引文只讲圣家堂是巴塞罗那地标及1992年奥运会）。

## 说明

- 保留条目均要求：引文（含同句截断或紧邻指代）明确表达 source 与 target 的关系，方向正确。
- 发现少量重复 KU：`munich-olympics` 与 `event-2564` 均指1972慕尼黑奥运会；`utrecht` 与 `utrecht-2` 均指乌特列支。相关通过条目保留，但建议后续合并重复 KU。
- 未修改 `03-knowledge/` 与来源文件，未提交 Git。
