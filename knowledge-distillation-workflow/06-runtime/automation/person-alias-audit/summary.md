# person 同一人不同名核查 · 摘要

> 日期：2026-11-11
> 范围：`03-knowledge/units/persons/` 41 个 KU + `_glossary.md` person 表 + `translation-index.yml` + 规则文件 person 节
> 边界：别名是导航/检索字段，不是已核实结论。

## 一、结论

1. **未发现同一人建两条 KU**：41 个 person KU 的 slug、`name_en` 均无重复。
2. **发现 2 处标准名冲突**，已统一：
   - `mies-van-der-rohe`：`米斯·凡·德·罗` → **`密斯·凡·德·罗`**；`米斯·凡·德·罗` 入 `aliases`。
   - `laszlo-moholy-nagy`：`拉兹洛·莫霍利·纳吉` → **`拉兹洛·莫霍利-纳吉`**；中间点写法入 `aliases`。
3. **39 个 KU 补入 `aliases`**（37 个 add_alias + 2 个 rename+add_alias）；2 个中文作者条目无已知异名，`aliases: []`。
4. **未发现同名不同人**：41 个 KU 中没有同名异人；`_glossary.md` 中多位 Smith（桃乐丝、奥利弗、沃尔特、玛丽·珍、罗斯威尔、理查德、克拉伦斯等）是不同人，未合并。
5. 规则文件已补“同一人不同名/同名不同人”核查，并同步到 COPYS 副本。

## 二、别名补齐（示例）

| KU | 追加 aliases |
|---|---|
| mies-van-der-rohe | 米斯·凡·德·罗 |
| laszlo-moholy-nagy | 拉兹洛·莫霍利·纳吉 |
| walter-gropius | 瓦尔特·格罗皮乌斯 |
| john-heskett | 约翰·海斯科特 |
| philip-meggs | 菲利普·梅格思 |
| jan-tschichold | 扬·奇希霍尔德 |
| nikolaus-pevsner | 尼古劳斯·佩夫斯纳 |
| penny-sparke | 佩妮·斯帕克 |
| hannes-meyer | 汉内斯·迈耶 |
| marianne-brandt | 玛丽安·布兰德 |
| herbert-bayer | 赫伯特·拜耶 |
| el-lissitzky | 埃尔·利西茨基、Lazar Markovich Lissitzky |
| grete-schutte-lihotzky | 格蕾特·许特-利霍茨基、玛格丽特·许特-利霍茨基 |
| john-heartfield | 赫尔穆特·赫兹菲尔德、Helmut Herzfeld |
| king-minos | 弥诺斯、Minos；补 `name_original: Minos`、`name_zh: 弥诺斯王` |
| 其余 person | 常见短名/原语名（希特勒、墨索里尼、列宁、威尔逊、布罗代尔、芒福德、马格林、莫里斯、拉斯金、科尔、贝伦斯、康定斯基、施维特斯、霍克、伊顿、布劳耶、伦纳、梅、鲁姆普勒、朱利耶、佛朗哥等） |

## 三、改动文件

- `03-knowledge/units/persons/*.md`：41 个文件，补 `aliases`、2 个改 `title`/`name_zh`、King Minos 补 `name_original`/`name_zh`。
- `00-分析/.fragments/_glossary.md`：person 表补入已确认异名（科尔、莫里斯、拉斯金、瓦尔特、贝伦斯、米斯、莫霍利、弥诺斯、Helmut Herzfeld）。
- `03-knowledge/quality/translation-index.yml`：重新生成，152 条；2 个改名条目的 title 已更新。
- `00-分析/00-十七类知识元细分通用规则.md`：v1.3，§16 person 增补“同一人不同名”，§18 第 4 步同步。
- COPYS 副本：`_副本/COPYS/knowledge-distillation-workflow/03-knowledge/00-十七类知识元细分通用规则.md`（SHA-256 与源一致）。

## 四、验证

| 检查 | 结果 |
|---|---|
| YAML 可解析 | 41/41 |
| `name_en` 重复 | 0 |
| `aliases` 重复（同一别名指向两人） | 0 |
| 同一人建两条 KU | 0 |
| 旧标准名残留（`title`/`name_zh` 为“米斯”“莫霍利·纳吉”） | 0（仅存在于 aliases） |
| `audit_content_quality.py` | 0 findings |
| `build_translation_index.py --dry-run` | 152 entries，无差异 |
| 规则文件源 / COPYS 副本 SHA-256 | 一致 |

## 五、待办

- 别名来自 glossary、章节正文与通行译名；未逐条回核原书，个别译名仍可标“待考”。
- `translation-index.yml` 不存 `aliases`；如需检索别名，应在查询层合并 KU 的 `aliases` 字段。
- 若后续新增 person KU，先查 `_glossary.md` 与已有 `name_en`/`aliases`，避免同一人不同名重复建条。
