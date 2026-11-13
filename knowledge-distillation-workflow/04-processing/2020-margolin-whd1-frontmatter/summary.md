# 2020-margolin-whd1-frontmatter 蒸馏总结

生成日期：2026-11-10　处理 profile：compact-v4

## 覆盖

- 范围：卷一前置部分 5 个文件（284 行），逐块阅读覆盖 100%
- source blocks：79；semantic units：29；candidates：72（KU 56 + structure 16）

## 决策

- 全部候选经 Agent 裁决 approved 并完成类型化写回（03-knowledge/units 54 个 KU；03-knowledge/structure 16 个节点）
- 知识元初始状态：confidence=medium、consensus=tentative、evidence_status=source_backed（单一来源，无人工工作流不冒充确认）
- 关系以 KU frontmatter relations 镜像写入，由 build_relation_index.py 生成权威 relation-index.yml

## 未解决项（研究债务）

- claim-registry 为空：断言层（如“马格林拒绝 proto-design”等 interpretive claim）待后续批次补建
- 肯辛顿博物馆与 V&A 前身的名称关系、马格林生年、英文原版出版信息等待 verify 外部核验
- 卷一第 1–19 章正文、卷二全部章节未摄入，属后续 ingest 包范围
- toc.md OCR 表格噪声大，页码未作为事实写入任何 KU

## 状态诚实

机械校验通过不等于语义覆盖被接受；本包 semantic_acceptance 记录 Agent 复读验收（accepted_with_findings）。
