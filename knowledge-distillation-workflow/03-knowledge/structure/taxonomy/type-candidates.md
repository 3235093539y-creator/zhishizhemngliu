# 类型候选观察队列

| candidate | status | evidence | boundary test | hierarchy impact | unresolved | decision_date |
|---|---|---|---|---|---|---|
| `polity` | adopted | 中国、古埃及、新巴比伦王国、波斯帝国、吕底亚王国、苏美尔城邦等政治实体在《世界设计史》中反复成为分析单位；现有 `place` 只能承载地理，`institution` 只能承载组织，`term` 会丢失首都/领土/政体/存续期 | 政权 → polity；领土/首都 → place；王朝/时期 → term；文明 → civilization；文化 → culture；单一事件 → event | 新增 `03-knowledge/units/polities/`，不改变七级主干 | 古代政体与现代国家边界的关系；中国等长时段政体是否按王朝拆分 | 2026-11-04 |
| `civilization` | adopted | 古埃及文明、美索不达米亚文明、苏美尔文明、爱琴海文明、印度河流域文明等以城市、文字、政体、社会分层、复杂经济、大型公共工程为标志 | 文明综合体 → civilization；单一考古学文化 → culture；单一政权 → polity；纯地理 → place；王朝/时期 → term | 新增 `structure/civilizations/`，插在 theme 与 culture 之间；主干由五级扩展为七级 | 文明是否可以嵌套（美索不达米亚 > 苏美尔）；现代国家边界与古代文明边界的关系 | 2026-11-04 |
| `culture` | adopted | 仰韶文化、大汶口文化、龙山文化、二里头文化、乌鲁克文化、绳文文化、瓮棺文化等以共同物质遗存组合为标志 | 考古学/区域文化 → culture；文明综合体 → civilization；单一政权 → polity；纯地理 → place | 新增 `structure/cultures/`，插在 civilization 与 topic 之间；主干由五级扩展为七级 | 文化跨越文明/政体时的主归属；文化与族群的边界 | 2026-11-04 |

## 记录规则

- 新类型先进入本队列，写清 evidence、boundary test、hierarchy impact、unresolved items。
- `sub_type` 能表达的问题不晋升为新类型。
- 本队列不替代 `taxonomy-registry.md` 的正式登记；晋升后必须同步 registry、脚本、测试和迁移映射。
