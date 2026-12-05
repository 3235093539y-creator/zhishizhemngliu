# 系统升级记录

## 工作流复刻初始化

- 原工作流按字节复刻，来源及哈希见 workflow-copy-manifest.json。
- 新增空数据目录与复用说明，不复制源项目知识和历史验收结果。
- 未执行新领域语义适配，未初始化 Git，未启用或验证客户端 Hook。
- 复制与回归验证结果见交付文件夹的 validation-report.json。
- 新项目正式运行后在本文件追加其自身升级记录。

## v5.4.0 新增 `polity` 第 9 类（2026-11-04）

- **变更**：Knowledge Unit 从 8 类扩展为 9 类，新增 `polity` 政治实体/政治主体。
- **边界**：政权归 `polity`；领土、首都、城市、区域归 `place`；组织机构归 `institution`；王朝/时期归 `term`；文明/文化走 structure node；单一事件归 `event`。
- **依据**：中国、古埃及、新巴比伦王国、波斯帝国、吕底亚王国、苏美尔城邦等政治实体在《世界设计史》中反复作为分析单位，现有类型无法同时承载领土、政权与存续期。
- **迁移**：当前 `03-knowledge/units/` 为空，无历史 KU 迁移；临时 `place.sub_type: political_entity` 遇到时迁移为 `polity`。
- **同步**：`01-domain/taxonomy-registry.md`、`taxonomy.md`、`knowledge-unit-field-contract.md`、`body-template.md`、`type-verification.md`、`apply-gates.md`、审计脚本、图谱脚本与测试已按 9 类同步。
- **验证**：见本次执行的 `audit_repo.py --summary`、`audit_rule_drift.py`、`pytest` 结果；Git 全量 closure 因当前副本未初始化 Git 暂不执行。

## v5.5.0 扩展为七级层级（2026-11-04）

- **变更**：层级从五级扩展为 `domain -> dimension -> theme -> civilization -> culture -> topic -> KU`；新增 `civilization`、`culture` 两类 structure node。
- **边界**：文明是“制度—城市—文字—国家”综合体；文化是“共同物质遗存组合”的考古学单位。文明可包含文化，文化不能自动升级为文明。
- **存储**：新增 `03-knowledge/structure/civilizations/`、`03-knowledge/structure/cultures/`；`hierarchy_version` 升级为 v8.0.0。
- **关系**：主干归属用 `parent_theme` / `parent_civilization` / `parent_culture`；`part_of`、`located_at`、`overlaps_with` 只表达跨切面关系。
- **本轮范围**：只建类型、目录、脚本、验证与治理规则，不创建古埃及文明、仰韶文化等具体节点。
- **同步**：`hierarchy-field.md`、`taxonomy-registry.md`、`AGENTS.md`、`README.md`、`taxonomy.md`、`build-hierarchy/SKILL.md`、`type-verification.md`、`relation-governance.md`、审计/图谱/关系脚本与测试已按七级同步。

## v5.6.0 九类 KU 类型体系补全（2026-11-11）

- **变更**：`01-domain/taxonomy-registry.md` 从 v4.0 升至 v5.0；9 类 KU 每类补全定义、收/不收边界、canonical `sub_type` 词表（合计 213 个值）、legacy alias 与 12 组跨类型边界总表。
- **兼容**：canonical 用英文 snake_case；旧中文 `sub_type` 不改现有 KU，读取时按 registry 别名映射；下次编辑该 KU 时再归一。
- **废弃 sub_type**：`event.movement` → `term.design_movement`；`place.design_institution/museum/school` → `institution`；`place.political_entity` → `polity`。
- **同步**：`.agents/skills/01-intake/ingest/references/taxonomy.md` 的 9 条 `sub_type` 行、`01-domain/index.md` 的 registry 描述、`06-runtime/governance/taxonomy-migration-map.json`（新增 1 条 `add_subtype_vocabulary`，total_entries=4）。
- **范围**：不重判、不改写 257 个现有 KU；不处理来源、层级、关系缺口。
- **验证**：`audit_repo.py --summary` 的 `total_units` 仍为 257，`type_coverage` 9/9；registry 与 taxonomy.md 的 9 条 canonical 词表逐行一致；JSON 合法。

## v6.0 新增 17 个边界提升 type（2026-11-11）

- **变更**：经用户确认，把 `00-分析/00-十七类知识元细分通用规则.md` §15.1 的 17 组已裁决边界提升为 17 个顶层 KU type；类型总数 9 → 26。
- **新类型**：`type_name`、`architecture`、`carrier`、`device`、`knowledge_system`、`social_group`、`political_entity`、`organization`、`regime`、`period`、`movement`、`genre`、`assertion`、`civilization_entity`、`symbol`、`series`、`infrastructure`。
- **目录**：`03-knowledge/units/` 新增 17 个类型目录（含 `.gitkeep`），与 9 个基础目录合计 26 个。
- **同步**：`taxonomy-registry.md` v6.0、`AGENTS.md`、`workflow-overrides.md`、`naming-conventions.md`、`taxonomy.md`、`knowledge-unit-field-contract.md`、`body-template.md`、`05-scripts/audit_repo.py`、`taxonomy-migration-map.json`。
- **范围**：本轮只加类型、目录与规则；现有 257 个 KU 不迁移，仍用原 9 类。17 类与旧类存在语义重叠，后续按 `promoted_from` 逐类迁移。
- **验证**：`03-knowledge/units/` 26 个目录；audit 可运行，`total_units` 仍为 257；migration map `total_entries=5`；JSON 合法。

## v7.0 收缩为 17 类（2026-11-11）

- **变更**：v6.0 的 26 类收缩为 17 类（9 基础 + 8 边界提升）。保留语义独立的 `carrier`、`device`、`period`、`movement`、`genre`、`symbol`、`series`、`infrastructure`。
- **降级**：`type_name`、`architecture`、`knowledge_system`、`social_group`、`political_entity`、`organization`、`regime`、`assertion`、`civilization_entity` 降回 `sub_type`/旧 type/结构节点，不再作为 KU `type`。
- **目录**：删除 9 个降级类型目录；`03-knowledge/units/` 保留 17 个类型目录（含 `.gitkeep`）。
- **同步**：`taxonomy-registry.md` v7.0、`AGENTS.md`、`README.md`、`pyproject.toml`、`workflow-overrides.md`、`naming-conventions.md`、`taxonomy.md`、`knowledge-unit-field-contract.md`、`body-template.md`、`05-scripts/audit_repo.py`、`taxonomy-migration-map.json`。
- **范围**：本轮只改类型体系；现有 257 个 KU 不迁移，仍用原 9 类。
- **验证**：17 个类型目录；audit `total_units=257`、`type_coverage=9/17`；migration map `total_entries=6`；JSON 合法。

## v7.1 257 个 KU 迁移到 17 类（2026-11-11）

- **变更**：253 个 KU 全部按 v7.0 17 类重新分类；37 个换 type，125 个仅归一 `sub_type`，91 个保持不变。
- **新类型接收**：movement 11、symbol 6、carrier 4、device 4、period 4、series 4、infrastructure 2；`genre` 暂空（无体裁级 KU）。
- **重复合并**：4 组重复事件归档到 `06-runtime/archive/ku-duplicates/`；保留条目的 `aliases` 已并入被归档标题。
- **关系**：所有 `relations.target` 与 `## 相关知识元` 链接按旧路径→新路径改写；relation index 重建为 529 条，broken target 0。
- **同步**：`translation-index.yml`、`knowledge-graph-data.json`、`06-runtime/automation/index.md`、`06-ui-preview/index/index.md`、`current-health.json`、`governance-backlog.md` 已重建。
- **验证**：`total_units=253`、`type_coverage=16/17`、`required_field_missing=0`、`unknown_type_dirs` 无、`audit_rule_drift=0`；`pytest` 仅余 4 个与本次无关的既有失败。
- **台账**：`06-runtime/automation/ku-migration-17/ledger.csv` 与 `summary.md`。

## v7.2 KU 字段规范 v2.1 落地（2026-11-11）

- **变更**：字段语义规范收敛到 `01-rules/02-fields.md` v2.1，并新增机读镜像 `01-rules/02-fields.schema.yml`；`.agents/.../knowledge-unit-field-contract.md` 升至 v2.1，只保留脚本硬校验的 12 个机械必填字段。
- **统一字段**：`language_original`、`name_zh`、`translation_status`；新增正式字段 `uncertainty_note`。
- **弃用字段**：`name_original_language`、`title_original_language`、`title_zh`、`term_zh`、`academic_translation_status`，253 个 KU 已机械替换。
- **脚本**：`audit_repo.py` 增加弃用字段、日期格式、`source_count` 等式、枚举与条件必填校验；`pre_commit_check.py` 增加字段契约门禁。
- **范围**：只改字段名、字段值与规范/脚本；不补层级与正文语义内容。
- **验证**：弃用字段 0、`required_field_missing=0`、`source_count` 不符 0；`pytest` 通过；`audit_rule_drift=0`。

## v7.3 层级挂载 Batch H1（2026-11-13）

- **变更**：119 个缺层级字段的 KU 全部补全，`complete_assignments` 从 134 升至 253，`units_missing_any_assignment=0`。
- **新结构**：新增 6 个 Topic（B.1 人类文明概念、C.1 材料工具技术、C.1 生产组织标准化、D.1 品牌商标消费、E.1 帝国殖民民族国家、E.1 战争革命政治符号）；Topic 总数 7→13。
- **角色**：受控词表 15→17，新增 `key_work`、`key_publication`；`DEFAULT_ROLE_BY_TYPE` 覆盖 17 类。
- **工具**：新增 `_hierarchy_schema.py`、`apply_hierarchy_assignments.py`（非 Git 直接写回）、`build_structure_index.py`、`sync_hierarchy_body.py`；`apply_topic_memberships.py` 与 `hierarchy_stress_test.py` 改为共享常量。
- **范围**：只补主/次挂载与正文层级区块；不改证据、置信度、共识、关系与类型。
- **验证**：253/253 完整挂载；`hierarchy_structure_issues=0`；字段契约错误 0；`audit_content_quality` 0；`pre_commit_check` 0；新增测试 6 passed。
- **台账**：`06-runtime/checkpoints/hierarchy-batch-01/`；报告 `04-processing/reports/hierarchy-batch-01.md`。

## v7.4 低置信度挂载复核（2026-11-13）

- **Domus Nova**：依据第 27 章原文与品牌归类规则，从 `institution(other)` 改判为 `symbol(brand)`；文件移至 `units/symbols/`，主挂载改 D.1 品牌与大众消费、次挂载 C.1 手工艺理想与工业生产；正文按来源重写，补真实 `doc_id`/`source_file`。
- **King Minos**：类型与 B.1 挂载保留；按 legendary 规则将 `confidence` 降为 `low`，补 `uncertainty_note` 与“非可确认历史个体”的 scope note。
- **同步**：`units/_index.json`（institution 31、symbol 7）、`existing-ku-registry.json`、`translation-index.yml`（151 条）、health/backlog/graph/导航/manifest。
- **验证**：253 个 KU；type/目录不匹配 0；字段契约错误 0；完整层级 253/253；`audit_content_quality` 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/hierarchy-review-2026-11-13.md`。

## v7.5 知识蒸馏 Batch D1：ch01 / ch09 / ch17（2026-11-17）

- **范围**：3 章、1273 行原文、57 个 source block、31 个语义单元、90 条候选；生成 3 个 compact-v4 处理包。
- **写回**：67 个新 KU、23 个既有 KU 合并；KU 总数 253→320；关系 529→1135（显式 345）。
- **去重**：`great-exhibition-1851` 与既有 `1851-crystal-palace-exhibition` 同指，合并而非新建。
- **外部证据**：Wikipedia EN 120 目标，36 条 strong 证据 apply 为 `partially_verified`/L1；84 条弱匹配/无页面阻断；Wikidata 超时停止。
- **工具**：新增 `05-scripts/apply_unit_candidates.py`；修复 `build_chapters_batch.py` 的 README 跳过与 `existing_target` 状态、`audit_relation_consistency.py` 的 17 类目录、`audit_unverified_queue.py` 的 README 跳过。
- **验证**：3/3 处理包通过；字段错误 0；层级 320/320；内容质量 0；关系 broken/invalid/missing inverse 0；pre-commit 0。
- **报告**：`04-processing/reports/distill-batch-01.md`。

## v7.6 知识蒸馏 Batch D2A：ch02–ch07（2026-11-17）

- **范围**：6 章、180 条候选、6 个 compact-v4 处理包；均通过覆盖与语义工件校验。
- **写回**：128 个新 KU、52 个既有 KU 合并；KU 总数 320→448；关系 1135→1872（显式 643）。
- **外部证据**：Wikipedia EN 120 目标，48 条 strong 证据 apply 为 `partially_verified`/L1；弱匹配/无页面阻断；Wikidata 未跑。
- **修复**：3 条 `contains` 关系的反向 `member_of` 对齐；来源登记累计 9 条。
- **验证**：字段错误 0；层级 448/448；内容质量 0；关系 broken/invalid/missing inverse 0；pre-commit 0。
- **报告**：`04-processing/reports/distill-batch-02a.md`。

## v7.7 知识蒸馏 Batch D2B：剩余 11 章（2026-11-17）

- **范围**：ch10、ch22–ch24、ch26–ch27、ch30–ch32、ch34–ch35；330 条候选、11 个 compact-v4 处理包。
- **写回**：225 个新 KU、105 个既有 KU 合并；合并重复 Ashbee 后 KU 总数 448→672；关系 1872→3364。
- **去重**：`great-exhibition-1851`、`great-depression` 映射到既有 slug；`c-r-ashbee` 合并入 `charles-robert-ashbee`。
- **外部证据**：Wikipedia EN 120 目标，45 条 strong 证据 apply 为 `partially_verified`/L1；弱匹配/无页面阻断。
- **修复**：ch30/ch32 source-map 末块补至文件末尾；Gorell 报告标题补英文。
- **验证**：11/11 处理包 valid；字段错误 0；层级 672/672；内容质量 0；关系 broken/invalid/missing inverse 0；pre-commit 0。
- **报告**：`04-processing/reports/distill-batch-02b.md`。

## v7.8 知识蒸馏 Batch D3：ch08 全候选（2026-11-17）

- **来源**：`文献仓库` 第 8 章原文（与 `02-sources` 同字节，798 行）+ 分类报告主表 469 条。
- **建卡**：365 条（363 新建、2 合并），104 条因原文未逐名命中暂缓；KU 总数 672→1035。
- **工具**：新增 `05-scripts/build_chapter_from_report.py`（报告主表→章节 YAML）；`build_chapters_batch.py` 的 TYPE_DIR 扩到 17 类。
- **关系**：3364→4016；孤立单元 5→43（全候选策略的已知代价）。
- **外部证据**：Wikipedia EN 120 目标，47 条 strong apply；最终 101 个 KU 为 `partially_verified`/L1。
- **验证**：处理包 valid；字段错误 0；层级 1035/1035；内容质量 0；关系 broken/invalid/missing inverse 0；pre-commit 0。
- **报告**：`04-processing/reports/distill-batch-03.md`。

## v7.9 知识蒸馏 Batch D4：ch11–ch16（2026-11-17）

- **范围**：6 章、2,669 条报告候选、6 个 compact-v4 包；1,890 新建、47 合并、652 暂缓。
- **工具**：`build_chapter_from_report.py` 增加重音转写、`name_en` 去重、泛称/长列表过滤、标题规范化。
- **写回**：KU 总数 1035→2925；关系 4016→7152；孤立单元 43→374。
- **外部证据**：Wikipedia EN 120 目标，22 条 strong apply；最终 104 个 KU 为 `partially_verified`/L1。
- **验证**：6/6 处理包 valid；字段错误 0；层级 2925/2925；关系 broken/invalid/missing inverse 0；pre-commit 0；内容审计仅 14 条英语优先标题债务。
- **报告**：`04-processing/reports/distill-batch-04.md`。

## v8.0 知识蒸馏 Batch D5：剩余 9 章（2026-11-17）

- **范围**：ch18、ch19、ch20、ch25、ch28、ch29、ch33、ch36、ch37；报告候选 4,664 条，9 个 compact-v4 包。
- **写回**：3,245 新建、118 合并；KU 总数 2,925→6,167；关系 7,152→12,536。
- **清理**：删除 3 条重复/垃圾卡（People's Commissariat、terms/event ×2）。
- **外部证据**：Wikipedia collector 在 120 目标批次超时，本批未写回证据；仍为 partially_verified 104。
- **验证**：9/9 处理包 valid；字段错误 0；层级 6,167/6,167；关系 broken/invalid/missing inverse 0；pre-commit 0；内容审计剩 244 title_format + 23 cross_type。
- **报告**：`04-processing/reports/distill-batch-05.md`。

## v8.1 知识蒸馏 Batch D6：三篇设计研究文献（2026-11-26）

- **范围**：Designerly Ways of Knowing（1982）、设计学科与设计科学（2001）、生产—消费—中介范式（2009）；505 条正文候选。
- **写回**：461 新建、44 合并；KU 总数 6,167→6,628；关系 12,536→13,215。
- **来源**：三篇原文复制到 `02-sources/`，registry 累计 38 条；参考文献作者/书目不建卡。
- **工具**：新增 `05-scripts/build_paper_from_classification.py`；`build_chapters_batch.py` 支持 `meta.citation` 覆盖。
- **外部证据**：Wikipedia EN 120 目标，40 条 strong apply；109 个 KU 为 `partially_verified`/L1。
- **验证**：3/3 处理包 valid；字段错误 0；层级 6,628/6,628；关系 broken/invalid/missing inverse 0；pre-commit 0；内容审计 333 项（标题格式/跨类型/重复标题债务）。
- **报告**：`04-processing/reports/distill-batch-06.md`。

## v8.2 知识蒸馏 Batch D7：其余五篇设计史文献（2026-11-26）

- **范围**：2010 Cross、2013 Lees-Maffei & Huppatz、2016 Lees-Maffei、2016 Palmer & Dodson、2017 Lees-Maffei；1,010 条正文候选。
- **写回**：711 新建、298 合并；KU 总数 6,628→7,339；关系 13,215→14,339。
- **来源**：五篇原文复制到 `02-sources/`，registry 累计 43 条；参考文献作者/书目不建卡。
- **外部证据**：Wikipedia EN 120 目标，47 条 strong apply；110 个 KU 为 `partially_verified`/L1。
- **验证**：5/5 处理包 valid；字段错误 0；层级 7,339/7,339；关系 broken/invalid/missing inverse 0；pre-commit 0；内容审计 395 标题格式 + 59 跨类型 + 4 重复标题。
- **报告**：`04-processing/reports/distill-batch-07.md`。

## v8.3 关系 Batch R2：新增知识元关系（2026-11-26）

- **范围**：D6/D7 新增 1,156 个 KU；此前 1,155 个 `relations: []`、302 个完全孤立。
- **方法**：只从描述中的明确“著/编/设计/提出”表述提取；拒绝同源、同章、同 tag、层级共成员与纯共现。
- **结果**：63 候选、53 批准、10 条姓氏误配剔除；写回 106 条边（53 对 + inverse）。
- **覆盖**：新–新 48 对、新–旧 5 对；触及 92 个新 KU。
- **库状态**：relation-index 14,279→14,385；explicit 1,344→1,450；孤立 1,238→1,194。
- **验证**：`audit_relation_consistency` 0；`audit_repo --strict` 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/relation-batch-02.md`。

## v8.4 新增文献 17 类知识元分类（2026-11-27）

- **新增来源**：王受之《世界现代设计史》（2002）、祝帅《中国设计研究百年》（2018）；registry 累计 45 条。
- **王受之**：12 章、3,427 条候选；`04-processing/reports/05-世界现代设计史-十七类知识元分类.md`。
- **祝帅**：原文提取仅完整覆盖第 1–4 章，805 条候选；`06-中国设计研究百年-十七类知识元分类.md`。
- **跨书索引**：`07-新增两书跨书索引.md`，与马格林 37 章报告对照，只列出现，不做同指裁决。
- **工具**：`05-scripts/merge_book_classification.py`；section 文件在 `06-runtime/checkpoints/new-books-classification/`。
- **验证**：3,427 + 805 行均 6 列、来源为 `正文 Lx-Ly` 且落在章段内；同章零重复；`pre_commit_check` 0、`audit_repo --strict` 0。
- **未做**：未写 KU、未建 claim、未做外部核验、未重分类马格林 37 章。

## v8.5 知识蒸馏 Batch D8：两本新增设计史文献（2026-11-27）

- **来源**：王受之《世界现代设计史》（2002）、祝帅《中国设计研究百年》（2018）。
- **分类**：4,232 条候选 → 去重 3,526 个 KU 候选。
- **写回**：新建 3,196、合并 330；KU 总数 7,309→10,505。
- **覆盖**：王受之 12 章全覆盖；祝帅仅第 1–4 章（原文 md 缺第 5–15 章）。
- **工具**：`05-scripts/build_book_chapters_from_report.py`；2 个 compact-v4 包均 valid。
- **验证**：字段错误 0；层级 10,505/10,505；关系一致 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **债务**：40 组同标题重复、156 组跨类型同名、446 条标题格式；1,905 个孤立单元。
- **报告**：`04-processing/reports/distill-batch-08.md`。

## v8.6 D8 重复清理与关系 Batch R3（2026-11-27）

- **重复清理**：35 组同标题合并、5 组 place/polity 与 event/period 改名消歧；KU 10,505→10,470；`duplicate_titles` 40→0。
- **关系**：D8 新增 KU 候选 195、批准 182、写回 364 条边（含 inverse）；新–新 173、新–旧 9。
- **库状态**：relation-index 19,348→19,712；explicit 1,450→1,814；孤立 1,903→1,738。
- **工具**：`05-scripts/clean_book_duplicates.py`；`plan_new_unit_relations.py` 支持 `--new-yaml`。
- **验证**：字段/层级/关系审计 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/duplicate-cleanup-2026-11-27.md`、`relation-batch-03.md`。

## v8.7 place/polity 主卡审计（2026-11-27）

- **口径**：同一地名一个 polity 主卡 + 一个 place 地区卡。
- **扫描**：44 组 place/polity 同名组。
- **已修正 6 组**：美国、苏联、东德、西德、古巴、暹罗。
- **待处理**：28 组 polity 待提升、4 组 place 重复待合并、6 组待人工裁决。
- **工具**：`05-scripts/audit_place_polity.py`；报告 `04-processing/reports/place-polity-audit-2026-11-27.md`。
- **验证**：`duplicate_titles` 0；字段、层级、关系审计 0；`pre_commit_check` 0。

## v8.8 28 组 polity 待提升处理（2026-11-27）

- **口径**：占位 polity 卡按原文改为具体历史政体名，不机械改成国家名。
- **结果**：30 张改名、13 张合并（含错类卡回并 place）；KU 10,470→10,457。
- **覆盖**：清帝国、英属印度、奥斯曼帝国、德意志帝国、日本帝国、大英帝国、英属香港、加拿大自治领等。
- **审计**：place/polity 同名组 44→16；`duplicate_titles` 0；`cross_type_same_name` 122。
- **工具**：`05-scripts/promote_polity_cards.py`。
- **报告**：`04-processing/reports/polity-promotion-2026-11-27.md`。

## v8.9 6 组 place/polity 人工裁决（2026-11-27）

- **南肯辛顿**：polity 卡为 institution/term 混写，合并回 place。
- **开普敦/开普殖民地、斋浦尔/斋浦尔土邦、波斯/波斯恺加王朝、瓜廖尔/瓜廖尔土邦、越南/法属印度支那**：城市或地理卡与具体政体卡分离。
- **结果**：KU 10,457→10,456；place/polity 同名组 16→10；已修正 6、剩余 4 组 place 重复。
- **验证**：`duplicate_titles` 0；字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/polity-promotion-2026-11-27.md`。

## v9.0 同名 place 去重（2026-11-27）

- **范围**：151 组同名 place，合并 373 张重复卡。
- **方法**：优先保留非占位、sources+relations 更多的 place；吸收来源/关系/别名；引用重定向后删除重复文件。
- **收尾**：南非、塞尔维亚、捷克、意大利 4 组 place/polity 修正；place/polity 同名组全部已修正。
- **结果**：KU 10,456→10,081；place 卡 1,015→642；`duplicate_titles` 0；`cross_type_same_name` 122。
- **验证**：字段/层级/关系审计 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/place-dedup-2026-11-27.md`。

## v9.1 关系 Batch R4：D8 扩展关系（2026-11-28）

- **范围**：D8 现存 3,435 个 KU；R3 之后仍有 3,000+ 空关系。
- **新增规则**：任教/任职、受 X 影响、影响 X、出版社、举行地、属于运动、位于。
- **结果**：40 候选、10 批准、19 条边；`published_by` 6、`influenced_by` 2、`influenced` 1、`associated_institution` 1。
- **库状态**：relation-index 18,934→18,953；explicit 1,814→1,833；孤立 1,738→1,735。
- **验证**：关系一致 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/relation-batch-04.md`。

## v9.2 关系 Batch R5：来源段落补证（2026-11-28）

- **方法**：按 KU 来源行号读取原文段落，用带捕获组的明确句式提取关系；目标名必须在捕获片段内。
- **复核**：174 候选 → 38 通过、136 拒绝；写回 75 条边（38 对 + 37 inverse）。
- **类型**：`located_at` 13、`occurred_at` 12、`published_by` 9、`instantiates` 3、`associated_institution` 1。
- **库状态**：relation-index 18,953→19,028；explicit 1,833→1,908；孤立 1,735→1,723。
- **权威记录**：Wikidata API 连接超时，本轮未使用；仅用本地原文。
- **报告**：`04-processing/reports/relation-batch-05.md`。

## v9.3 两组疑似重复 KU 合并（2026-11-28）

- **munich-olympics** ← `2002-wang-shouzhi-history-of-modern-design-event-2564`（1972 慕尼黑奥运会）
- **utrecht** ← `utrecht-2`（乌特列支）
- **结果**：KU 10,081→10,079；引用重定向，重复关系去重。
- **验证**：字段/层级/关系审计 0；`pre_commit_check` 0；`audit_repo --strict` 0。

## v9.4 同类型同名 KU 去重（2026-11-28）

- **范围**：除 place 外的 17 类，322 组同名同类型。
- **合并**：432 张重复卡 + 1 组 `宣传` procedure→term。
- **结果**：KU 10,079→9,646；relation-index 19,022→18,251；孤立 1,723→1,675。
- **排除**：不同年份博览会、Part I/II、泛名《导言》《公报》等。
- **债务**：`title_format` 446→549（保留卡去占位后缺规范英文）。
- **验证**：`duplicate_titles` 0；字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/same-type-dedup-2026-11-28.md`。

## v9.5 新增文献分类：《外国设计艺术经典论著选读》（2026-11-29）

- **来源**：李砚祖编著《外国设计艺术经典论著选读》上、下册（清华大学出版社，2006）；registry 累计 47 条。
- **分类**：4 个 part 并行分类，跨 part 续篇合并；87 篇、3,649 条 17 类候选。
- **报告**：`04-processing/reports/08-外国设计艺术经典论著选读-十七类知识元分类.md`、`09-...跨篇索引.md`。
- **工具**：`05-scripts/merge_anthology_classification.py`。
- **验证**：89 个 section 篇 → 合并为 87 篇；6 列、来源 `正文 Lx-Ly`、行号均在对应 part 范围内；未写 KU。
- **未做**：未蒸馏、未外部核验、未提交 Git。

## v9.6 语义重复审计与清理（2026-11-29）

- **审计**：同类型同 `name_en` 90 组，真重复 58、假重复 32；跨类型同名 126 组。
- **合并**：66 组真重复（含补字段后发现的 DC-3、1920s、late 19th century）。
- **字段**：补 74 个 `name_en`（机型、事件届次、年代、文献 Part、作品名）。
- **结果**：KU 9,646→9,580；同类型同名组 0；`cross_type_same_name` 120→113；关系 18,251→18,122。
- **验证**：`duplicate_titles` 0；字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/semantic-duplicate-audit-2026-11-29.md`、`semantic-duplicate-cleanup-2026-11-29.md`。

## v9.7 跨类型模糊边界审计（2026-11-29）

- **范围**：9,580 个 KU；按标题/英文名跨类型归组，得到 20 组高信号边界组。
- **类型分布**：movement/term 7、publication/term 4、procedure/term 3、institution/publication 2、genre/term 1、movement/publication 1、period/term 1、多类型 1。
- **建议**：7 组 `merge_to_movement`、3 组 procedure/term 待裁决、10 组补 `disambiguation`。
- **现状**：20 组全部缺 `disambiguation`。
- **报告**：`04-processing/reports/fuzzy-boundary-audit-2026-11-29.md`。

## v9.8 模糊边界清理：留大类、归位小类（2026-11-29）

- **合并**：13 组同指 term 并入主类（movement 8、procedure 3、genre 1、period 1）；`sub_type` 追加 `+concept`。
- **消歧**：8 组出版物 vs 概念/机构保留双卡，补 `disambiguation`。
- **结果**：KU 9,580→9,567；模糊边界组 20→8（全部已消歧）；缺 disambiguation 0；`cross_type_same_name` 113→103；关系 18,122→18,095。
- **验证**：字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/fuzzy-boundary-cleanup-2026-11-29.md`。

## v9.9 全部模糊边界检查（2026-11-29）

- **范围**：按标题与 `name_en` 并集归组，跨类型同名/近义 **100 组**。
- **合并**：15 组同指 term 继续并入主类（procedure 7、period 2、movement 6），`sub_type` 追加 `+concept`。
- **消歧**：135 张卡补 `disambiguation`；100 组全部已有消歧。
- **结果**：KU 9,567→9,552；`cross_type_same_name` 103→89；关系 18,095→18,062；缺 disambiguation 0。
- **报告**：`04-processing/reports/fuzzy-boundary-full-audit-2026-11-29.md`。

## v10.0 知识蒸馏 Batch D9：外国设计艺术经典论著选读（2026-11-29）

- **来源**：李砚祖《外国设计艺术经典论著选读》上、下册（2006）；分类 87 篇、3,649 条候选。
- **写回**：3,055 去重 KU、2,329 新建、725 合并； KU 9,552→11,696。
- **清理**：写回后合并 185 组（同类型 97、跨类型 33、剩余映射 16、语义真重复 39）。
- **关系**：relation-index 18,062→21,584（主要为新增卡 member_of）。
- **验证**：2/2 处理包 valid；字段/层级/关系审计 0；`duplicate_titles` 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/distill-batch-09.md`。

## v10.1 关系 Batch R6：D9 新增 KU 关系（2026-11-29）

- **范围**：D9《外国设计艺术经典论著选读》新增 KU。
- **候选/复核**：141 候选，102 通过、39 拒绝；写回 204 条边（102 对 + inverse）。
- **类型**：authored_by 79、created_by 13、influenced 4、introduced_by 4、published_by 1、occurred_at 1。
- **库状态**：relation-index 21,584→21,788；explicit 1,905→2,109；孤立 2,084→1,994。
- **验证**：关系一致 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/relation-batch-06.md`。

## v10.2 关系 Batch R7：D9 来源段落补关系（2026-11-29）

- **方法**：同 R5，读取 KU 来源行号段落，捕获明确句式。
- **结果**：21 候选、3 通过、18 拒绝；写回 6 条边（3 对 + inverse）。
- **通过**：木户崎住宅→东京世田谷、美国国家美术馆东馆→华盛顿、阿莱西公司→马焦雷湖（均 `located_at`）。
- **库状态**：relation-index 21,788→21,794；explicit 2,109→2,115；孤立 1,994→1,992。
- **验证**：关系一致 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/relation-batch-07.md`。

## v10.3 剩余重复清理（2026-11-30）

- **同类型**：12 组同 `name_en` → 10 组合并、10 张补 `name_en`；同类型同名组 **0**。
- **跨类型**：183 张卡补 `disambiguation`；166 组全部有消歧，不再合并。
- **结果**：KU 11,696→11,686；关系 21,794→21,780；孤立 1,992→1,989。
- **验证**：`duplicate_titles` 0；字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/remaining-duplicates-cleanup-2026-11-29.md`。

## v10.4 剩余孤立单元处理（2026-11-30）

- **根因**：`build_relation_index.py` 的 `allowed_hierarchy_roles` 漏了 `key_publication`、`key_work`、`civilization_context`，导致 1,164 publication + 824 work 没有生成 `member_of`。
- **修复**：补齐角色并重建索引；另从描述/来源复核 19 条语义边（38 条含 inverse）。
- **结果**：孤立单元 1,989→**0**；relation-index 21,818→26,558；inferred 19,665→24,405；explicit 2,153 不变。
- **验证**：孤立 0；关系一致 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/isolated-units-cleanup-2026-11-30.md`。

## v10.5 模糊边界第二轮处理（2026-11-30）

- **合并**：44 组同指概念并入主类（procedure/term 15、movement/term 20、device/work 7、period/term 1、genre/term 1、institution/movement 1）。
- **字段**：`sub_type` 追加原小类，补 `disambiguation`；不同对象保留区分。
- **结果**：KU 11,686→11,642；`cross_type_same_name` 166→124；缺消歧 0；关系 26,558→26,462；孤立 0。
- **验证**：`duplicate_titles` 0；字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/fuzzy-boundary-cleanup-2026-11-30.md`。

## v10.6 新增六篇设计史文献分类（2026-11-30）

- **来源**：6 篇台湾设计史/设计研究文献（2019 包豪斯视觉、2021 包豪斯工艺、1997 设计史再思考、2020 Open Arts Journal Issue 9、2006 设计风格成因、2016 设计文化）；registry 累计 53 条。
- **分类**：6 篇并行分类，每篇 17 类；合计 **1,526 条候选**。
- **工具**：`05-scripts/merge_new_papers_classification.py`。
- **验证**：6/6 section 6 列、来源 `正文 Lx-Ly` 且落在源文件行内；同篇零重复；未写 KU。
- **报告**：`04-processing/reports/10-六篇设计史文献-十七类知识元分类.md`、`11-六篇设计史文献-跨篇索引.md`。

## v10.7 知识蒸馏 Batch D10：六篇台湾设计史文献（2026-11-30）

- **来源**：6 篇台湾设计史/设计研究文献；分类 1,526 条候选。
- **写回**：1,185 新建、339 合并；KU 11,642→12,820。
- **清理**：写回后合并 7 组、补 6 个 name_en、补 51 张 disambiguation；`duplicate_titles` 0。
- **关系**：relation-index 26,462→28,842（主要为新增卡 member_of）；孤立 0。
- **验证**：6/6 处理包 valid；字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/distill-batch-10.md`。

## v10.8 关系 Batch R8：D10 新增 KU（2026-11-30）

- **候选**：描述 47 + 来源段落 12 = 59。
- **复核**：42 通过、17 拒绝；写回 84 条边（42 对 + inverse）。
- **类型**：authored_by 26、created_by 9、introduced_by 5、published_by 2。
- **库状态**：relation-index 28,842→28,926；explicit 2,153→2,237；孤立 0。
- **验证**：关系一致 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/relation-batch-08.md`。

## v10.9 外部权威关系补证 A1（2026-11-30）

- **Wikidata**：API 恢复；扫描 D10 100 个 person/institution/publication/work，P108/P69/P50/P170/P276/P361/P155/P156 → 3 条 `associated_institution`。
- **LCNAF**：suggest2/MADS 可用；扫描 30 个机构，`associatedLocale`/`hasEarlierEstablishedForm` 可用关系 0 条。
- **库状态**：relation-index 28,926→28,929；explicit 2,237→2,240；孤立 0。
- **验证**：关系一致 0；`pre_commit_check` 0。
- **限制**：D10 人物多为台湾/中文语境，Wikidata 条目或目标 KU 映射不足；300 人批量因串行过慢中止。
- **报告**：`04-processing/reports/authority-batch-01.md`。

## v11.0 剩余重复清理第二轮（2026-11-30）

- **台湾 place**：合并 3 张新书 place 卡到 `taiwan`。
- **台湾 polity**：占位卡改为“日据台湾（Taiwan under Japanese rule）”，并合并到既有 `ch36-polity-605`。
- **结果**：KU 12,820→12,816；`duplicate_titles` 0；同类型同名 0；place/polity 同名 10→9（全部已修正）；关系 28,929→28,921；孤立 0。
- **验证**：字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/remaining-duplicates-cleanup-2026-11-30.md`。

## v11.1 新增四篇包豪斯相关文献分类（2026-12-03）

- **来源**：2025 李捷〈郑可与包豪斯艺术在中国早期的传播〉、1919 包豪斯宣言英译本、1938 MoMA《Bauhaus 1919–1928》、祝帅《中国设计研究百年》第五章；registry 累计 57 条。
- **分类**：4 篇并行分类，合计 **1,234 条候选**。
- **工具**：`05-scripts/merge_new_papers_02.py`。
- **验证**：4/4 section 6 列、来源 `正文 Lx-Ly` 且落在源文件行内；未写 KU。
- **报告**：`04-processing/reports/12-四篇包豪斯相关新文献-十七类知识元分类.md`、`13-...跨篇索引.md`。

## v11.2 四篇包豪斯文献重复候选审计（2026-12-03）

- **候选**：1,234 行 → 去重 1,199 个候选。
- **已有 KU 可合并**：156。
- **跨篇重复**：17；其余 1,026 为真正新增。
- **处置**：只读清单，未删除报告行、未删除 KU。
- **报告**：`04-processing/reports/14-四篇包豪斯文献-重复候选清单.md`。

## v11.3 知识蒸馏 Batch D11：四篇包豪斯相关文献（2026-12-03）

- **来源**：郑可、包豪斯宣言、MoMA 1938 图录、祝帅第五章；分类 1,234 行。
- **写回**：1,219 去重候选、1,051 新建、168 合并；KU 12,816→13,847。
- **按清单合并**：156 个命中已有 KU、17 组跨篇重复合并。
- **清理**：写回后合并 20 组、补 10 个 name_en；`duplicate_titles` 0。
- **关系**：relation-index 28,921→30,988；孤立 0。
- **验证**：4/4 处理包 valid；字段/层级/关系审计 0；`pre_commit_check` 0。
- **报告**：`04-processing/reports/distill-batch-11.md`。

## v11.4 关系 Batch R10：D11 新增 KU（2026-12-03）

- **候选**：描述 33 + 来源 8 = 41。
- **复核**：27 通过、14 拒绝；写回 51 条边（26 对 + 25 inverse，1 条重复去重）。
- **类型**：authored_by 15、created_by 6、published_by 4、associated_institution 1、located_at 1。
- **库状态**：relation-index 30,988→31,039；explicit 2,240→2,291；孤立 0。
- **验证**：关系一致 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/relation-batch-10.md`。

## v11.5 跨类型同名与标题格式债务处理（2026-12-03）

- **跨类型**：合并 17 组同指概念到主类；补 49 张 `disambiguation`；缺消歧 40→0；组数 179→162。
- **标题格式**：机械修正 82 个“含中英文但不符合中文（English）”标题；633→550。
- **库状态**：KU 13,847→13,830；关系 31,039→31,004；孤立 0。
- **验证**：字段/层级/关系审计 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **剩余**：550 条纯英文/型号/泛称标题，需人工译名。
- **报告**：`04-processing/reports/remaining-debts-2026-12-03.md`。

## v11.6 全库边界模糊/含义重复复审（2026-12-03）

- **新增审计**：`05-scripts/audit_near_duplicates.py`，比较 title/name_en/aliases、中文包含与英文近似。
- **候选**：243 对；同类型 27、跨类型 216；fuzzy 17 组并入。
- **判定**：32 合并、26 组消歧、185 保留；追加合并 1 组西德 place。
- **结果**：KU 13,830→13,797；`duplicate_titles` 0；同类型同名 0；缺消歧 0。
- **修正**：5 张卡错误消歧指向（harvard、west/east germany）。
- **关系**：31,004→30,937；孤立 0。
- **验证**：字段/层级/关系审计 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/full-duplicate-review-2026-12-03.md`。

## v11.7 全库关系网复审（2026-12-05）

- **新增审计**：`05-scripts/audit_relation_semantics.py`（重复三元组/同对多类型/端点类型/证据/枢纽）。
- **结构修复**：重复边 48→0；同向 inverse 12→0；总边 30,937→30,877。
- **索引生成器**：`build_relation_index.py` 输出前按 `(source,target,type)` 去重。
- **剩余**：端点类型不匹配 152 条、explicit 缺 evidence_ref 1,338 条、高度 >50 节点 13 个。
- **验证**：broken/invalid/missing inverse/weak 0；孤立 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/relation-network-review-2026-12-05.md`。

## v11.8 关系覆盖率与遗漏知识元串联（2026-12-05）

- **覆盖率审计**：`05-scripts/audit_relation_coverage.py`；语义孤岛 12,400/13,797。
- **全库扫描**：`plan_new_unit_relations.py --all`、`plan_source_relations.py --all`，候选 383。
- **复核**：29 通过、354 拒绝；新增 58 条边（29 对 + inverse）。
- **结果**：语义边 2,819→2,877；语义孤岛 12,400→12,371。
- **验证**：关系总边 30,935；重复 0；同向 inverse 0；孤立 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/relation-coverage-2026-12-05.md`。

## v11.9 来源逐段关系抽取 + 权威补全（2026-12-06）

- **窗口**：Top 8 来源，306 段。
- **文本抽取**：68 通过、61 对、106 边；类型 authored_by 22、located_at 16、associated_institution 16、created_by 12。
- **权威**：Wikidata 扫描 100、命中 8（Alfred H. Barr → MoMA/Harvard/Princeton）；LCNAF 100、命中 0。
- **覆盖率**：语义边 2,819→2,987；语义孤岛 12,400→12,265；总边 31,045。
- **验证**：重复三元组 0；同向 inverse 0；孤立 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/source-relation-extraction-2026-12-06.md`。

## v11.10 来源逐段抽取扩批（2026-12-06）

- **覆盖**：累计 52 个来源有可抽取窗口；9 个来源无“同段两个可识别 KU”。
- **通过**：本轮追加 176 条，累计 244 条。
- **类型**：authored_by 82、associated_institution 74、located_at 35、created_by 27、influenced 21、occurred_at 4、published_by 1。
- **覆盖率**：语义边 2,987→3,226；语义孤岛 12,265→12,085；总边 31,284。
- **验证**：重复三元组 0；同向 inverse 0；孤立 0；`pre_commit_check` 0；`audit_repo --strict` 0。
- **报告**：`04-processing/reports/source-relation-extraction-2026-12-06.md`。
