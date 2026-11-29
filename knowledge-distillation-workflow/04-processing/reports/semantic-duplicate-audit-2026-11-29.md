# 语义重复审计

> 日期：2026-11-29
> 范围：11696 个 KU；同类型同 `name_en` 组 12；跨类型同名组 172。
> 只读审计；`true_duplicate` 建议合并，`false_duplicate` 补 `name_en`，跨类型默认不合并。

## 摘要

- 真重复候选：**0** 组
- 假重复（name_en 截断/不同型号年份）：**12** 组
- 跨类型同名：**172** 组

## A. 真重复候选

| 类型 | name_en | 标题 | slugs |
|---|---|---|---|

## B. 假重复（补 name_en，不合并）

| 类型 | name_en | 标题 | slugs |
|---|---|---|---|
| device | computer | 计算机（computer）；电脑（computer） | computer-2 / computer-3 |
| device | television | 电视（television）；电视机（television） | television-3 / television-2 |
| event | Great Exhibition | 1851年英国伦敦大展览（Great Exhibition）；1851 年万国工业品博览会（Great Exhibition） | great-exhibition / great-exhibition-2 |
| infrastructure | Internet | 因特网（Internet）；互联网（Internet） | internet-2 / internet |
| period | early | 20世纪早期（early）；20世纪前半（early） | early / early-2 |
| period | late | 20 世纪末（late）；20 世纪 70 年代末至 80 年代初（late）；20 世纪后期（late）；20 世纪 90 年代后期（late） | late-3 / late-6 / late-7 / late-8 |
| period | th | 19—20世纪（th）；16—18 世纪（th） | th / th-2 |
| period | the | 20 世纪 70 年代（the）；21 世纪（the）；20 世纪六七十年代（the） | the-4 / the-5 / the-9 |
| period | Victorian era | 维多利亚时期（Victorian era）；维多利亚时代（Victorian era） | victorian-era / victorian-era-3 |
| work | Breuer tubular steel chair | 布鲁耶钢管椅（Breuer tubular steel chair）；布劳耶钢管椅（Breuer tubular steel chair） | breuer-tubular-steel-chair / breuer-tubular-steel-chair-2 |
| work | Rietveld chair | 里特维特椅子（Rietveld chair）；里特维尔德椅子（Rietveld chair） | rietveld-chair / rietveld-chair-2 |
| work | Thonet chair | 瑟耐特椅子（Thonet chair）；托内椅（Thonet chair） | thonet-chair / thonet-chair-2 |

## C. 跨类型同名（默认不合并）

| name_en | 类型 | slugs |
|---|---|---|
| AIS | event/institution | ais-2 / ais |
| Alfa Romeo | device/institution | alfa-romeo-4 / alfa-romeo |
| Anti Design | movement/term | anti-design / anti-design-2 |
| Archetypes | movement/term | archetypes-2 / archetypes |
| Art | institution/publication/term | art / art-2 / art-3 |
| Art Center College of Design | institution/work | art-center-college-of-design / art-center-college-of-design-3 |
| Art Nouveau | movement/publication | art-nouveau / art-nouveau-2 |
| Arts and Crafts Movement | movement/term | arts-and-crafts-movement / arts-and-crafts-movement-2 |
| Arusu | institution/work | arusu / arusu-2 |
| ASME | event/institution | asme-2 / asme |
| Aspen Design Conference | event/series | aspen-design-conference / aspen-design-conference-2 |
| AT | device/institution/work | at / at-2 / at-3 |
| AUDAC | event/institution | audac-2 / audac |
| Audi A | device/work | audi-a / audi-a-2 |
| automobile | device/term | automobile-2 / automobile |
| Ballets Russes | event/institution | ballets-russes-2 / ballets-russes |
| Baltars | event/work | baltars-2 / baltars |
| Bank of England | institution/work | bank-of-england / bank-of-england-2 |
| Baroque | movement/term | baroque / baroque-2 |
| Bauhaus | movement/publication | bauhaus-6 / bauhaus-2 |
| Bauhaus-Light | publication/work | bauhaus-light-2 / bauhaus-light |
| Bell Telephone | institution/work | bell-telephone / bell-telephone-2 |
| Braun | institution/symbol | braun / braun-2 |
| Chrysler | institution/work | chrysler / chrysler-2 |
| Coca-Cola | institution/symbol | coca-cola / coca-cola-2 |
| computer | device/publication | computer-2 / computer-3 / computer |
| computer-aided design | procedure/term | computer-aided-design-2 / computer-aided-design |
| Condé Nast | institution/person | conde-nast-2 / conde-nast |
| Conference on Design Methods | event/publication | conference-on-design-methods-2 / conference-on-design-methods |
| Consumer Society | publication/term | consumer-society / consumer-society-2 |
| Consumption | publication/term | consumption / consumption-2 |
| craftsmanship | procedure/term | craftsmanship-2 / craftsmanship |
| Cult Object | publication/term | cult-object-2 / cult-object |
| Cultural Biography of Things | publication/term | cultural-biography-of-things / cultural-biography-of-things-2 |
| cultural studies | movement/publication | cultural-studies-3 / cultural-studies |
| degenerate art | event/term | degenerate-art-2 / degenerate-art |
| Dekorative Schrift | publication/work | dekorative-schrift-2 / dekorative-schrift |
| Design | publication/term | design / design-4 |
| Design and Culture | event/publication | design-and-culture-2 / design-and-culture |
| Design Anthropology | publication/term | design-anthropology / design-anthropology-2 |
| Design Cognition | publication/term | design-cognition / design-cognition-2 |
| Design Expertise | publication/term | design-expertise / design-expertise-2 |
| Design History Workshop Japan | event/institution | design-history-workshop-japan-2 / design-history-workshop-japan |
| Design Management | publication/term | design-management-3 / design-management |
| Design Method | event/procedure/publication | design-method-3 / design-method-2 / design-method |
| design methodology | procedure/term | design-methodology-2 / design-methodology |
| Design Methods | publication/term | design-methods / design-methods-2 |
| Design Participation | event/publication/term | design-participation-3 / design-participation / design-participation-2 |
| design process | procedure/term | design-process / design-process-2 |
| Design Science | publication/term | design-science / design-science-2 |
| Design Studies | publication/series | design-studies / design-studies-2 |
| DMWD | event/institution | dmwd-2 / dmwd |
| documenta | event/series | documenta-2 / documenta |
| Douglas DC-2 | device/work | douglas-dc / dc |
| Duralex | institution/work | duralex / duralex-2 |
| Eames Lounge Chair | publication/work | eames-lounge-chair-2 / eames-lounge-chair |
| Encoding | publication/term | encoding / encoding-2 |
| Engineering Design | publication/term | engineering-design / engineering-design-2 |
| Forbidden City | place/work | forbidden-city / forbidden-city-2 |
| Ford Ka | device/work | ford-ka / ford-ka-2 |
| FORM | publication/term | form / form-2 |
| Formes Utiles | event/institution | formes-utiles-2 / formes-utiles |
| Franz Schneider | institution/person | franz-schneider-2 / franz-schneider |
| functionalism | movement/term | functionalism / functionalism-3 |
| Gender | publication/term | gender / gender-2 |
| George Edmund Street | institution/person | george-edmund-street-2 / george-edmund-street |
| Gothic | movement/term | gothic-2 / gothic |
| Graphic Design | publication/term | graphic-design / graphic-design-2 |
| Helvetica | symbol/work | helvetica-2 / helvetica |
| Henry Kaiser | institution/person | henry-kaiser-2 / henry-kaiser |
| High Tech | movement/publication/term | high-tech-3 / high-tech / high-tech-2 |
| house style manual | genre/publication | house-style-manual-2 / house-style-manual |
| IBM typewriter | device/work | ibm-typewriter / ibm-typewriter-2 |
| Icograda | event/institution | icograda-2 / icograda |
| ICSID | event/institution | icsid-2 / icsid |
| Index | genre/term | index-2 / index |
| Industrial Design | publication/term | industrial-design / industrial-design-2 |
| industrial production | procedure/term | industrial-production / industrial-production-3 |
| Intel micro-processor | device/event | intel-micro-processor-2 / intel-micro-processor |
| Interior design | procedure/term | interior-design / interior-design-2 |
| International Style | movement/term | international-style / international-style-2 |
| Jean Dupas | person/work | jean-dupas / jean-dupas-2 |
| JIDA | event/institution | jida / jida-2 |
| John Hutchison | institution/person | john-hutchison-2 / john-hutchison |
| Jugendstil | movement/term | jugendstil / jugendstil-2 |
| Karakuri | device/term | karakuri-2 / karakuri |
| La Pavoni | institution/work | la-pavoni / la-pavoni-2 |
| Larousse | institution/publication | larousse / larousse-2 |
| lecture | genre/procedure | lecture-2 / lecture |
| L'Esprit Nouveau | movement/publication/term | l-esprit-nouveau-3 / l-esprit-nouveau / l-esprit-nouveau-2 |
| Limoges | institution/place | limoges / limoges-2 |
| Lord | institution/work | lord / lord-2 |
| Lucky Strike | person/work | lucky-strike-2 / lucky-strike |
| Lyonel Feininger | person/publication | lyonel-feininger / lyonel-feininger-2 |
| Machine Art | publication/term | machine-art / machine-art-2 |
| Macintosh | device/work | macintosh / macintosh-2 |
| marketing | procedure/term | marketing-2 / marketing |
| Memphis | institution/movement | memphis / memphis-2 |
| Metabolism | movement/term | metabolism-2 / metabolism |
| microprocessor | device/term | microprocessor / micro-processor |
| Minimalism | movement/term | minimalism / minimalism-3 |
| MIT | event/place | mit-2 / mit |
| monograph | genre/term | monograph / monograph-2 |
| NDRC | event/institution | ndrc-2 / ndrc |
| New Architecture | movement/term | new-architecture / new-architecture-2 |
| new cultural history | movement/publication | new-cultural-history-2 / new-cultural-history |
| New Deal | event/term | new-deal-2 / new-deal |
| New York Times | institution/publication | new-york-times / new-york-times-2 |
| Nikke | institution/work | nikke / nikke-2 |
| Non-Material Society | publication/term | non-material-society / non-material-society-2 |
| Noten | event/term | noten-2 / noten |
| NS | infrastructure/institution | ns-2 / ns |
| NSU | institution/work | nsu / nsu-2 |
| Offenbach | institution/place | offenbach / offenbach-2 |
| Olivetti | publication/work | olivetti-3 / olivetti-2 |
| optimization | procedure/term | optimization / optimization-2 |
| OSRD | event/institution | osrd-2 / osrd |
| past | period/publication | past-2 / past |
| Pfaff | device/institution | pfaff-2 / pfaff |
| P H | person/work | p-h / ph |

## 说明

- 真重复判定：标题仅音译/写法差异，且无年份、型号、Part、卷次、事件角色差异。
- 假重复判定：共享截断的 `name_en`，但标题含不同型号/年份/Part/角色。
- 跨类型同名多为公司/产品、机构/事件等不同对象。
