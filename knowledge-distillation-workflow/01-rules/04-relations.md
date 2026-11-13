# 关系与谓词

> 受控谓词以 [`predicates.yml`](predicates.yml) 为准（镜像 [`../.agents/skills/01-intake/ingest/references/relation-types.yml`](../.agents/skills/01-intake/ingest/references/relation-types.yml)）。关系治理见 [`../.agents/skills/05-quality/lint/references/relation-governance.md`](../.agents/skills/05-quality/lint/references/relation-governance.md)。

## 谓词规则

1. 只使用 `predicates.yml` 中列出的谓词；未列入的不得使用。
2. `domain/range` 是强制表：`member_of` 只允许 person → family/institution；不符的关系不建。
3. 禁止泛关联：`related_to`、`associated_with` 不作为正式关系使用。
4. 关系方向、角色、时间、范围、证据必须逐项写明。

## 关系区写法

```markdown
## 关系

**与人物**
- 父亲：`persons/maffeo-barberini.md`。[S1，p.10]

**与作品**
- 创作者：`works/calling-of-saint-matthew.md`。1599–1600。[S1，p.22]
```

规则：每条一行、谓词受控、链接指向对方卡、双向都写、机器去重存一条边。

## 关系门禁

正式边必须经 `04-knowledge/quality/` 的关系判读显式放行：

- `verdict: supported` + `reviewed: true` + 方法/依据/理由；
- 断言指纹匹配（改内容或来源即失效）；
- 证据不足保持 `pending`，不因带引注自动转正。

## 与谓词演化的关系

谓词缺口进 [`04-relation-evolution.md`](04-relation-evolution.md) 的候选池；≥5 条或跨 3 来源再评估。新增谓词先改上游 `relation-types.yml`，再同步 `predicates.yml`。
