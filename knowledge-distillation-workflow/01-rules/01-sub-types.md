# 受控子类（sub_type）

> 权威词表见 [`../01-domain/taxonomy-registry.md`](../01-domain/taxonomy-registry.md) v7.0 §2.1–§2.17。未列出的值一律非法；新增先入候选池，见 [`01-evolution.md`](01-evolution.md)。

| type | canonical sub_type |
|---|---|
| `person` | designer、architect、artist、inventor、entrepreneur、politician、official、theorist、critic、educator、craftsman、other |
| `institution` | company、school、university、association、party、museum、publisher、government_body、research_body、armed_forces、guild、union、workshop_studio、media_outlet、foundation、international_body、other |
| `place` | region、country、city、site、river、island、mountain、district、settlement、other |
| `polity` | city_state、kingdom、empire、republic、nation_state、colonial_territory、occupied_territory、puppet_state、federation、dominion、other |
| `work` | architecture、building_complex、interior、furniture、product、product_line、appliance、graphic、book_cover、periodical_issue、poster、typography、typeface、packaging、textile、fashion、jewelry、ceramic、glass、metalwork、vessel、monument、image、exhibition_design、model、instrument、film、other |
| `publication` | monograph、article、journal、periodical、newspaper、manifesto、catalogue、textbook、technical_manual、legal_text、treaty、constitution、standard、inscription、religious_text、reference_work、exhibition_catalogue、trade_catalogue、report、plan、pamphlet、other |
| `term` | concept、ideology、principle、material、ethnic_group、role、species、script、vessel_type、dynasty、technology、policy、unit、profession、other |
| `procedure` | craft、manufacturing、construction、printing、design_process、agricultural、administrative、military、production_system、graphic_technique、management_method、design_method、other |
| `event` | war、battle、revolution、uprising、coup、exhibition、conference、treaty_signing、founding、dissolution、crisis、strike、campaign、discovery、publication_event、other |
| `carrier` | tablet、scroll、oracle_bone、inscription_stone、manuscript、book、other |
| `device` | tool、machine、instrument、vehicle、weapon、other |
| `period` | era、age、dynasty_period、interwar、postwar、other |
| `movement` | design_movement、style、school_of_thought、ideology、avant_garde、other |
| `genre` | monograph、periodical、newspaper、manifesto、catalogue、textbook、report、other |
| `symbol` | logo、emblem、brand、mascot、flag、other |
| `series` | exhibition_series、publication_series、event_series、lecture_series、other |
| `infrastructure` | transport、utility、communication、urban、industrial、other |

## 规则

1. 子类决定字段模板；没有合适子类时用 `other`，并在工作包标“待登记”。
2. 不因单个案例新增子类；同类候选 ≥5 个或跨 3 个来源再评估。
3. `work` 不再收 `tool/machine/vehicle/aircraft/ship/weapon/carrier/infrastructure/logo`；这些已提升为 `device/carrier/infrastructure/symbol`。
4. `term` 不再收 `period/movement_style/design_movement/style/school_of_thought/symbol_type/brand/series/genre`；这些已提升为独立 type。
