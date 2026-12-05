# 关系覆盖率审计（2026-12-05）

> 语义关系 = 排除 `member_of` 的关系。只读审计。

## 摘要

- KU：13797
- 总边：31284；语义边：3226
- 语义度为 0：**12085**
- 其中有 sources：12084

## 按类型

| 类型 | 总数 | 语义孤岛 |
|---|---:|---:|
| carrier | 9 | 5 |
| device | 302 | 299 |
| event | 679 | 634 |
| genre | 104 | 103 |
| infrastructure | 41 | 41 |
| institution | 1812 | 1603 |
| movement | 297 | 271 |
| period | 251 | 247 |
| person | 3392 | 2779 |
| place | 862 | 767 |
| polity | 552 | 539 |
| procedure | 528 | 504 |
| publication | 1632 | 1291 |
| series | 57 | 54 |
| symbol | 47 | 44 |
| term | 1918 | 1820 |
| work | 1314 | 1084 |

## 语义孤岛（有来源，前 200）

| 类型 | 标题 | slug | sources |
|---|---|---|---:|
| place | 意大利地区（Italy region） | italy | 46 |
| period | 20 世纪（20th century） | th-century | 37 |
| movement | 后现代主义（postmodernism） | postmodernism | 35 |
| place | 欧洲（Europe） | europe | 29 |
| term | 设计史（design history） | design-history | 25 |
| place | 台湾（Taiwan） | taiwan | 23 |
| place | 斯堪的纳维亚（Scandinavia） | scandinavia | 21 |
| procedure | 标准化生产（Standardized production） | standardized-production | 21 |
| place | 米兰（Milan） | milan | 20 |
| term | 工业设计（industrial design） | industrial-design-2 | 20 |
| place | 瑞士（Switzerland） | switzerland | 19 |
| period | 20 世纪 80 年代（the） | the-8 | 17 |
| movement | 国际风格（International Style） | international-style | 16 |
| period | 战后时期（post-war period） | post-war-period | 16 |
| period | 1920 年代（1920s） | the | 16 |
| publication | 《Design Studies》 | design-studies | 16 |
| genre | 专著（monograph） | monograph | 15 |
| institution | 布劳恩公司（Braun） | braun | 15 |
| person | 布鲁斯·阿彻（Bruce Archer） | bruce-archer | 15 |
| person | 奈杰尔·克罗斯（Nigel Cross） | nigel-cross | 15 |
| publication | 《Arts and Humanities in Higher Education》 | arts-and-humanities-in-higher-education | 15 |
| term | 设计教育（design education） | design-education | 15 |
| term | 设计师式的认知方式（designerly ways of knowing） | designerly-ways-of-knowing | 15 |
| movement | 构成主义（Constructivism） | constructivism-2 | 14 |
| place | 奥地利（Austria） | austria | 14 |
| place | 罗马（Rome） | rome | 14 |
| movement | 理性主义（rationalism） | rationalism-2 | 13 |
| period | 文艺复兴时期（Renaissance） | renaissance | 13 |
| place | 维也纳（Vienna） | vienna | 13 |
| series | 设计作为学科系列论文（Design Studies） | design-studies-2 | 13 |
| term | 设计研究（design research） | design-research | 13 |
| movement | 减少主义（Minimalism） | minimalism | 12 |
| movement | 波普艺术（Pop Art） | pop-art | 12 |
| person | 查尔斯·伊姆斯（Charles Eames） | charles-eames | 12 |
| place | 比利时（Belgium） | belgium | 12 |
| place | 芬兰（Finland） | finland | 12 |
| place | 费城（Philadelphia） | philadelphia | 12 |
| place | 俄国（Russia） | russia-2 | 12 |
| procedure | 设计思维（design thinking） | design-thinking-2 | 12 |
| publication | 《Design:Science:Method》 | design | 12 |
| term | 手工艺（craft） | craft | 12 |
| movement | 表现主义（Expressionism） | expressionism | 11 |
| movement | 青年风格（Jugendstil） | jugendstil | 11 |
| period | 1970 年代（1970s） | the-3 | 11 |
| person | 约瑟夫·亚伯斯（Josef Albers） | josef-albers | 11 |
| place | 非洲（Africa） | africa | 11 |
| place | 希腊（Greece） | greece | 11 |
| place | 东京（Tokyo） | tokyo | 11 |
| term | 物质文化（material culture） | material-culture | 11 |
| genre | 宣言（manifesto） | manifesto | 10 |
| institution | 福特汽车公司（Ford） | ford | 10 |
| institution | 乌尔姆造型学院（Hfg Ulm） | hfg-ulm | 10 |
| movement | 式样主义（styling） | styling-2 | 10 |
| person | 保尔·克利（Paul Klee） | paul-klee | 10 |
| place | 加利福尼亚（California） | california | 10 |
| procedure | 电脑辅助设计（computer-aided design） | computer-aided-design-2 | 10 |
| publication | 《Design Futuring: Sustainability, Ethics and New Practice》 | design-futuring | 10 |
| term | 装饰艺术（decorative arts，门类） | decorative-arts | 10 |
| term | 设计（design） | design-4 | 10 |
| term | 形式导师（Master of Form） | master-of-form | 10 |
| device | 计算机（computer） | computer-2 | 9 |
| institution | 通用汽车公司（General Motors） | general-motors | 9 |
| movement | 新古典主义（neoclassicism） | neoclassicism | 9 |
| person | 蒙德里安（Mondrian） | mondrian | 9 |
| place | 伯明翰（Birmingham） | birmingham | 9 |
| place | 捷克斯洛伐克（Czechoslovakia） | czechoslovakia | 9 |
| place | 韩国（Korea） | korea | 9 |
| procedure | 设计过程（design process） | design-process | 9 |
| term | 形式追随功能（form follows function） | form-follows-function | 9 |
| term | 形式主义（formalism） | formalism | 9 |
| term | 平面设计（graphic design） | graphic-design-2 | 9 |
| institution | 乌尔姆设计学院（Ulm Institute of Design） | ulm-institute-of-design | 8 |
| period | 两次世界大战间期（Interwar period） | interwar-period | 8 |
| period | 中世纪（Middle Ages） | middle-ages | 8 |
| person | 布鲁诺·陶特（Bruno Taut） | bruno-taut | 8 |
| person | 路易斯·沙里文（Louis Sullivan） | louis-sullivan-3 | 8 |
| place | 科隆（Cologne） | cologne | 8 |
| place | 匈牙利（Hungary） | hungary | 8 |
| place | 苏联地区（Soviet Union region） | soviet-union-2 | 8 |
| procedure | 设计方法学（design methodology） | design-methodology-2 | 8 |
| publication | 《文化研究》（Cultural Studies） | cultural-studies | 8 |
| publication | 《Design in general education》 | design-in-general-education | 8 |
| term | 工艺师（2021-zhang-jiwen-bauhaus-craft-taiwan-term-055） | 2021-zhang-jiwen-bauhaus-craft-taiwan-term-055 | 8 |
| term | 设计作为学科（design as a discipline） | design-as-a-discipline | 8 |
| term | 人体工程学（ergonomics） | ergonomics | 8 |
| term | 好设计（good design） | good-design | 8 |
| term | 少则多（Less is more） | less-is-more | 8 |
| term | 生产—消费—中介范式（Production-Consumption-Mediation Paradigm） | production-consumption-mediation-paradigm | 8 |
| term | 工坊（workshop） | workshop | 8 |
| genre | 选集/读本（anthology / reader） | anthology | 7 |
| genre | 展览图录（exhibition catalogue） | exhibition-catalogue | 7 |
| genre | 杂志/定期刊物（magazine） | magazine-2 | 7 |
| genre | 期刊（periodical） | periodical | 7 |
| institution | 苹果电脑公司（Apple） | apple | 7 |
| institution | 国立台湾工艺研究发展中心（OCR） | ocr-2 | 7 |
| institution | 西门子（Siemens） | siemens | 7 |
| institution | 维多利亚与阿尔伯特博物馆（Victoria and Albert Museum） | victoria-and-albert-museum | 7 |
| movement | 巴罗克风格（Baroque） | baroque | 7 |
| movement | 达达主义 | ch25-movement-467 | 7 |
| movement | 浪漫主义（Romantic Movement） | romantic-movement | 7 |
| movement | 超现实主义（Surrealism） | surrealism | 7 |
| place | 阿姆斯特丹（Amsterdam） | amsterdam | 7 |
| place | 亚洲（ch08-place-178） | ch08-place-178 | 7 |
| place | 达姆斯塔德（Darmstadt） | darmstadt | 7 |
| place | 苏格兰（Scotland） | scotland | 7 |
| place | 乌尔姆（Ulm） | ulm | 7 |
| place | 苏黎世（Zurich） | zurich | 7 |
| polity | 美国（United States） | united-states-2 | 7 |
| procedure | 设计方法（design method） | design-method-2 | 7 |
| procedure | 舞台设计（stage design） | stage-design | 7 |
| publication | 《多姆斯》（Domus） | domus | 7 |
| term | 设计师（designer） | designer | 7 |
| term | 跨学科性（interdisciplinarity） | interdisciplinarity | 7 |
| term | 物质文化研究（material culture studies） | material-culture-studies | 7 |
| term | 装饰（ornament） | ornament | 7 |
| term | 钢筋混凝土（reinforced concrete） | reinforced-concrete | 7 |
| term | 设计之科学（science of design） | science-of-design | 7 |
| device | 电视（television） | television-3 | 6 |
| genre | 研究报告（report） | report | 6 |
| genre | 教科书（textbook） | textbook | 6 |
| institution | 波音公司（Boeing） | boeing | 6 |
| institution | IBM | ibm | 6 |
| institution | 彼得·贝伦斯设计事务所（Peter Behrens office） | peter-behrens-office | 6 |
| institution | 韦奇伍德公司（Wedgwood） | wedgwood | 6 |
| movement | 马克思主义（Marxism） | marxism-2 | 6 |
| movement | 新现代主义（Neo-modernism） | neo-modernism | 6 |
| movement | 洛可可（Rococo） | rococo | 6 |
| period | 20 世纪 50 年代（2006-li-yanzu-foreign-design-classics-vol2-period-683） | 2006-li-yanzu-foreign-design-classics-vol2-period-683 | 6 |
| period | 20 世纪 90 年代（2006-li-yanzu-foreign-design-classics-vol2-period-814） | 2006-li-yanzu-foreign-design-classics-vol2-period-814 | 6 |
| person | 安妮·亚伯斯（Anni Albers） | anni-albers | 6 |
| person | 查尔斯·伦尼·麦金托什（Charles Rennie Mackintosh） | charles-rennie-mackintosh | 6 |
| person | 丹尼尔·米勒（Daniel Miller） | daniel-miller | 6 |
| person | 弗洛伊德（Freud） | freud | 6 |
| person | 黑格尔（Hegel） | hegel | 6 |
| person | 亨利·德雷夫斯（Henry Dreyfuss） | henry-dreyfuss | 6 |
| person | 伊戈尔·科皮托夫（Igor Kopytoff） | igor-kopytoff | 6 |
| person | 康德（Kant） | kant | 6 |
| person | 里昂·费宁格（Lyonel Feininger） | lyonel-feininger | 6 |
| person | 米开朗琪罗（Michelangelo） | michelangelo | 6 |
| person | 诺曼·贝尔·盖迪斯（Norman Bel Geddes） | norman-bel-geddes | 6 |
| place | 弗罗伦萨（Florence） | florence | 6 |
| place | 汉堡（Hamburg） | hamburg | 6 |
| polity | 中华人民共和国（People's Republic of China） | people-s-republic-of-china | 6 |
| procedure | 造船 | ch08-procedure-390 | 6 |
| procedure | 城市规划（urban planning） | urban-planning | 6 |
| procedure | 编织工艺（weaving） | weaving | 6 |
| publication | 《商业周刊》（Business Week） | business-week | 6 |
| publication | 《Design Journal》 | design-journal | 6 |
| publication | 《工作室》（Studio） | studio | 6 |
| publication | 《内部视角》（A View from the Interior） | view-from-the-interior | 6 |
| series | 设计思维研究研讨会系列（Design Thinking Research Symposia） | design-thinking-research-symposia | 6 |
| term | 设计师（2021-zhang-jiwen-bauhaus-craft-taiwan-term-056） | 2021-zhang-jiwen-bauhaus-craft-taiwan-term-056 | 6 |
| term | 国家工艺成就奖（2021-zhang-jiwen-bauhaus-craft-taiwan-term-096） | 2021-zhang-jiwen-bauhaus-craft-taiwan-term-096 | 6 |
| term | 工艺美术（2025-li-jie-zheng-ke-bauhaus-china-term-084） | 2025-li-jie-zheng-ke-bauhaus-china-term-084 | 6 |
| term | 建筑学（architecture） | architecture | 6 |
| term | 幕墙结构（curtain wall） | curtain-wall | 6 |
| term | 设计史编纂学（design historiography） | design-historiography | 6 |
| term | 设计管理（design management） | design-management | 6 |
| term | 人文科学（humanities） | humanities | 6 |
| term | 社会主义（socialism） | socialism | 6 |
| term | 风格/风格演化（style） | style | 6 |
| term | 技术师傅（technical masters） | technical-masters | 6 |
| term | 视觉文化（visual culture） | visual-culture-2 | 6 |
| event | 法国大革命（French Revolution） | french-revolution | 5 |
| genre | 教科书（1997-wang-hongxiang-rethinking-design-history-taiwan-genre-247） | 1997-wang-hongxiang-rethinking-design-history-taiwan-genre-247 | 5 |
| genre | 学术期刊（journal） | journal | 5 |
| genre | 综述教材（survey text） | survey-text | 5 |
| institution | 中央工艺美术学院（2025-li-jie-zheng-ke-bauhaus-china-institution-036） | 2025-li-jie-zheng-ke-bauhaus-china-institution-036 | 5 |
| institution | 德国电器公司（AEG） | aeg-3 | 5 |
| institution | 黑山学院（Black Mountain College） | black-mountain-college | 5 |
| institution | 英国设计协会（British Design Council） | british-design-council | 5 |
| institution | 法兰克福学派（Frankfurt School） | frankfurt-school-2 | 5 |
| institution | 赫尔曼·米勒公司（Herman Miller） | herman-miller | 5 |
| institution | 米兰理工大学（Milan Polytechnic） | milan-polytechnic | 5 |
| institution | 美国太空总署（NASA） | nasa-2 | 5 |
| institution | 索尼公司（SONY） | sony-2 | 5 |
| institution | 东京大学（University of Tokyo） | university-of-tokyo | 5 |
| institution | 大众汽车公司（Volkswagen） | volkswagen | 5 |
| institution | 魏玛美术学院（Weimar Academy of Fine Arts） | weimar-academy-of-fine-arts | 5 |
| movement | 包豪斯现代设计运动（1997-wang-hongxiang-rethinking-design-history-taiwan-movement-239） | 1997-wang-hongxiang-rethinking-design-history-taiwan-movement-239 | 5 |
| movement | 国际风格（2021-zhang-jiwen-bauhaus-craft-taiwan-movement-142） | 2021-zhang-jiwen-bauhaus-craft-taiwan-movement-142 | 5 |
| movement | 文化研究（cultural studies） | cultural-studies-3 | 5 |
| movement | 达达（Dada） | dada | 5 |
| movement | 折衷主义（Eclecticism） | eclecticism | 5 |
| movement | 女性主义（feminism） | feminism | 5 |
| movement | 高科技风格（High Tech） | high-tech-3 | 5 |
| movement | 自造者运动（Maker movement） | maker-movement | 5 |
| movement | 新理性主义（New Rationalism） | new-rationalism | 5 |
| movement | 波普设计运动（Pop design） | pop-design | 5 |
| period | 20世纪50年代（2006-li-yanzu-foreign-design-classics-vol1-period-185） | 2006-li-yanzu-foreign-design-classics-vol1-period-185 | 5 |
| period | 1990 年代中期以来（mid-1990s onwards） | mid | 5 |
| period | 1990 年代（1990s）（nineties） | nineties | 5 |
| period | 21 世纪（the） | the-5 | 5 |
| person | 阿道夫·鲁斯（Adolf Loos） | adolf-loos | 5 |
| person | 安妮塔·克莱伯恩·克罗斯（Anita Clayburn Cross） | anita-clayburn-cross | 5 |
| person | 杰哈特·马科斯（Gerhard Marcks） | gerhard-marcks | 5 |
| person | 岗塔·斯托兹（Gunta Stölzl） | gunta-stolzl | 5 |
| person | 海德格尔（Heidegger） | heidegger | 5 |
| person | 杰弗里·L·米克尔（Jeffrey L. Meikle） | jeffrey-l-meikle | 5 |
| person | 朱斯特·斯密特（Joost Schmidt） | joost-schmidt | 5 |
