# 认识论角色

角色与 `type` 独立：`type` 回答“这是什么知识”，角色回答“这个对象在本研究中扮演什么”。

## 可建卡角色

| 角色 | 含义 |
|---|---|
| `subject` | 研究对象 |
| `actor` | 行动者 |
| `context` | 背景 |
| `source_document` | 证据文献 |

## 不可建卡角色

| 角色 | 处理 |
|---|---|
| `mention_only` | 仅提及；记 mention 表，不建卡 |
| `subject_matter` | 作品题材；不建卡 |
| `apparatus` | 学术装置（被致谢者、书目作者）；不建卡 |

## 与 `role_in_theme` 的区别

- 本文件的角色用于**准入判断**。
- KU frontmatter 的 `role_in_theme` 是层级挂载字段（如 `key_person`、`historical_context`），见 [`../.agents/skills/01-intake/ingest/references/hierarchy-field.md`](../.agents/skills/01-intake/ingest/references/hierarchy-field.md)。
- 两者不互相替代；一个对象可以先以 `actor` 准入，再在 Topic 中承担 `historical_context`。
