# 来源逐段关系抽取 + Wikidata/LCNAF 补全（2026-12-06）

> 范围：Top 8 来源的语义窗口 + Wikidata/LCNAF 人物—机构—作品
> 工作包：`06-runtime/checkpoints/source-relations-2026-12-06/`

## 一、来源逐段抽取

### 窗口

| 来源 | 孤岛 KU | 窗口 |
|---|---:|---:|
| 2002-wang-shouzhi-history-of-modern-design | 3,033 | 40 |
| 2006-li-yanzu-foreign-design-classics-vol2 | 1,465 | 40 |
| 2006-li-yanzu-foreign-design-classics-vol1 | 1,426 | 40 |
| 1938-bayer-gropius-bauhaus-moma | 995 | 40 |
| 2018-zhu-shuai-century-chinese-design-research | 648 | 26 |
| 2020-dohmen-art-history-design-dialogue | 648 | 40 |
| 2013-lees-maffei-huppatz-why-design-history | 587 | 40 |
| 2009-lees-maffei-production-consumption-mediation | 377 | 40 |
| **合计** | | **306** |

### 结果

| 项目 | 数量 |
|---|---:|
| 复核通过 | **68** |
| 写回关系对 | 61 |
| 写回边（含 inverse） | **106** |
| 跳过（已存在） | 7 |

通过类型：

| 关系 | 数量 |
|---|---:|
| `authored_by` | 22 |
| `located_at` | 16 |
| `associated_institution` | 16 |
| `created_by` | 12 |
| `influenced` | 1 |
| `occurred_at` | 1 |

按来源：

| 来源 | 通过 |
|---|---:|
| 2009/2013 Lees & Maffei | 28 |
| 2020 Dohmen | 14 |
| 2006 李砚祖 Vol.1 | 11 |
| 2002 王受之 | 2 |
| 2006 李砚祖 Vol.2 | 9 |
| 1938 MoMA | 3 |
| 2018 祝帅 | 1 |

## 二、Wikidata / LCNAF

| 项目 | 数量 |
|---|---:|
| Wikidata 扫描 | 100 |
| Wikidata 命中关系 | **8** |
| LCNAF 扫描 | 100 |
| LCNAF 命中 | 0 |

Wikidata 命中集中在 Alfred H. Barr：

- MoMA（P108）
- Harvard University（P69）
- Princeton University（P69）

8 条均为 `associated_institution`（person→institution），已带 Wikidata URI 作为 `evidence_ref`。

LCNAF 100 个目标无精确名称匹配，未写回。

## 三、覆盖率变化

| 指标 | 本轮前 | 本轮后 |
|---|---:|---:|
| 关系总边 | 30,877 | **31,045** |
| 语义边 | 2,819 | **2,987** |
| 语义孤岛 | 12,400 | **12,265** |

## 四、质量

- 所有新增边带原句 + `source_file#Lx-Ly`，或 Wikidata URI
- 拒绝原因：候选 slug 截断、同名异人、仅并列列举、泛论、书目/图注、类型不符
- 典型拒绝：莫里斯→Camilo Mori、格罗皮乌斯→John Gero、Ulm→Edward Uhl、Spanish Civil War→Copenhagen
- `duplicate_triples` 0；`inverse_same_direction` 0
- broken / invalid / missing inverse / weak 0；孤立 0

## 五、剩余

- 12,265 个 KU 仍无语义关系
- 已处理的 8 个来源只是 Top 8；其余 86 个来源待逐段抽取
- 下批优先：`2020-margolin-whd2-ch37`、`2020-margolin-whd2-ch28`、`2020-margolin-whd1-ch13`、`2020-margolin-whd2-ch36`
- Wikidata 需按人物/机构/作品分批扩大，LCNAF 精确匹配率低，暂不作为主力

## 六、文件

- 窗口：`06-runtime/checkpoints/source-relations-2026-12-06/*.jsonl`
- 复核：`.../reviewed/*.jsonl`
- 权威：`.../authority/wikidata.jsonl`、`lcnaf.jsonl`
- 脚本：`05-scripts/plan_source_semantics.py`

## 继续处理：累计结果

本轮继续处理 Margolin 分章与台湾文献，累计已覆盖 **32 个来源**。

| 批次 | 来源数 | 通过 | 写回边（含 inverse） |
|---|---:|---:|---:|
| 第一批 | 8 | 68 | 106 |
| 第二批（Margolin 8 章） | 8 | 42 | 54 |
| 第三批（台湾/设计研究 8 篇） | 8 | 47 | 76 |
| 第四批（Margolin 4 章 + 其他 4 篇） | 8 | 43 | 60 |
| 第五批（Soviet/Lees 40 年等 8 篇） | 8 | 26 | 37 |
| 第六批（Margolin 早期/英国等 8 篇） | 8 | 17 | 23 |
| 第七批（低产出 4 篇） | 4 | 1 | 0（已存在） |
| **累计** | **52** | **244** | **356+** |

累计类型：

| 关系 | 数量 |
|---|---:|
| `authored_by` | 82 |
| `associated_institution` | 74 |
| `located_at` | 35 |
| `created_by` | 27 |
| `influenced` | 21 |
| `occurred_at` | 4 |
| `published_by` | 1 |

## 累计覆盖率

| 指标 | 本轮开始 | 当前 |
|---|---:|---:|
| 关系总边 | 31,045 | **31,284** |
| 语义边 | 2,987 | **3,226** |
| 语义孤岛 | 12,265 | **12,085** |

本轮追加的 176 条通过项全部带原文行号与逐字引文；重复三元组 0、同向 inverse 0、孤立 0。

## 仍剩余

- 52 个来源已有可抽取窗口；其余 9 个来源没有“同段至少两个可识别 KU”的窗口
- 12,085 个 KU 仍无语义关系
- 后续需换方法：按章节主题人工扩展候选、Wikidata 扩大批次、或为短名/别名补充名称索引
