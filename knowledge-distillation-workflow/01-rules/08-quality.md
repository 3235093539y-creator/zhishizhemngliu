# 质量门禁

> 使用 COPYS 工作流实际存在的脚本；手册中的 `check_pipeline.py` / `semantic_review.py` 是旧 KDS 名称，本目录不写入。

## 机械检查

| 命令 | 检查什么 |
|---|---|
| `python 05-scripts/audit_repo.py --summary` | 12 必填字段、字段枚举、日期格式、`source_count` 等式、弃用字段、未知字段、type/目录、source path、层级、重复 basename |
| `python 05-scripts/audit_repo.py --strict --summary` | 同上；存在字段级机械错误时退出码 1 |
| `python 05-scripts/audit_content_quality.py` | 空正文、占位、编码、缺失区块、标题/链接一致性 |
| `python 05-scripts/audit_relation_consistency.py` | 关系端点、方向、谓词、双向一致性 |
| `python 05-scripts/pre_commit_check.py` | 提交前规则漂移与字段契约门禁 |
| `python 05-scripts/run_sync_closure.py` | 同步收尾与状态闭包 |
| `python 05-scripts/build_runtime_index.py` | 重建运行索引 |
| `python 05-scripts/build_translation_index.py` | 重建翻译索引 |

字段错误与内容债务的区分见 [`02-fields.md`](02-fields.md) §十二：机械错误阻断，17 类正文覆盖与层级缺失只计内容债务。

## 语义检查

- 逐陈述、逐引用来源是否有审阅结论（`_review.yml` / `_claim_reviews.jsonl` / `_support_bundles.yml`）。
- 正文与引用是否在审阅后发生变化。
- 关系是否经关系判读显式放行。

## 放行顺序

```text
来源 → 准入与建卡 → 证据 → 状态 → 关系与结构 → 回归
```

## 未完成时

- 格式错误：修正后重跑。
- 语义待核：保留证据与异文，状态诚实降级（`partially_verified` / `source_backed` / `unverified`）。
- 机械通过只报“机械通过”，不声称语义验收或已核实。
