# 关系网语义审计（2026-12-05）

> 只读审计；不改关系。

## 摘要

- 总边：31284；explicit：2687
- 重复三元组：0
- 同对多关系：176（其中同向 inverse：0）
- 端点类型不匹配：157
- explicit 缺 evidence_ref/claim_id：1338
- 高度 >50 节点：14

## 重复三元组

| source | target | relation | count |
|---|---|---|---:|

## 同对多关系（前 100）

| source | target | types | same-direction inverse |
|---|---|---|---|
| persons/a-w-n-pugin.md | works/houses-of-parliament.md | associated_work/creator_of | 否 |
| persons/a-w-n-pugin.md | publications/journal-of-design-and-manufactures.md | associated_work/subject_of | 否 |
| persons/chiang-kai-shek.md | terms/new-life-movement.md | introducer_of/source_of | 否 |
| persons/christian-jurgensen-thomsen.md | terms/three-age-system.md | creator_of/introducer_of | 否 |
| persons/christopher-stringer.md | terms/out-of-africa-theory.md | creator_of/introducer_of | 否 |
| persons/feng-zikai.md | persons/qian-juntao.md | associated_person/influenced | 否 |
| persons/frederick-winslow-taylor.md | procedures/scientific-management.md | creator_of/introducer_of | 否 |
| persons/gottfried-semper.md | persons/henry-cole.md | associated_person/influenced | 否 |
| persons/henry-cole.md | institutions/kensington-museum.md | associated_institution/creator_of | 否 |
| persons/henry-cole.md | persons/gottfried-semper.md | associated_person/influenced_by | 否 |
| persons/jan-tschichold.md | terms/new-typography.md | creator_of/popularizer_of | 否 |
| persons/jan-tschichold.md | publications/die-neue-typographie.md | author_of/text_author_of | 否 |
| persons/johannes-gutenberg.md | procedures/letterpress-printing.md | creator_of/popularizer_of | 否 |
| persons/john-ruskin.md | movements/arts-and-crafts-movement.md | associated_person/influenced | 否 |
| persons/king-vajiravudh.md | polities/siam.md | associated_institution/ruler_of | 否 |
| persons/kwan-wai-nung.md | persons/aw-boon-haw.md | associated_person/commissioner_of | 否 |
| persons/mehmed-ii.md | works/topkapi-palace.md | commissioner_of/creator_of | 否 |
| persons/mehmed-ii.md | polities/ottoman-empire.md | associated_institution/ruler_of | 否 |
| persons/muhammad.md | publications/koran.md | introducer_of/text_author_of | 否 |
| persons/wang-shuliang.md | publications/world-history-of-design.md | author_of/contributor_to | 否 |
| persons/william-morris.md | institutions/kelmscott-press.md | creator_of/operates | 否 |
| persons/william-morris.md | movements/arts-and-crafts-movement.md | associated_person/member_of | 否 |
| persons/zhou-muqiao.md | terms/yuefenpai.md | associated_work/popularizer_of | 否 |
| institutions/artek.md | persons/alvar-aalto.md | associated_person/created_by | 否 |
| institutions/artek.md | persons/aino-aalto.md | associated_person/created_by | 否 |
| institutions/australian-made-preference-league.md | places/australia.md | located_at/member_of | 否 |
| institutions/australian-national-travel-association.md | publications/walkabout.md | creator_of/publisher_of | 否 |
| institutions/bezalel-school-of-arts-and-crafts.md | places/palestine.md | located_at/member_of | 否 |
| institutions/british-east-india-company.md | places/india.md | associated_institution/influenced/located_at | 否 |
| institutions/canadian-handicrafts-guild.md | movements/arts-and-crafts-movement.md | influenced_by/instantiates | 否 |
| institutions/canadian-pacific-railway.md | places/canada.md | located_at/member_of | 否 |
| institutions/chinese-manufacturers-association.md | places/hong-kong.md | hosted_by/located_at | 否 |
| institutions/citroen.md | persons/andre-citroen.md | associated_person/created_by | 否 |
| institutions/corporacion-de-fomento-de-la-produccion.md | places/chile.md | located_at/member_of | 否 |
| institutions/council-for-art-and-industry.md | persons/frank-pick.md | associated_person/contains | 否 |
| institutions/council-for-art-and-industry.md | publications/gorell-report.md | derived_from/influenced_by | 否 |
| institutions/design-and-industries-association.md | persons/frank-pick.md | associated_person/contains | 否 |
| institutions/deutscher-werkbund.md | persons/walter-gropius.md | associated_person/contains | 否 |
| institutions/deutscher-werkbund.md | persons/hermann-muthesius.md | associated_person/contains | 否 |
| institutions/deutscher-werkbund.md | persons/peter-behrens.md | associated_person/contains | 否 |
| institutions/escuela-de-artes-aplicadas-universidad-de-chile.md | persons/carlos-isamitt.md | associated_person/created_by | 否 |
| institutions/escuela-de-artes-plasticas-y-aplicadas-de-caracas.md | places/venezuela.md | located_at/member_of | 否 |
| institutions/grupo-austral.md | places/argentina.md | located_at/member_of | 否 |
| institutions/isad-la-cambre.md | persons/henry-van-de-velde.md | associated_person/created_by | 否 |
| institutions/isokon.md | persons/wells-coates.md | associated_person/created_by | 否 |
| institutions/kelmscott-press.md | persons/william-morris.md | created_by/operated_by | 否 |
| institutions/kelmscott-press.md | publications/kelmscott-chaucer.md | contains/publisher_of | 否 |
| institutions/kuomintang.md | persons/sun-yat-sen.md | associated_person/contains | 否 |
| institutions/kuomintang.md | persons/chiang-kai-shek.md | associated_person/contains | 否 |
| institutions/misr-bank.md | places/egypt.md | located_at/member_of | 否 |
| institutions/misr-egyptian-airlines.md | places/egypt.md | located_at/member_of | 否 |
| institutions/monotype-corporation.md | works/times-new-roman.md | associated_work/publisher_of | 否 |
| institutions/railways-studios.md | places/new-zealand.md | located_at/member_of | 否 |
| institutions/smith-and-julius-studios.md | persons/sydney-ure-smith.md | associated_person/created_by | 否 |
| institutions/sociedad-de-fomento-fabril.md | places/chile.md | located_at/member_of | 否 |
| institutions/sumerbank.md | places/turkey.md | located_at/member_of | 否 |
| institutions/svenska-slojdforeningen.md | persons/gregor-paulsson.md | associated_person/contains | 否 |
| institutions/union-des-artistes-modernes.md | persons/eileen-gray.md | associated_person/contains | 否 |
| places/argentina.md | institutions/grupo-austral.md | contains/location_of | 否 |
| places/argentina.md | events/1929-great-depression.md | influenced_by/scene_of | 否 |
| places/australia.md | institutions/australian-made-preference-league.md | contains/location_of | 否 |
| places/canada.md | institutions/canadian-pacific-railway.md | contains/location_of | 否 |
| places/canada.md | events/1929-great-depression.md | influenced_by/scene_of | 否 |
| places/chile.md | institutions/sociedad-de-fomento-fabril.md | contains/location_of | 否 |
| places/chile.md | institutions/corporacion-de-fomento-de-la-produccion.md | contains/location_of | 否 |
| places/china.md | places/jingdezhen.md | contains/location_of | 否 |
| places/china.md | works/qin-terracotta-army.md | associated_work/location_of | 否 |
| places/colombia.md | events/colombian-centenary-exhibition-1910.md | host_of/scene_of | 否 |
| places/colombia.md | persons/rafael-reyes-prieto.md | associated_person/ruled_by | 否 |
| places/egypt.md | terms/hieroglyphs.md | host_of/location_of | 否 |
| places/egypt.md | institutions/misr-bank.md | contains/location_of | 否 |
| places/egypt.md | publications/al-hilal.md | contains/location_of | 否 |
| places/egypt.md | institutions/misr-egyptian-airlines.md | contains/location_of | 否 |
| places/hong-kong.md | institutions/chinese-manufacturers-association.md | host_of/location_of | 否 |
| places/india.md | terms/damascus-steel.md | location_of/source_of | 否 |
| places/india.md | terms/brahmi-script.md | associated_work/location_of | 否 |
| places/india.md | works/taj-mahal.md | associated_work/location_of | 否 |
| places/india.md | institutions/british-east-india-company.md | influenced_by/location_of | 否 |
| places/india.md | polities/british-india.md | location_of/ruled_by | 否 |
| places/iran.md | publications/iran-e-emruz.md | contains/location_of | 否 |
| places/japan.md | publications/tale-of-genji.md | associated_work/location_of | 否 |
| places/japan.md | terms/ukiyo-e.md | associated_work/location_of | 否 |
| places/jingdezhen.md | places/china.md | located_at/member_of | 否 |
| places/jingdezhen.md | terms/blue-and-white-porcelain.md | associated_work/location_of | 否 |
| places/mesopotamia.md | terms/ubaid-period.md | host_of/location_of | 否 |
| places/new-zealand.md | institutions/railways-studios.md | contains/location_of | 否 |
| places/nigeria.md | works/igbo-ukwu-bronze-vessel.md | associated_work/location_of | 否 |
| places/olduvai-gorge.md | persons/louis-leakey.md | associated_person/location_of | 否 |
| places/olduvai-gorge.md | terms/oldowan.md | associated_work/location_of | 否 |
| places/palestine.md | polities/ottoman-empire.md | member_of/part_of | 否 |
| places/palestine.md | institutions/bezalel-school-of-arts-and-crafts.md | contains/location_of | 否 |
| places/palestine.md | events/levant-fair.md | host_of/scene_of | 否 |
| places/pompeii.md | terms/roman-shop-sign.md | associated_work/location_of | 否 |
| places/syria.md | polities/ottoman-empire.md | member_of/part_of | 否 |
| places/turkey.md | institutions/sumerbank.md | contains/location_of | 否 |
| places/united-kingdom.md | periods/industrial-revolution.md | host_of/scene_of | 否 |
| places/venezuela.md | institutions/escuela-de-artes-plasticas-y-aplicadas-de-caracas.md | contains/location_of | 否 |
| polities/british-india.md | places/india.md | located_at/ruler_of | 否 |
| polities/estado-novo.md | persons/antonio-de-oliveira-salazar.md | associated_person/created_by | 否 |
| polities/ottoman-empire.md | works/topkapi-palace.md | associated_work/location_of | 否 |

## 端点类型不匹配（前 100）

| source | target | relation | 实际类型 | 期望 |
|---|---|---|---|---|
| persons/andre-charles-boulle.md | procedures/mass-production-2.md | influenced | person→procedure | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| persons/antonio-de-oliveira-salazar.md | polities/estado-novo.md | creator_of | person→polity | ['institution', 'person']→['device', 'genre', 'institution', 'movement', 'procedure', 'publication', 'series', 'term', 'work'] |
| persons/edoardo-persico.md | series/milan-triennale.md | associated_institution | person→serie | ['person']→['institution', 'polity'] |
| persons/el-lissitzky.md | events/levant-fair.md | influenced | person→event | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| persons/gio-ponti.md | series/milan-triennale.md | associated_institution | person→serie | ['person']→['institution', 'polity'] |
| persons/henry-van-de-velde.md | terms/arts-and-crafts-school.md | associated_institution | person→term | ['person']→['institution', 'polity'] |
| persons/john-ruskin.md | polities/ch13-polity-526.md | influenced | person→polity | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| persons/laszlo-moholy-nagy.md | places/australia.md | influenced | person→place | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| persons/li-yu.md | procedures/interior-design.md | influenced | person→procedure | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| persons/raja-ravi-varma.md | works/kali-cigarette-calendar-poster.md | influenced | person→work | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| persons/reyner-banham.md | periods/machine-age.md | author_of | person→period | ['person']→['publication'] |
| persons/wang-zhen.md | procedures/movable-type-printing.md | influenced | person→procedure | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| persons/william-morris.md | places/canada.md | influenced | person→place | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| institutions/aeg.md | institutions/deutscher-werkbund.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/bauhaus.md | institutions/deutscher-werkbund.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/british-east-india-company.md | places/india.md | associated_institution | institution→place | ['person']→['institution', 'polity'] |
| institutions/british-east-india-company.md | terms/colonialism.md | associated_institution | institution→term | ['person']→['institution', 'polity'] |
| institutions/burg-giebichenstein-halle.md | institutions/bauhaus.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/design-and-industries-association.md | publications/gorell-report.md | influenced | institution→publication | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| institutions/deutscher-werkbund.md | institutions/bauhaus.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/deutscher-werkbund.md | series/milan-triennale.md | associated_institution | institution→serie | ['person']→['institution', 'polity'] |
| institutions/kensington-museum.md | institutions/morris-marshall-faulkner-and-co.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/kpm.md | institutions/bauhaus.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/morris-marshall-faulkner-and-co.md | institutions/kensington-museum.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/orrefors.md | institutions/svenska-slojdforeningen.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/pre-raphaelite-brotherhood.md | institutions/morris-marshall-faulkner-and-co.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/society-of-industrial-artists.md | publications/gorell-report.md | influenced | institution→publication | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| institutions/thames-ironworks.md | institutions/w-g-armstrong-company.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| institutions/union-des-artistes-modernes.md | movements/modernism.md | associated_institution | institution→movement | ['person']→['institution', 'polity'] |
| institutions/w-g-armstrong-company.md | institutions/thames-ironworks.md | associated_institution | institution→institution | ['person']→['institution', 'polity'] |
| places/china.md | places/japan.md | influenced | place→place | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| places/japan.md | persons/e-w-godwin.md | influenced | place→person | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| places/japan.md | persons/walter-crane.md | influenced | place→person | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| polities/nazi-regime.md | institutions/bauhaus.md | influenced | polity→institution | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| polities/weimar-republic.md | institutions/bauhaus.md | associated_institution | polity→institution | ['person']→['institution', 'polity'] |
| works/barcelona-pavilion.md | institutions/gatepac.md | associated_institution | work→institution | ['person']→['institution', 'polity'] |
| works/bauhaus-dessau-building.md | institutions/bauhaus.md | associated_institution | work→institution | ['person']→['institution', 'polity'] |
| works/caslon-type.md | publications/bay-psalm-book.md | influenced | work→publication | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| works/frankfurt-kitchen.md | places/turkey.md | influenced | work→place | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| works/haus-am-horn.md | institutions/bauhaus.md | associated_institution | work→institution | ['person']→['institution', 'polity'] |
| works/kandem-lamp.md | institutions/bauhaus.md | associated_institution | work→institution | ['person']→['institution', 'polity'] |
| works/times-new-roman.md | institutions/monotype-corporation.md | published_by | work→institution | ['publication']→['institution', 'person'] |
| works/tres-riches-heures.md | institutions/kelmscott-press.md | influenced | work→institution | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| works/wassily-chair.md | institutions/thonet.md | associated_institution | work→institution | ['person']→['institution', 'polity'] |
| publications/bauhaus-manifest-1919.md | institutions/bauhaus.md | associated_institution | publication→institution | ['person']→['institution', 'polity'] |
| publications/gorell-report.md | institutions/council-for-art-and-industry.md | influenced | publication→institution | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| publications/hobby-horse.md | institutions/kelmscott-press.md | influenced | publication→institution | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| publications/kelmscott-chaucer.md | persons/william-morris.md | creator_of | publication→person | ['institution', 'person']→['device', 'genre', 'institution', 'movement', 'procedure', 'publication', 'series', 'term', 'work'] |
| publications/the-state-of-design-history.md | publications/design-issues.md | published_by | publication→publication | ['publication']→['institution', 'person'] |
| publications/unto-this-last.md | persons/mohandas-gandhi.md | influenced | publication→person | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| publications/ussr-in-construction.md | polities/soviet-union.md | publisher_of | publication→polity | ['institution', 'person']→['publication'] |
| terms/art-director.md | publications/illustrated-london-news.md | associated_institution | term→publication | ['person']→['institution', 'polity'] |
| terms/aurignacian.md | terms/homo-sapiens.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/colonialism.md | places/india.md | influenced | term→place | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| terms/colonialism.md | institutions/british-east-india-company.md | associated_institution | term→institution | ['person']→['institution', 'polity'] |
| terms/colonialism.md | polities/benin-kingdom.md | influenced | term→polity | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| terms/colonialism.md | places/united-states.md | influenced | term→place | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| terms/colonialism.md | events/swadeshi-movement.md | influenced | term→event | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| terms/colonialism.md | polities/british-india.md | associated_institution | term→polity | ['person']→['institution', 'polity'] |
| terms/cuneiform.md | terms/sumerians.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/cylinder-seal.md | terms/sumerians.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/ding-vessel.md | terms/shang-dynasty.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/folkhemmet.md | events/stockholm-exhibition-1930.md | influenced | term→event | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| terms/microlith.md | terms/homo-sapiens.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/national-products-movement.md | institutions/kuomintang.md | associated_institution | term→institution | ['person']→['institution', 'polity'] |
| terms/oracle-bone-script.md | terms/shang-dynasty.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/phoenician-alphabet.md | terms/phoenicians.md | created_by | term→term | ['device', 'genre', 'institution', 'movement', 'procedure', 'publication', 'series', 'term', 'work']→['institution', 'person'] |
| terms/phoenicians.md | terms/phoenician-alphabet.md | creator_of | term→term | ['institution', 'person']→['device', 'genre', 'institution', 'movement', 'procedure', 'publication', 'series', 'term', 'work'] |
| terms/phoenicians.md | terms/trireme.md | creator_of | term→term | ['institution', 'person']→['device', 'genre', 'institution', 'movement', 'procedure', 'publication', 'series', 'term', 'work'] |
| terms/roman-alphabet.md | terms/etruscans.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/shang-dynasty.md | procedures/bronze-piece-mold-casting.md | introducer_of | term→procedure | ['person']→['device', 'institution', 'procedure', 'publication', 'term'] |
| terms/socialist-realism.md | polities/soviet-union.md | associated_institution | term→polity | ['person']→['institution', 'polity'] |
| terms/sumerians.md | terms/cuneiform.md | creator_of | term→term | ['institution', 'person']→['device', 'genre', 'institution', 'movement', 'procedure', 'publication', 'series', 'term', 'work'] |
| terms/sumerians.md | terms/cylinder-seal.md | creator_of | term→term | ['institution', 'person']→['device', 'genre', 'institution', 'movement', 'procedure', 'publication', 'series', 'term', 'work'] |
| terms/trireme.md | terms/phoenicians.md | introduced_by | term→term | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| terms/ubaid-period.md | devices/potters-wheel.md | introducer_of | term→device | ['person']→['device', 'institution', 'procedure', 'publication', 'term'] |
| terms/ubaid-period.md | devices/plow.md | introducer_of | term→device | ['person']→['device', 'institution', 'procedure', 'publication', 'term'] |
| terms/zhou-dynasty.md | procedures/iron-smelting.md | introducer_of | term→procedure | ['person']→['device', 'institution', 'procedure', 'publication', 'term'] |
| procedures/intaglio-printing.md | places/germany.md | located_at | procedure→place | ['event', 'institution', 'person', 'place', 'polity', 'publication', 'term', 'work']→['place', 'polity'] |
| procedures/mass-production-2.md | events/exposition-internationale-arts-decoratifs-1925.md | associated_institution | procedure→event | ['person']→['institution', 'polity'] |
| procedures/mass-production-2.md | institutions/salon-des-arts-menagers.md | associated_institution | procedure→institution | ['person']→['institution', 'polity'] |
| procedures/mass-production-2.md | institutions/svenska-slojdforeningen.md | associated_institution | procedure→institution | ['person']→['institution', 'polity'] |
| procedures/mass-production-2.md | institutions/fiat.md | associated_institution | procedure→institution | ['person']→['institution', 'polity'] |
| procedures/rationalization-2.md | institutions/german-standards-committee.md | introduced_by | procedure→institution | ['device', 'institution', 'procedure', 'publication', 'term']→['person'] |
| procedures/woodblock-printing.md | places/japan.md | influenced | procedure→place | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| events/1851-crystal-palace-exhibition.md | works/crystal-palace.md | located_at | event→work | ['event', 'institution', 'person', 'place', 'polity', 'publication', 'term', 'work']→['place', 'polity'] |
| events/1929-great-depression.md | events/stockholm-exhibition-1930.md | influenced | event→event | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| events/1976-founding-of-design-history-society.md | institutions/design-history-society.md | associated_institution | event→institution | ['person']→['institution', 'polity'] |
| events/1999-founding-of-icdhds.md | institutions/icdhds.md | associated_institution | event→institution | ['person']→['institution', 'polity'] |
| events/exposition-internationale-1937-paris.md | institutions/union-des-artistes-modernes.md | associated_institution | event→institution | ['person']→['institution', 'polity'] |
| events/exposition-internationale-1937-paris.md | polities/soviet-union.md | associated_institution | event→polity | ['person']→['institution', 'polity'] |
| events/exposition-internationale-1937-paris.md | polities/nazi-regime.md | associated_institution | event→polity | ['person']→['institution', 'polity'] |
| events/exposition-internationale-arts-decoratifs-1925.md | institutions/deutscher-werkbund.md | associated_institution | event→institution | ['person']→['institution', 'polity'] |
| events/exposition-internationale-arts-decoratifs-1925.md | polities/soviet-union.md | associated_institution | event→polity | ['person']→['institution', 'polity'] |
| events/may-fourth-movement.md | terms/new-culture-movement.md | influenced | event→term | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| events/mostra-della-rivoluzione-fascista-1932.md | events/portuguese-world-exhibition-1940.md | influenced | event→event | ['institution', 'movement', 'person', 'term']→['institution', 'movement', 'person', 'term'] |
| events/portuguese-world-exhibition-1940.md | polities/estado-novo.md | associated_institution | event→polity | ['person']→['institution', 'polity'] |
| events/weissenhof-exhibition-1927.md | institutions/thonet.md | associated_institution | event→institution | ['person']→['institution', 'polity'] |
| carriers/book-of-kells.md | institutions/scriptorium.md | associated_institution | carrier→institution | ['person']→['institution', 'polity'] |
| carriers/papyrus-scroll.md | places/egypt.md | located_at | carrier→place | ['event', 'institution', 'person', 'place', 'polity', 'publication', 'term', 'work']→['place', 'polity'] |

## explicit 缺证据引用（前 100）

| source | target | relation | evidence |
|---|---|---|---|
| persons/a-w-n-pugin.md | publications/contrasts-pugin.md | author_of | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/a-w-n-pugin.md | works/houses-of-parliament.md | associated_work | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/a-w-n-pugin.md | persons/john-ruskin.md | influenced | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/a-w-n-pugin.md | publications/journal-of-design-and-manufactures.md | associated_work | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/a-w-n-pugin.md | persons/william-morris.md | influenced | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/achille-mauzan.md | places/argentina.md | located_at | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/adolf-hitler.md | polities/nazi-regime.md | associated_institution | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/adolf-hitler.md | institutions/nazi-party.md | member_of | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/adriano-olivetti.md | institutions/olivetti.md | associated_institution | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/adriano-olivetti.md | persons/peter-behrens.md | influenced_by | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/adriano-olivetti.md | procedures/mass-production-2.md | associated_work | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/aino-aalto.md | persons/alvar-aalto.md | associated_person | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/aino-aalto.md | institutions/artek.md | creator_of | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/aino-aalto.md | procedures/mass-production-2.md | associated_work | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/al-jazari.md | publications/book-of-knowledge-of-ingenious-mechanical-devices.md | author_of | 来源：第4章 中世纪欧洲和伊斯兰世界（2020-margolin-whd1-ch04-medieval-europe-islam） |
| persons/aldus-manutius.md | publications/hypnerotomachia-poliphili.md | publisher_of | 来源：第6章 欧洲文艺复兴与奥斯曼帝国（2020-margolin-whd1-ch06-renaissance-ottoman） |
| persons/aldus-manutius.md | persons/nicolas-jenson.md | influenced_by | 来源：第6章 欧洲文艺复兴与奥斯曼帝国（2020-margolin-whd1-ch06-renaissance-ottoman） |
| persons/alexander-rodchenko.md | publications/ussr-in-construction.md | associated_work | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/alexander-rodchenko.md | terms/socialist-realism.md | associated_work | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/alexander-rodchenko.md | persons/el-lissitzky.md | overlaps_with | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/alfred-chatterton.md | persons/e-b-havell.md | influenced_by | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/alfred-chatterton.md | events/swadeshi-movement.md | associated_person | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/alvar-aalto.md | persons/aino-aalto.md | associated_person | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/alvar-aalto.md | institutions/artek.md | creator_of | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/alvar-aalto.md | works/paimio-armchair-41.md | creator_of | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/alvar-aalto.md | persons/marcel-breuer.md | influenced_by | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/alvar-aalto.md | series/worlds-fair.md | associated_work | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/ananda-coomaraswamy.md | persons/e-b-havell.md | influenced | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/ananda-coomaraswamy.md | persons/william-morris.md | influenced_by | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/ananda-coomaraswamy.md | movements/arts-and-crafts-movement.md | associated_person | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/andre-charles-boulle.md | places/france.md | located_at | 来源：第6章 欧洲文艺复兴与奥斯曼帝国（2020-margolin-whd1-ch06-renaissance-ottoman） |
| persons/andre-charles-boulle.md | procedures/mass-production-2.md | influenced | 来源：第6章 欧洲文艺复兴与奥斯曼帝国（2020-margolin-whd1-ch06-renaissance-ottoman） |
| persons/andre-citroen.md | institutions/citroen.md | creator_of | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/andre-citroen.md | procedures/mass-production-2.md | instantiates | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/andre-citroen.md | works/ford-model-t.md | influenced_by | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/antonio-de-oliveira-salazar.md | polities/estado-novo.md | creator_of | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/antonio-de-oliveira-salazar.md | persons/antonio-ferro.md | associated_person | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/antonio-ferro.md | persons/antonio-de-oliveira-salazar.md | associated_person | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/antonio-ferro.md | events/mostra-della-rivoluzione-fascista-1932.md | influenced_by | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/antonio-ferro.md | events/portuguese-world-exhibition-1940.md | host_of | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/archimedes.md | persons/hero-of-alexandria.md | associated_person | 来源：第3章 古典时期和早期拜占庭（2020-margolin-whd1-ch03-classical-byzantium） |
| persons/arieh-el-hanani.md | events/levant-fair.md | associated_person | 来源：第32章 近东及中东地区（2020-margolin-whd2-ch32-near-middle-east） |
| persons/arieh-el-hanani.md | places/palestine.md | located_at | 来源：第32章 近东及中东地区（2020-margolin-whd2-ch32-near-middle-east） |
| persons/arthur-heygate-mackmurdo.md | institutions/century-guild.md | creator_of | 来源：第10章 手工艺理想与艺术运动：英国及其他地区（2020-margolin-whd1-ch10-arts-and-crafts） |
| persons/arthur-heygate-mackmurdo.md | persons/john-ruskin.md | influenced_by | 来源：第10章 手工艺理想与艺术运动：英国及其他地区（2020-margolin-whd1-ch10-arts-and-crafts） |
| persons/arthur-heygate-mackmurdo.md | movements/art-nouveau.md | associated_work | 来源：第10章 手工艺理想与艺术运动：英国及其他地区（2020-margolin-whd1-ch10-arts-and-crafts） |
| persons/arttu-brummer.md | movements/arts-and-crafts-movement.md | influenced_by | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/arttu-brummer.md | persons/alvar-aalto.md | influenced | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/attilio-rossi.md | places/argentina.md | located_at | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/attilio-rossi.md | persons/achille-mauzan.md | overlaps_with | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/aubrey-beardsley.md | places/japan.md | influenced_by | 来源：第10章 手工艺理想与艺术运动：英国及其他地区（2020-margolin-whd1-ch10-arts-and-crafts） |
| persons/aubrey-beardsley.md | institutions/kelmscott-press.md | associated_institution | 来源：第10章 手工艺理想与艺术运动：英国及其他地区（2020-margolin-whd1-ch10-arts-and-crafts） |
| persons/aw-boon-haw.md | institutions/haw-par-brothers.md | associated_institution | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/aw-boon-haw.md | symbols/tiger-balm.md | associated_work | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/aw-boon-haw.md | persons/kwan-wai-nung.md | commissioned_by | 来源：第34章 亚洲：印度、缅甸及其他地区（2020-margolin-whd2-ch34-asia-india-burma） |
| persons/banu-musa-brothers.md | publications/book-of-ingenuous-devices.md | author_of | 来源：第4章 中世纪欧洲和伊斯兰世界（2020-margolin-whd1-ch04-medieval-europe-islam） |
| persons/banu-musa-brothers.md | persons/philon-of-byzantium.md | influenced_by | 来源：第4章 中世纪欧洲和伊斯兰世界（2020-margolin-whd1-ch04-medieval-europe-islam） |
| persons/benito-mussolini.md | events/mostra-della-rivoluzione-fascista-1932.md | associated_person | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/benito-mussolini.md | movements/futurism-2.md | associated_work | 来源：第27章 意大利、德国、苏联和葡萄牙（2020-margolin-whd2-ch27-italy-germany-ussr-portugal） |
| persons/benjamin-franklin.md | works/join-or-die.md | creator_of | 来源：第7章 文化的交汇（2020-margolin-whd1-ch07-cultural-exchange） |
| persons/benjamin-franklin.md | works/caslon-type.md | associated_work | 来源：第7章 文化的交汇（2020-margolin-whd1-ch07-cultural-exchange） |
| persons/benjamin-franklin.md | places/united-states.md | located_at | 来源：第7章 文化的交汇（2020-margolin-whd1-ch07-cultural-exchange） |
| persons/bi-sheng.md | procedures/movable-type-printing.md | creator_of | 来源：第5章 亚洲、非洲和美洲（2020-margolin-whd1-ch05-asia-africa-americas） |
| persons/bi-sheng.md | publications/dream-pool-essays.md | subject_of | 来源：第5章 亚洲、非洲和美洲（2020-margolin-whd1-ch05-asia-africa-americas） |
| persons/boris-schatz.md | institutions/bezalel-school-of-arts-and-crafts.md | creator_of | 来源：第32章 近东及中东地区（2020-margolin-whd2-ch32-near-middle-east） |
| persons/boris-schatz.md | persons/william-morris.md | influenced_by | 来源：第32章 近东及中东地区（2020-margolin-whd2-ch32-near-middle-east） |
| persons/boris-schatz.md | places/palestine.md | located_at | 来源：第32章 近东及中东地区（2020-margolin-whd2-ch32-near-middle-east） |
| persons/bruno-mathsson.md | persons/alvar-aalto.md | overlaps_with | 来源：第26章 斯堪的纳维亚（2020-margolin-whd2-ch26-scandinavia） |
| persons/cai-lun.md | procedures/papermaking.md | creator_of | 来源：第5章 亚洲、非洲和美洲（2020-margolin-whd1-ch05-asia-africa-americas） |
| persons/cai-yuanpei.md | persons/lin-fengmian.md | associated_person | 来源：第35章 亚洲：中国和暹罗（2020-margolin-whd2-ch35-asia-china-siam） |
| persons/cai-yuanpei.md | terms/new-culture-movement.md | associated_person | 来源：第35章 亚洲：中国和暹罗（2020-margolin-whd2-ch35-asia-china-siam） |
| persons/cai-yuanpei.md | persons/sun-yat-sen.md | associated_person | 来源：第35章 亚洲：中国和暹罗（2020-margolin-whd2-ch35-asia-china-siam） |
| persons/camillo-olivetti.md | institutions/olivetti.md | associated_institution | 来源：第17章 欧美现代设计（2020-margolin-whd1-ch17-euro-american-modern） |
| persons/camilo-mori.md | institutions/union-cartelistas-de-chile.md | associated_person | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/camilo-mori.md | places/chile.md | located_at | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/carlos-ibanez-del-campo.md | places/chile.md | ruler_of | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/carlos-ibanez-del-campo.md | institutions/sociedad-de-fomento-fabril.md | associated_institution | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/carlos-isamitt.md | institutions/escuela-de-artes-aplicadas-universidad-de-chile.md | creator_of | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/carlos-isamitt.md | terms/mapuche.md | has_subject | 来源：第30章 拉丁美洲：智利、阿根廷（2020-margolin-whd2-ch30-latin-america-chile-argentina） |
| persons/cassandre.md | works/bifur.md | creator_of | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/cassandre.md | terms/new-typography.md | overlaps_with | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/cassandre.md | movements/art-deco-3.md | associated_person | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/charles-peignot.md | persons/cassandre.md | associated_person | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/charles-peignot.md | institutions/union-des-artistes-modernes.md | member_of | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/charles-peignot.md | works/bifur.md | associated_person | 来源：第22章 法国（2020-margolin-whd2-ch22-france） |
| persons/charles-robert-ashbee.md | places/palestine.md | located_at | 来源：第32章 近东及中东地区（2020-margolin-whd2-ch32-near-middle-east） |
| persons/charles-robert-ashbee.md | persons/john-ruskin.md | influenced_by | 来源：第10章、第32章 |
| persons/charles-robert-ashbee.md | movements/arts-and-crafts-movement.md | associated_person | 来源：第10章、第32章 |
| persons/charles-robert-ashbee.md | persons/william-morris.md | influenced_by | 来源：第10章 手工艺理想与艺术运动：英国及其他地区（2020-margolin-whd1-ch10-arts-and-crafts） |
| persons/chiang-kai-shek.md | institutions/kuomintang.md | member_of | 来源：第35章 亚洲：中国和暹罗（2020-margolin-whd2-ch35-asia-china-siam） |
| persons/chiang-kai-shek.md | terms/new-life-movement.md | source_of | 来源：第35章 亚洲：中国和暹罗（2020-margolin-whd2-ch35-asia-china-siam） |
| persons/christian-jurgensen-thomsen.md | terms/three-age-system.md | creator_of | 来源：第1章 史前时代（2020-margolin-whd1-ch01-prehistory） |
| persons/christopher-dresser.md | persons/gottfried-semper.md | influenced_by | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/christopher-dresser.md | publications/grammar-of-ornament.md | associated_work | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/christopher-dresser.md | places/japan.md | associated_work | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/christopher-dresser.md | movements/modernism.md | predecessor_of | 来源：第9章 博览会时代：英国（2020-margolin-whd1-ch09-exhibition-era-britain） |
| persons/christopher-stringer.md | terms/out-of-africa-theory.md | creator_of | 来源：第1章 史前时代（2020-margolin-whd1-ch01-prehistory） |
| persons/claude-garamond.md | persons/geoffroy-tory.md | influenced_by | 来源：第6章 欧洲文艺复兴与奥斯曼帝国（2020-margolin-whd1-ch06-renaissance-ottoman） |
| persons/claude-garamond.md | procedures/type-design.md | uses_procedure | 来源：第6章 欧洲文艺复兴与奥斯曼帝国（2020-margolin-whd1-ch06-renaissance-ottoman） |
| persons/clive-dilnot.md | publications/the-state-of-design-history.md | author_of | 来源：个人附记（2020-margolin-whd1-frontmatter） |

## 高节点

| node | degree |
|---|---:|
| structure/topics/industrial-production-and-craft.md | 9513 |
| structure/themes/c1-industrial-production-and-design-practice.md | 9338 |
| structure/topics/print-and-exhibition-culture.md | 2023 |
| structure/themes/d1-print-exhibition-and-design-culture.md | 1973 |
| structure/topics/design-under-political-economy.md | 1647 |
| structure/themes/e1-design-under-political-economy.md | 1637 |
| structure/topics/design-history-institutionalization.md | 590 |
| structure/themes/a1-writing-global-design-history.md | 546 |
| structure/topics/design-definition-boundary.md | 333 |
| structure/themes/b1-design-boundary-and-ontology.md | 303 |
| procedures/mass-production-2.md | 77 |
| institutions/bauhaus.md | 53 |
| persons/william-morris.md | 52 |
| institutions/deutscher-werkbund.md | 52 |
