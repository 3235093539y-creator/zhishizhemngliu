# Authority Batch A1：Wikidata / LCNAF 关系补证

> 日期：2026-11-30
> 范围：D10 新增 person/institution/publication/work
> 脚本：`05-scripts/collect_wikidata_relations.py`、`collect_lcnaf_relations.py`

## 一、Wikidata

- API 已可用（`wbsearchentities` / `wbgetentities` 200）。
- 扫描 D10 前 100 个 person/institution/publication/work。
- 使用 claim：
  - P108 employer → institution
  - P69 educated at → institution
  - P50 author → person
  - P170 creator → person
  - P276 location → place
  - P361 part of、P155/P156 predecessor/successor
- 命中并通过目标名匹配：**3 条**

| source | target | 关系 | claim |
|---|---|---|---|
| Alfred Arndt | 包豪斯 | `associated_institution` | P69 |
| Charles Jencks | 哈佛大学 | `associated_institution` | P69 |
| Charles Jencks | 哈佛大学设计研究生院 | `associated_institution` | P69 |

写回 **3 条边**（`associated_institution` 非对称，无 inverse）。

## 二、LCNAF

- `suggest2` 与 MADS JSON 可用。
- 扫描 D10 前 30 个机构。
- 提取 `associatedLocale` 与 `hasEarlierEstablishedForm`。
- 可用关系候选：**0 条**。

原因：

- LCNAF 是名称规范记录，不是 Wikidata 式事实库。
- `associatedLocale` 常只给国家级宽泛地点（Princeton University → United States），不足以建精确 `located_at`。
- `hasEarlierEstablishedForm` 只在少数机构存在，目标未必在库内。

## 三、库状态

| 指标 | 写回前 | 写回后 |
|---|---:|---:|
| KU 总数 | 12,820 | 12,820 |
| relation-index 总边 | 28,926 | **28,929** |
| explicit 边 | 2,237 | **2,240** |
| 孤立单元 | 0 | **0** |

## 四、验证

- `audit_relation_consistency`：broken 0、invalid 0、missing inverse 0、weak 0；孤立 0
- `audit_repo --strict`：0
- `pre_commit_check`：0

## 五、限制

- D10 六篇以台湾设计史/设计研究为主，大量人物在 Wikidata 无条目或只有中文标签，英文名无法命中。
- 目标 QID 的英文标签必须能映射到库内 KU，否则不建边；未做模糊映射。
- 300 人批量因串行 API 过慢被中止；后续可分批、加缓存、并发限速后继续。

## 六、文件

- `collect_wikidata_relations.py`
- `collect_lcnaf_relations.py`
- `06-runtime/checkpoints/relation-batch-09/wikidata-candidates.jsonl`
- `06-runtime/checkpoints/relation-batch-09/lcnaf-candidates.jsonl`（空）
