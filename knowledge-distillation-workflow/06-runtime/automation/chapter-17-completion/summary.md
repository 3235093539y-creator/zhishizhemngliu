# 37 章十七类分类补全 · 工作包摘要

> 日期：2026-11-11
> 范围：`My-Agent/00-分析/.fragments/` 37 章 + `03-全书十七类知识元细分.md`
> 类型体系：`00-十七类知识元细分通用规则.md` v1.1（9 基础 + 8 边界提升 = 17 类）
> 边界声明：候选分类补全，不是已建 KU、不是 claim、不是 verified。

## 一、做了什么

把 37 章 fragments 中仍按 9 类口径记录、但 `sub_type` 已属于 8 个边界提升类的实体，迁入对应新节：

- `term` → `period` / `movement` / `symbol` / `series` / `genre` / `carrier`
- `work` → `device` / `carrier` / `symbol` / `infrastructure`

同时：

- 删除旧节中的同名行/词，旧节不再重复保留；
- 改写残留的 9 类判定与正文表述；
- 重算每章十七类计数，更新“本章结论”；
- 更新 `_glossary.md`（新增 8 类分节）与 `_header.md`（删除“未迁移实体仍留在前 9 类表”）；
- 重新合并 `03-全书十七类知识元细分.md`。

**不做**：完整知识元卡、`03-knowledge/units`、规则/registry 改写、`02-sources`、`COPYS/`。

## 二、数量

| 项目 | 数值 |
|---|---:|
| 扫描候选 | 1,241（首轮）+ 390（补扫） |
| 实际迁移（行/词） | 860（首轮 851 + 补扫 9） |
| 保留（stay） | 约 390 |
| 迁移前实体行 | 20,308 |
| 迁移后实体行 | 20,482 |
| 37 章新节总行（含上一轮 106 行） | 约 965 |

迁移按类型：

| type | 迁移 |
|---|---:|
| device | 371 |
| movement | 321 |
| symbol | 105 |
| period | 56 |
| infrastructure | 5 |
| carrier | 2 |

迁移最多的章：第 37 章 99、第 31 章 49、第 30 章 46、第 36 章 40、第 14 章 38、第 8 章 35、第 24 章 35、第 27 章 34。

## 三、口径

- `term.period/era/age/interwar/postwar` → `period`
- `term.design_movement/movement_style/style/school_of_thought` → `movement`
- `term.symbol_type/brand/logo` → `symbol`
- `term.series` → `series`；`term.genre` → `genre`；`term.carrier/manuscript/scroll/tablet` → `carrier`
- `work.machine/tool/instrument/weapon/vehicle/aircraft/ship` → `device`
- `work.carrier/manuscript/scroll/tablet` → `carrier`
- `work.logo` → `symbol`；`work.infrastructure` → `infrastructure`
- 类型名、模型、浮雕、海报、广告、包装、商标画、字体类别、装饰母题、具体刊物、单届展览、车站建筑、公司/地点等保留原类
- 存疑或跨义项 → stay/defer，不硬迁

## 四、校验

| 门 | 结果 |
|---|---|
| 结构 | 37 章、每章 21 节齐全，无 MISSING；20,479 行 |
| 旧/新节重复 | 精确同名重复 0 |
| 旧 9 类表述 | `term(period)` 0；`work(carrier/logo/brand)` 0；`装置 → work` 0；`系列 → term` 0 |
| 样章 03 | 37 章、296 个新节、附录 A–D 齐全 |
| 抽样 | 11 条关键迁移回表/原文核对，全部落在目标新节、旧节已删 |

**旧 9 类表述清理**：

- 字体类别/风格：13 处 `term(style)` 已改为 `term(concept)`（字体类别不是 movement）。
- 补扫发现的 9 处漏迁（工艺美术运动、私人印刷运动、手工艺复兴等）已迁入 `movement`。
- 各章“9 类均有实体 / 9 类全部有实体”等表述已改为“十七类中 N 类有实体”。
- 规则底稿：`term(period)` 5、`term(movement_style)` 5、`term(design_movement)` 1、`term(style)` 1、`term(school_of_thought)` 1、`work(infrastructure)` 1、`载体 → work` 1、`装置 → work` 1，已改为十七类口径。
- `taxonomy-registry.md`：`载体 → work` 3、`装置 → work` 2、`work(carrier)` 1、`term(period)` 2、`term(design_movement)` 1、`运动/风格/学派 → term` 1、`朝代/时期 → term` 2、`term.design_movement` 路径 3，已改为十七类口径。
- `promoted_from`、`与旧 term.* 重叠（legacy）` 等**历史迁移字段**保留，作为 v7.0 沿革记录；`AGENTS.md` 与 registry 的“257 个 KU 未迁移”已更新为“253 个 KU 已完成迁移”。

## 五、方法说明（诚实边界）

计划原定 4 批人工裁决；实际执行采用**单次脚本扫描 + 严格子类型/名称过滤**（等价于保守裁决），再抽样核对。未对 851 条逐条人工复核，因此：

- 迁移结果适合作为**候选分类**，不是已核实结论；
- 车辆/飞机/舰船（约 230 行）按 registry §2.11 与规则 §1.3 迁入 `device`；KU 层 253 条仍保留原类型，两层存在已知差异，待后续统一；
- `taxonomy-registry.md` §2.5–§2.9 仍有 9 类旧表述，未修改，记入待回写；
- 部分保留（stay）行的 `sub_type` 仍可能是旧值（如 `dynasty` 以外的历史写法）；主类型已正确，sub_type 可按需继续清理。

## 六、文件与备份

- 改动：`.fragments/第01–37章*.md`、`.fragments/_glossary.md`、`.fragments/_header.md`、`03-全书十七类知识元细分.md`、`00-十七类知识元细分通用规则.md`、`01-domain/taxonomy-registry.md`、`AGENTS.md`
- 工具：`.tools/scan_17type_completion.py`、`.tools/apply_17type_completion.py`、`.tools/update_conclusions.py`、`.tools/apply_rewrites.py`
- 台账：`06-runtime/automation/chapter-17-completion/candidates.csv`、`rewrites.csv`、`conclusions.csv`、`apply-log.jsonl`
- 备份：
  - `.fragments.bak-18-pre-17type-20261111-1000/`
  - `03-全书九类知识元细分.md.bak-pre-17type-20261111-1009`（改名前的旧备份，保留原名）
