# 内容写法

> 正文骨架以 [`../.agents/skills/01-intake/ingest/references/body-template.md`](../.agents/skills/01-intake/ingest/references/body-template.md) 为准。

## 六节结构

与 `body-template.md` 一致：

```markdown
## 描述           1–3 句中文精确描述；term 可改用 ## 定义
## 核心内容       按类型填写专有字段；不得用空泛摘要替代
## 在层级体系中的位置  primary_domain / dimension / theme / topic_memberships / role
## 相关知识元     兼容展示章节；正式关系以 relation-index 为准
## 验证状态       evidence_status / verification_level / last_verified / limits
## 参考文献       Chicago 17th 条目
```

## 写法

1. **先读来源，看它断言了什么**：字段跟着知识走，不跟着模板走。
2. **一字段一属性**：生卒、生地、创作者、委托人分开，禁止合并。
3. **有内容才写**：无支撑的字段整段不出现，不写“待补”“None”。
4. **每个值可追溯**：句末带来源与定位，如 `[S1，L338]`。
5. **双语语义对应**：中英文描述表达同一范围与限定，不逐句硬译。
6. **区分事实、来源评价与研究分析**：归属清楚，不把推断写成事实。

## 值的形式

| 类型 | 规则 | 例 |
|---|---|---|
| 日期 | ISO 或明确精度 | `1868-04-28`、`约 1600`、`1650?` |
| 人名 | 中文（英文）；原语另列 | `卡拉瓦乔（Caravaggio）` |
| 尺寸 | 数值 + 单位 + 测量对象 | `高 120 cm × 宽 90 cm（画面）` |
| 证据 | `[S1，L338]` / `[S1，L338–340]` | 散文句末 |
| 未知 | 三选一：`未核 / 未载 / 不适用` | 不写“不详” |

禁止：只有年份补成 1 月 1 日；估值写成精确值；为填字段编造数值。
