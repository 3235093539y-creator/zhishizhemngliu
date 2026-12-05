# 全库关系网复审报告（2026-12-05）

> 范围：30,937 条关系边
> 输入：`03-knowledge/quality/relation-index.yml`、`relation-types.yml`
> 新增审计：`05-scripts/audit_relation_semantics.py`

## 一、总览

| 指标 | 复审前 | 复审后 |
|---|---:|---:|
| 总边 | 30,937 | **30,877** |
| explicit | 2,291 | **2,279** |
| 重复三元组 | 48 | **0** |
| 同向 inverse 冲突 | 12 | **0** |
| 同对多关系 | 180 | **170** |
| 端点类型不匹配 | 158 | **152** |
| explicit 缺 evidence_ref | 1,344 | **1,338** |
| 高度 >50 节点 | 13 | **13** |
| broken/invalid/missing inverse/weak | 0 | **0** |
| 孤立单元 | 0 | **0** |

减少 60 条 = 48 条重复边 + 12 条同向 inverse 错误边。

## 二、已修复

### 1. 重复边 48 → 0

同一 `(source,target,relation_type)` 只保留一条。

修复位置：

- `05-scripts/build_relation_index.py` 输出前按三元组去重
- 源 KU 内重复 `relations` 同步去重

### 2. 同向 inverse 12 → 0

错误模式：同一对 `(source,target)` 同时存在 `creator_of` 与 `created_by`、`popularizer_of` 与 `popularized_by`、`has_subject` 与 `subject_of`，方向相同。

已修正 6 张源 KU：

- `boris-schatz` / `bezalel-school-of-arts-and-crafts`
- `jean-marie-gauvreau` / `ecole-du-meuble`
- `jan-tschichold` / `new-typography`
- `mohandas-gandhi` / `khadi`、`charkha`
- `kaogongji` / `zhou-dynasty`

保留方向正确的一条，删除反向错误类型。

## 三、仍待处理

### 1. 端点类型不匹配 152 条

| 关系 | 数量 | 典型 |
|---|---:|---|
| `associated_institution` | 53 | institution→institution、person→series、institution→place |
| `influenced` | 45 | person→place/work/procedure |
| `introduced_by` / `introducer_of` | 26 | term→term（Sumerians、Shang dynasty 等目标类型存疑） |
| `created_by` / `creator_of` | 14 | term→term、symbol→person |
| `published_by` / `publisher_of` | 6 | work→institution、publication→publication |
| `located_at` / `location_of` | 6 | place/polity 反向 |
| `occurred_at` / `scene_of` | 2 | period/place 边界 |

未自动删除：其中多数是目标 KU 的 taxonomy 类型存疑，或关系类型语义较宽，不应由脚本直接改向。

### 2. explicit 缺 evidence_ref 1,338 条

这些边有 `evidence` 文本（多为“来源：第 N 章”），但没有 `evidence_ref` 或 `claim_id`。

按契约应补：

- 具体来源行号，或
- `review_status: needs_evidence`

未批量改写，避免把“有来源但无行号”误降级。

### 3. 高节点

| 节点 | 度 |
|---|---:|
| topics/industrial-production-and-craft | 9,513 |
| themes/c1-industrial-production-and-design-practice | 9,338 |
| topics/print-and-exhibition-culture | 2,023 |
| themes/d1-print-exhibition-and-design-culture | 1,973 |
| topics/design-under-political-economy | 1,647 |
| themes/e1-design-under-political-economy | 1,637 |
| procedures/mass-production-2 | 77 |
| institutions/bauhaus | 53 |
| institutions/deutscher-werkbund | 52 |

前 6 个是层级结构节点，度数高属正常；`mass-production-2`、包豪斯、德意志制造联盟需后续抽查是否有过宽关系。

## 四、验证

- `audit_relation_consistency`：broken 0、invalid 0、missing inverse 0、weak 0；孤立 0
- 关系三元组重复 0
- 同向 inverse 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 五、文件

- 审计脚本：`05-scripts/audit_relation_semantics.py`
- 审计报告：`04-processing/reports/relation-semantics-audit-2026-12-05.md/json`
- 索引生成器：`05-scripts/build_relation_index.py`（新增三元组去重）
