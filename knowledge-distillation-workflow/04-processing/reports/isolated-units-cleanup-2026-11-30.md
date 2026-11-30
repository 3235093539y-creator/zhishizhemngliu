# 剩余独立单元处理报告

> 日期：2026-11-30
> 目标：处理 1,989 个孤立单元

## 一、根因

孤立单元构成：

- publication 1,164
- work 824
- person 1

这些 publication/work 并非没有层级字段，而是 `05-scripts/build_relation_index.py` 的 `allowed_hierarchy_roles` 漏了两个实际在用的角色：

- `key_publication`
- `key_work`

另有 `civilization_context` 也未列入。结果：所有以 `key_publication` / `key_work` 挂载的 publication/work 都没有生成 `member_of` 边，被误判为孤立。

## 二、修复

在 `allowed_hierarchy_roles` 增加：

- `key_publication`
- `key_work`
- `civilization_context`

重建 relation-index 后，这些 KU 通过 `primary_theme` 与 `topic_memberships` 获得 `member_of` 边。

## 三、语义关系补强

对 1,989 个孤立单元另跑了：

- 描述关系候选 53 条
- 来源段落候选 105 条

复核通过 19 条唯一边（描述 14、来源 6，其中 1 条重复），写回 38 条边：

- `authored_by` 7
- `created_by` 5
- `published_by` 4
- `instantiates` 2
- `located_at` 1

## 四、结果

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| 孤立单元 | 1,989 | **0** |
| relation-index 总边 | 21,818 | **26,558** |
| inferred_by_rule 边 | 19,665 | **24,405** |
| explicit 边 | 2,153 | 2,153 |
| KU 总数 | 11,686 | 11,686 |

## 五、验证

- `audit_relation_consistency.py`：broken 0、invalid 0、missing inverse 0、weak 0；孤立 0
- `audit_repo.py --strict`：0
- `pre_commit_check.py`：0
- `duplicate_titles` 0；`cross_type_same_name` 166

## 六、说明

- “孤立清零”主要来自层级 `member_of` 正确生成，不是给每张卡硬造语义关系。
- 新增语义边仅 38 条，均经原句复核。
- 166 组跨类型同名仍保留区分，均有 `disambiguation`。

## 七、文件

- 修复：`05-scripts/build_relation_index.py`
- 工作包：`06-runtime/checkpoints/isolated-batch-01/`
- 复核：`isolated-batch-01/reviewed.jsonl`、`review-summary.md`
