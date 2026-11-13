# 工作流

> 技能契约见 [`../.agents/skills/**/SKILL.md`](../.agents/skills/)，路由见 [`../.agents/pipeline.md`](../.agents/pipeline.md)。

## 五个语义任务

| 任务 | 做什么 | 触发 |
|---|---|---|
| **阅读提炼** | 切分 → 逐段读 → 消歧 → 判角色/类型/准入 → 建卡或补卡 | 新来源 |
| **补足** | 从来源外补缺口，逐行阅读后写入，标 `origin: external` | 有缺口 |
| **验证** | 核对事实、裁决冲突 | 要核对/有冲突 |
| **发现** | KU → Topic → Theme → Dimension → Domain | 攒够 20 个新 KU |
| **呈现** | 查询、图谱、报告 | 按需 |

## 阅读提炼

```text
切分（书籍结构）→ 逐段读 → 发现对象
  → 每个对象：
      判新/旧（全库检索）
        ├─ new  → 过角色/类型/准入闸门 → 建卡
        ├─ same → 复用已有卡，补充新信息
        ├─ merge → 合并
        └─ undecided → 挂起
  → 记录分类账（admit/reject/pending）
  → 记录陈述、关系、证据
→ 读完全书 → 全局分析 → 沉淀进“来源语境”
```

## 一次完整流程

1. 登记来源：`02-sources/<source>/README.md` 与来源元数据。
2. 检查转写：OCR/分章覆盖与收尾疑点。
3. 阅读提炼：建卡 / 补卡 / 分类账。
4. 登记证据：证据 9 列。
5. 语义判读：`_review.yml` / `_claim_reviews.jsonl` / `_support_bundles.yml`。
6. 状态派生：按 [`05-status-derivation.md`](05-status-derivation.md)。
7. 重建派生：`scripts/build_runtime_index.py`、`build_translation_index.py`、`build_knowledge_graph_data.py` 等。
8. 检查：`scripts/audit_repo.py --summary`、`audit_content_quality.py`、`audit_relation_consistency.py`、`pre_commit_check.py`。
9. 知识发现：攒够 20 KU 后，Agent 触发。

## 修改后必做

```bash
python scripts/audit_repo.py --summary
python scripts/audit_content_quality.py
python scripts/audit_relation_consistency.py
python scripts/pre_commit_check.py
python scripts/build_runtime_index.py
python scripts/build_translation_index.py
```

## 工作流如何调整

| 情形 | 调整 |
|---|---|
| 新来源 | 先登记来源 → 转写检查 → 阅读提炼 |
| 规则变化 | 同步 `README.md`、`07-pipeline.md`、`08-quality.md` 及相关证据规则 |
| 类型/子类新增 | 先入 Other 池，攒够同类再涌现；不得为单个案例新增 |
| 字段缺口 | 进字段候选池，攒够 ≥5 个对象再转正 |
| 谓词缺口 | 进候选关系池，攒够 ≥5 条或跨 3 来源再评估 |
| 卡片废弃 | `status: superseded`，替代关系进关系层，不删除 |
| 结构失去支撑 | 进休眠池，可复活，不删除 |
