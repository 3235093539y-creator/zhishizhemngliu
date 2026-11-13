# 八条总原则

| # | 原则 | 落点 |
|---|---|---|
| P1 | 先分类，后建卡 | 过准入才建卡 |
| P2 | 分类按知识种类，不按对象属性 | `type` 回答“这条知识是什么” |
| P3 | 一个字段一个维度 | 类型、子类、角色分开存 |
| P4 | 相邻类型用一个判定问题区分 | 见 [`01-boundary.md`](01-boundary.md) |
| P5 | 证据状态是派生的，不是填的 | `evidence_status` 由脚本派生 |
| P6 | 写不出知识陈述就不建卡 | 至少一条可追溯陈述 |
| P7 | 知识发现靠语义推理，涌现不写死 | KU → Topic → Theme → Dimension → Domain |
| P8 | 进池，不删除、可复活 | Other／候选关系／休眠／mention |

## 使用方式

1. 读到对象先过 P1/P2/P4：它是什么知识种类？
2. 过 [`admission.md`](admission.md) 四问；不过则记 mention 或 pending。
3. 建卡时按 [`02-fields.md`](02-fields.md) 与 [`02-content-fields.md`](02-content-fields.md) 写。
4. 证据与状态按 [`05-evidence.md`](05-evidence.md) 派生，不手填。
5. 关系按 [`04-relations.md`](04-relations.md) 与 [`predicates.yml`](predicates.yml)。
6. 类型/子类/谓词不够用时，进候选池，不临时新增。
