# 边界判定树

> 完整十七问与例举见 [`00-十七类知识元细分通用规则.md`](00-十七类知识元细分通用规则.md) §1.2、§15。

## 判定顺序

```text
1. 具体个人？                    → person
2. 有专名的组织？                → institution
3. 地理坐标/区域/聚落？          → place
4. 具体可指认的物/图像/建筑？    → work
5. 有书目/文本身份的文本？       → publication
6. 可执行的方法/流程？           → procedure
7. 单一历史发生项？              → event
8. 稳定概念/类型名/族群/角色/材料？→ term
9. 政体/文明/文化/朝代/时期/过程？→ polity / structure / term / topic
10. 文本载体？                   → carrier
11. 装置/工具/机器/武器/车辆？   → device
12. 时期/时代/分期？             → period
13. 运动/风格/学派/主义？        → movement
14. 体裁/文类？                  → genre
15. 符号/标志/品牌/旗帜？        → symbol
16. 系列（系列展/系列出版）？    → series
17. 基础设施（线路/车站/电网/运河）？→ infrastructure
```

## 常见边界

| 容易误判 | 正确归属 | 理由 |
|---|---|---|
| 鼎、汽车、海报 | `term`（类型名） | 类型名与具体物分离 |
| 青铜方鼎、福特 T 型车 | `work` | 具体那一件 |
| 《死亡之书》 | `publication` | 文本身份 |
| 莎草纸卷轴、泥板、甲骨片 | `carrier` | 物质载体 |
| 陶轮、犁、印刷机 | `device` | 具体装置；使用方法 → `procedure` |
| 青铜时代、战间期 | `period` | 时期，不是事件 |
| 新艺术、风格派、现代主义 | `movement` | 运动/风格，不是 event/culture |
| 期刊、报纸、宣言、目录 | `genre` | 体裁；具体文本 → `publication` |
| 锤子与镰刀标志、卐字 | `symbol` | 符号/标志 |
| 世界博览会、米兰三年展 | `series` | 系列；单届 → `event` |
| 铁路线、车站、电网 | `infrastructure` | 建成物；公司 → `institution` |
| 德国、中国、印度 | `place` | 地理区域；政权 → `polity` |
| 包豪斯 | `institution` | 学校；包豪斯风格 → `movement` |

## 存疑处理

跨义项、原文未载、无法回原文核对的，标 `defer`，写进该章第十二节“待回写”，不硬判。
