# place 重复合并报告

> 日期：2026-11-27
> 输入：全库 place 卡按标题基名归组
> 映射：`place-dedup-2026-11-27.json`

## 一、范围

扫描 `03-knowledge/units/places/`：

- 151 组同名 place（每组 ≥2 张）
- 合并 **373 张**重复卡
- 另处理 2 组 place/polity 错位卡：塞尔维亚、捷克（polity 卡合并回 place）
- 另修正南非、意大利的 place/polity 主卡

合并规则：

- 优先保留非 `chNN-*` / `20xx-*` 占位、sources+relations 更多的 place 卡
- 吸收被合并卡的 sources、relations、tags、aliases
- 全文引用重定向到保留 slug，随后删除重复文件

## 二、主要合并

| 地名 | 合并卡数 | 保留 |
|---|---:|---|
| 美国 | 13 | `united-states` |
| 英国 | 13 | `united-kingdom` |
| 巴黎 | 13 | 巴黎主卡 |
| 伦敦 | 11 | `london` |
| 法国 | 11 | `france` |
| 德国 | 10 | `germany` |
| 欧洲 | 10 | 欧洲主卡 |
| 纽约 | 9 | 纽约主卡 |
| 芝加哥 | 7 | `chicago` |
| 柏林 | 7 | `berlin` |
| 意大利 | 6 | `italy` |
| 中国 | 5 | `china` |
| 日本 | 5 | `japan` |

完整 373 条映射见 `place-dedup-2026-11-27.json`。

## 三、place/polity 收尾

处理完 place 重复后，剩余 place/polity 组：

| 组 | 处理 |
|---|---|
| 南非 | place `南非（South Africa）`；polity `南非联邦（Union of South Africa）` |
| 塞尔维亚 | polity 卡“本章无政权行为”，合并回 place `塞尔维亚（Serbia）` |
| 捷克 | polity 卡“按区域处理”，合并回 place `捷克（Czechia）` |
| 意大利 | polity `意大利王国（Kingdom of Italy）`；`法西斯意大利（Fascist Italy）` 保留 |

## 四、结果

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| KU 总数 | 10,456 | **10,081** |
| place 卡数 | 1,015 | **642** |
| place/polity 同名组 | 10 | **6（全部已修正）** |
| `duplicate_titles` | 0 | **0** |
| `cross_type_same_name` | 122 | **122** |
| 孤立单元 | 1,738 | 1,738 |

## 五、验证

- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 10,081/10,081 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 六、说明

- 只合并 `place` 类型；不跨类型合并政体、机构或作品。
- 保留卡继承被合并卡的来源、关系与别名，事实内容不丢弃。
- 剩余 `cross_type_same_name` 122 组多为公司/产品、机构/事件等不同对象，不是重复。
