# 知识元重复清理报告

> 日期：2026-11-26
> 依据：`duplicate-audit-2026-11-26.md`；A+B 合并、D 字段补全。

## 一、合并

共合并 **26 组**：保留 slug 吸收被合并卡的来源、关系、标签与别名，随后删除重复文件。

| 保留 | 删除 |
|---|---|
| `institutions/dupont.md` | `institutions/du-pont.md` |
| `institutions/icdhds.md` | `institutions/international-committee-for-design-history-and-design-studies.md` |
| `persons/frederick-winslow-taylor.md` | `persons/frederick-taylor.md` |
| `persons/alison-j-clarke.md` | `persons/alison-clarke.md` |
| `persons/fernand-braudel.md` | `persons/ferdinand-braudel.md` |
| `persons/herbert-simon.md` | `persons/herbert-a-simon.md` |
| `persons/j-christopher-jones.md` | `persons/jones.md` |
| `persons/jeffrey-l-meikle.md` | `persons/meikle.md` |
| `persons/john-a-walker.md` | `persons/walker.md` |
| `persons/philip-b-meggs.md` | `persons/philip-meggs.md` |
| `persons/bruno-mathsson.md` | `persons/bruno-matthson.md` |
| `persons/buckminster-fuller.md` | `persons/r-buckminster-fuller.md` |
| `persons/charles-t-coiner.md` | `persons/charles-coiner.md` |
| `persons/cyrus-mccormick-jr.md` | `persons/cyrus-mccormick.md` |
| `persons/kawai-kanjiro.md` | `persons/kawai-kanjir.md` |
| `persons/lord-beaverbrook.md` | `persons/beaverbrook.md` |
| `terms/designerly-ways-of-knowing.md` | `terms/designerly-ways-of-knowing-2.md` |
| `terms/sustainable-design.md` | `terms/sustainable-design-2.md` |
| `terms/culture-concept.md` | `terms/culture.md` |
| `publications/system-of-objects.md` | `publications/system-of-objects-2.md` |
| `genres/corporate-literature-2.md` | `terms/corporate-literature.md` |
| `genres/magazine-2.md` | `terms/magazine.md` |
| `genres/newspaper-2.md` | `terms/newspaper.md` |
| `movements/cultural-studies-3.md` | `terms/cultural-studies-2.md` |
| `movements/marxism-2.md` | `terms/marxism.md` |
| `movements/post-structuralism.md` | `terms/poststructuralism.md` |

## 二、字段补全

补全 **28** 个被截断/过短的 `name_en`：

| slug | 新 name_en |
|---|---|
| `dc-2` | `Douglas DC-3` |
| `dc` | `Douglas DC-2` |
| `la-2` | `La-7` |
| `la` | `La-5` |
| `mig-2` | `MiG-3` |
| `mig` | `MiG-1` |
| `mxy-2` | `MXY-7` |
| `mxy` | `MXY-7 service entry` |
| `scr-3` | `SCR-536` |
| `scr-4` | `SCR-300` |
| `scr-5` | `SCR-625` |
| `scr-2` | `SCR-584` |
| `scr` | `SCR-720` |
| `tb-2` | `TB-3` |
| `tb` | `TB-1` |
| `ki-2` | `Kawasaki Ki-48` |
| `ki` | `Kawasaki Ki-45` |
| `sm-2` | `SM.93` |
| `sm` | `SM.79` |
| `me-2` | `Me 262 prototype manufacture` |
| `me` | `Messerschmitt Me 262` |
| `gaz-2` | `GAZ-64` |
| `gaz-3` | `GAZ-67` |
| `hp-2` | `75 HP` |
| `hp` | `75 HP cover` |
| `rea-2` | `Beall REA rural electrification poster` |
| `a-c` | `Cross A. C. 1984 paper` |
| `a-c-2` | `Cross A. C. 1986 paper` |

## 三、附带修正

- 修正 127 个 `sub_type: —` / `sub_type: 正文核心` 占位值：`—` → `other`；`正文核心` → `scholar`（person）或 `other`。

## 四、结果

| 指标 | 清理前 | 清理后 |
|---|---:|---:|
| KU 总数 | 7,339 | 7,309 |
| duplicate_titles | 4 | 0 |
| cross_type_same_name | 59 | 46 |
| title_format | 395 | 393 |
| 孤立单元 | 1,239 | 1,238 |

- 字段契约错误 0；必填缺失 0；type/目录不匹配 0。
- 关系 broken target 0、invalid type 0、missing inverse 0。
- 合并后所有引用（relations target、正文链接）已重定向到保留 slug。

## 五、说明

- A 级 20 组同类型同义、B 级 6 组跨类型同指已合并；C 级 34 组同名异指保持不动。
- D 级 28 个字段已补全；剩余 title_format 393 为标题风格债务，不是重复。
- 未改事实正文，只合并来源/关系/别名并保留较长描述。

## 六、C/D 级收尾（2026-11-26 第二轮）

- **C 级 34 组**：给同一名称但不同对象的卡补 `disambiguation` 说明，未合并。共写入 146 个文件；每组说明列出同组其他 slug 与区别。
- **D 级垃圾卡**：删除 4 个解析残片：`institutions/term-6.md`、`persons/term.md`、`polities/lm-2.md`、`institutions/lm.md`。
- **D 级字段**：
  - 6 个 `periods/the-*`：标题去掉 `（the）` 占位，`name_en` 改为 `1920s`–`2000s`。
  - `periods/late*`：`name_en` 补为 `late 19th century` / `late 1980s`。
  - `persons/fran*`：`name_en` 补为 `François Boucher` / `Francis Didot` / `Francis Ambrose Didot`。
- **结果**：KU 7,313→7,309；`cross_type_same_name` 48→46；`title_format` 394→393。
- **关于 3,592 条“无消歧重复”**：这是 `chNN-person-NNN`、`chNN-term-NNN` 等自动占位 slug 被 `audit_repo` 的 `-\d{3,4}$` 归一后产生的假阳性，不是真实同义重复。占位卡治理另列下一批。
