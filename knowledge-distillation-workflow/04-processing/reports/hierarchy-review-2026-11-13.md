# 层级复核：Domus Nova 与 King Minos

> 日期：2026-11-13
> 对象：Batch H1 中两条 `low` 置信度挂载
> 结论：Domus Nova 类型判错，已改判 `symbol(brand)`；King Minos 类型正确，置信度降为 `low` 并补不确定性说明。

## 一、Domus Nova

### 原始依据

`02-sources/2020-margolin-whd2-ch27-italy-germany-ussr-portugal/ch27-italy-germany-ussr-portugal.md:131`：

> 庞蒂还和建筑师埃米利奥·蓝旗亚（Emilio Lancia, 1890—1973）一起于1926年开办了一个工作室，他们推出了一个精致但价格适中的家具品牌——多姆斯·诺娃（Domus Nova），销售客厅、餐厅和卧室用品。这个品牌是受到米兰“文艺复兴”商场的委托推出的……家具放弃了表面的装饰，是明确的现代风格……如同理查德-吉诺里陶瓷公司试图在制造过程中采用大批量制造一样，多姆斯·诺娃家具也想在有限的批量中使用大批量制造。

### 判定

- 对象是“家具品牌”，不是公司/组织；工作室与商场是另外的实体，未建 KU。
- 项目规则：`01-rules/01-taxonomy.md:21`、`01-rules/00-十七类知识元细分通用规则.md:58` 均把品牌归 `symbol`；`04-processing/reports/03-全书十七类知识元细分.md:21701` 明确“品牌 → symbol（brand）；不建 institution”。
- 原卡 `type: institution`、`sub_type: other` 与来源不符，正文也只有边界例举模板句。

### 修改

| 项 | 修改前 | 修改后 |
|---|---|---|
| 路径 | `units/institutions/domus-nova.md` | `units/symbols/domus-nova.md` |
| type / sub_type | institution / other | **symbol / brand** |
| 层级 | C.1 手工艺理想与工业生产 | **D.1 品牌、商标与大众消费**（主）；C.1 手工艺理想与工业生产（次） |
| role | key_institution | **representative_work** |
| 正文 | 模板句 | 依据第 27 章原文重写描述、核心内容与来源定位 |
| 来源定位 | `source_file_status: needs_precise_source_file` | 补真实 `doc_id`、`source_file`、行 131 |
| 名称字段 | 无 | 补 `name_original`、`language_original: it`、`name_zh`、`translation_status` |

其余：`confidence: medium`、`consensus: tentative`、`evidence_status: source_backed` 不变；`version` 2→3，`updated: 2026-11-13`。

## 二、King Minos

### 判定

- `01-rules/00-十七类知识元细分通用规则.md:250,721`：神话/传说人物可建 `person`，标 `historicity: legendary`，置信度低。
- 正文已说明“不能反推历史上存在一位可确认的弥诺斯王”，但 frontmatter 为 `confidence: medium`，与规则不符。
- 层级 B.1 / `humanity-civilization-and-culture` / `civilization_context` 保留：新建 Topic 的研究边界明确收“弥诺斯王等文明叙事角色”。

### 修改

| 项 | 修改前 | 修改后 |
|---|---|---|
| confidence | medium | **low** |
| uncertainty_note | 无 | 补“神话/传说人物：无同时代史料，historicity: legendary；不把米诺斯文明当作其个人创造。” |
| hierarchy_scope_note | 通用跨切面说明 | 明确“非可确认历史个体，作为米诺斯文明的命名叙事角色挂载” |
| 正文层级区块 | 通用 scope note | 同步上述说明 |

`consensus: tentative`、`evidence_status: source_backed`、`sources`、层级字段不变；`version` 2→3。

## 三、派生与索引

- `03-knowledge/units/_index.json`：institution 32→31、symbol 6→7；Domus Nova 条目改为 `units/symbols/domus-nova.md` / `symbol`。
- `06-runtime/automation/data/existing-ku-registry.json`：重建 253 条，Domus Nova 为 `symbol`。
- `03-knowledge/quality/translation-index.yml`：152→151 条（Domus Nova 不再属于 institutions 索引）。
- `current-health.json`、`governance-backlog.md`、`knowledge-graph-data.json`、运行索引、输出导航、projection manifest 已重建。

## 四、验证

| 检查 | 结果 |
|---|---|
| KU 总数 | 253 |
| type/目录不匹配 | 0 |
| 字段契约错误 | 0 |
| 完整层级 | 253/253，缺 0 |
| `audit_content_quality.py` | 0 |
| `pre_commit_check.py` | 规则漂移 0；字段契约错误 0 |
| `translation-index.yml` | 151 条 |
| role 词表 | 17 值，`representative_work` 合法 |

## 五、剩余待核

- Domus Nova：品牌所有权归属、具体品牌标识与销售数据来源未载；庞蒂、蓝旗亚、“文艺复兴”商场、《多姆斯》杂志均未建 KU。
- King Minos：无同时代史料；`historicity: legendary` 为正文判定，不是正式 frontmatter 字段。
- 历史批次文件（`assignments.yml`、`result.json`、`rationale.csv`）保留原样，不改写；本报告记录后续改判。
- `03-knowledge/graph.json` 为 2026-11-11 遗留图文件，未更新；以 `06-ui-preview/knowledge-graph-data.json` 为准。
