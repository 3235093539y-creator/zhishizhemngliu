# 章节 YAML 数据文件规范（build_chapters_batch.py 消费）

每个章节一个文件：`06-runtime/automation/data/chapters/<doc_id>.yaml`。
`meta` 块已预生成，**不要改**。你只填 `blocks`、`semantic_units`、`kus` 三个列表，
以及可选的 meta 附加字段 `translation_issues` / `debt` / `acceptance_note`（字符串列表/字符串）。

## meta（预填，勿动；可选追加三项）

```yaml
meta:
  doc_id: 2020-margolin-whd1-ch08-industrial-revolution   # 勿动
  volume: 1                # 勿动
  chapter_no: 8            # 勿动
  chapter_zh: 第8章 欧洲与美国的工业革命   # 勿动
  pkg_file: ch08-industrial-revolution.md   # 勿动，02-sources/<doc_id>/ 下的文件名
  file_prefix: ch08        # 勿动，block/su id 前缀
  translation_issues:      # 可选：中译疑误、同物异译、纪年矛盾（译本批评素材）
    - "……"
  debt:                    # 可选：本章研究债务
    - "……"
  acceptance_note: "……"  # 可选：复读验收说明（一句话）
```

## blocks（必填）：全文分块，行号覆盖 100%

```yaml
blocks:
  - [1, "章题与引言"]        # [起始行, 块标签]；块结束行由下一块起始行推断
  - [45, "第二节：……"]
  - [null, "参考文献"]       # 最后一块用 null 表示到文件末尾
```

- 按原文小节标题/语义段落切分，每章 8–30 块；第一块必须从第 1 行开始。
- 行号以 `02-sources/<doc_id>/<pkg_file>` 为准（用 Read 工具读该文件，看行号）。

## semantic_units（必填）：语义单元压缩叙述

```yaml
semantic_units:
  - id: su-1
    blocks: [ch08-b01, ch08-b02]   # 块 id = <file_prefix>-bNN（两位序号，按 blocks 顺序编号）
    summary: "一整段话压缩叙述该块组的事实与判断（不写修辞）。"
    uncertainty: ""                 # 有疑义就写，没有留空
```

- 每章 5–15 个；summary 必须覆盖块组内的主要史实（谁、何时、何地、做了什么、结果）。

## kus（必填）：知识元，每章 12–30 个

```yaml
kus:
  - t: person                      # person|institution|place|polity|work|publication|term|procedure|event
    slug: henry-ford               # 小写 ascii 连字符；全球唯一（先查登记表！）
    title: 亨利·福特（Henry Ford）  # 格式：中文名（原文名）
    en: Henry Ford                 # 原文名；中国本土对象加 native: true 且 en 可留空
    native: false                  # 可选；中国/中文原生对象设 true
    sub: entrepreneur              # canonical sub_type，见 01-domain/taxonomy-registry.md v5.0 词表
    desc: 2–5 句实体描述（生卒、身份、本章所述事迹）。只写本章文本支持的事实。
    core:                          # 2–6 个键值对
      - [dates, "1863—1947"]
      - [works, T型车、流水线]
    tags: [流水线, 汽车工业]
    src: [[12, 30], [88, 95]]      # [起始行, 结束行]，必须真实
    dim: C                         # A|B|C|D|E（见下）
    theme: C.1                     # A.1|B.1|C.1|D.1|E.1
    role: key_person               # 自由 snake_case：key_person/evidence_event/historical_context/key_institution/evidence_work/key_term/regional_overview…
    topics:
      - [industrial-production-and-craft, key_person]   # [topic slug, role]
    rel:                           # 关系，目标用 slug 或 persons/x.md 全路径
      - [ford-motor-company, associated_institution, "福特汽车公司创始人"]
      - [assembly-line, popularized_by, "……"]           # 注意方向：本 KU 是主语
      - [mass-production, instantiates, "T型车流水线是批量生产的典型实现"]
    su: [su-2, su-3]               # 所属语义单元
    uncertainty: "……"              # 可选
```

### 既有对象合并（重要）

先查 `06-runtime/automation/data/existing-ku-registry.json`（257 条：path/type/title/name_en）。
- 本章讨论的实体**已在登记表中** → 仍写一条 ku，`slug` 用登记表 path 的文件名（去 .md），
  字段只需 `t/slug/title/en/src/rel/topics/dim/theme/role`（desc/core 会被忽略），
  构建器自动合并：追加来源、关系、层级归位（其中 123 条边界例举 KU 正缺层级与关系，务必补）。
- 不在登记表中 → 全字段新建。
- 同一现实对象多章出现：各章各写一条同 slug 记录，构建器自动合并。

### 关系纪律

- 只允许受控词表（节选常用）：associated_person / associated_institution / associated_work /
  member_of / creator_of(created_by) / author_of(authored_by) / introduced_by / popularized_by /
  influenced_by(influenced) / derived_from(source_of) / predecessor_of(successor_of) /
  overlaps_with / located_at / occurred_at / host_of(hosted_by) / published_by(publisher_of) /
  instantiates(exemplified_by) / has_subject(subject_of) / part_of / contains / same_as /
  capital_of / ruled_by / commissioned_by / cites(cited_by) / translation_of / variant_of /
  uses_procedure(procedure_used_by)。
- **方向**：rel 写在本 KU 上，本 KU 是主语：`[target, rtype, note]` = 本KU —rtype→ target。
- 目标必须可解析：登记表中存在的 slug，或本章 YAML 内新建的 slug。跨章引用只许用登记表 slug。
- 悬空目标会被构建器丢弃并记为债务——宁可少写，不许瞎指。
- 每个新 KU 至少 1 条关系（连向本章其他 KU 或登记表枢纽）；优先接既有枢纽：
  modernism、bauhaus、deutscher-werkbund、worlds-fair、art-nouveau、mass-production、
  streamlined-design、colonialism、first-world-war、second-world-war 等（以登记表为准）。

### 维度/主题/Topic 选择

| dim | theme | topic slug | 适用 |
|---|---|---|---|
| A | A.1 | design-history-institutionalization | 设计史书写、学科建制、博物馆史 |
| A | A.1 | chinese-reception-of-global-design-history | 中国接受史（少用于正文章节） |
| B | B.1 | design-definition-boundary | 设计概念、本体论争、风格/主义理论 |
| C | C.1 | industrial-production-and-craft | 生产、工艺、技术、材料、工业化（新设） |
| D | D.1 | print-and-exhibition-culture | 展览、出版、平面、广告、画报、消费 |
| E | E.1 | design-under-political-economy | 政体、战争、殖民、计划经济、国策 |

### 状态诚实铁律

confidence=medium / consensus=tentative / evidence_status=source_backed（构建器强制）。
desc 只写本章文本支持的内容；正文未给的生卒年宁可写“本章未给出（待核）”，不外部编造。
中译疑误记 meta.translation_issues，不要写进 KU 正文当事实。
