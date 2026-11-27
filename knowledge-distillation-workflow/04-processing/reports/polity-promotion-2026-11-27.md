# 28 组 polity 待提升：政体卡规范化

> 日期：2026-11-27
> 输入：`place-polity-audit-2026-11-27.md` 中 28 组“polity 待提升”
> 输出映射：`polity-promotion-2026-11-27.json`

## 一、口径

这 28 组的占位 polity 卡并不是“缺一个国家主卡”，而是 **具体历史政体被写成了 `chNN-polity-*` 占位标题**。因此不做“把占位卡改成国家名”的机械提升，而是按原文描述改为具体政体名：

- 清帝国、英属印度、奥斯曼帝国、德意志帝国、日本帝国、大英帝国、英属香港等
- 有同一政体的重复卡则合并
- 原文明确“不是政权”的 2 张卡合并回 place，不保留为 polity

## 二、改名示例

| 原占位 | 新标题 |
|---|---|
| `ch15-polity-386` | 清帝国（Qing Empire） |
| `ch16-polity-290` | 英属印度（British India） |
| `ch15-polity-388` | 奥斯曼帝国（Ottoman Empire） |
| `ch11-polity-187` | 德意志帝国（German Empire） |
| `ch36-polity-601` | 日本帝国（Empire of Japan） |
| `ch14-polity-504` | 大英帝国（British Empire） |
| `ch15-polity-390` | 英属香港（British Hong Kong） |
| `ch14-polity-501` | 加拿大自治领（Dominion of Canada） |
| `ch16-polity-605` | 日据台湾（Taiwan under Japanese rule） |

完整 30 个改名见 `polity-promotion-2026-11-27.json`。

## 三、合并

共合并 13 张重复/错类卡：

- 墨西哥共和国 2 → 1
- 希腊王国 2 → 1
- 捷克斯洛伐克共和国 2 → 1
- 日本帝国 2 → 1
- 比利时王国 2 → 1
- 法兰西共和国 2 → 1
- 联合王国 2 → 1
- 孟加拉（错类 polity）→ place `bengal`
- 拉丁美洲（错类 polity）→ place `latin-america`
- 清帝国、英属印度、奥斯曼帝国、日本帝国 的占位卡并入既有正规卡

## 四、结果

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| KU 总数 | 10,470 | **10,457** |
| `duplicate_titles` | 0 | **0** |
| `cross_type_same_name` | 121 | **122** |
| `title_format` | 446 | 446 |
| 孤立单元 | 1,738 | 1,738 |

- place/polity 同名组：44 → **16**
- 已修正：6（美国、苏联、东德、西德、古巴、暹罗）
- 剩余：6 组待人工裁决、4 组 place 重复待合并

## 五、验证

- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 10,457/10,457 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 六、说明

- 历史政体卡保留具体名称，不强行改成“国家名”；place 卡仍可作地理主卡。
- 美国、苏联、东德、西德、古巴、暹罗继续采用“polity 主卡 + place 地区卡”模式。
- 剩余 4 组 place 重复（法国、英国、德国、美国等）和多 polity 历史阶段卡留待下一批。

## 七、6 组待人工裁决（已处理）

| 组 | place | polity | 处理 |
|---|---|---|---|
| 南肯辛顿 | 南肯辛顿（South Kensington） | — | polity 卡为 institution/term 混写，合并回 place |
| 开普敦 | 开普敦（Cape Town） | 开普殖民地（Cape Colony） | 城市 vs 殖民地政体 |
| 斋浦尔 | 斋浦尔（Jaipur） | 斋浦尔土邦（Jaipur State） | 城市 vs 土邦 |
| 波斯 | 波斯（Persia） | 波斯恺加王朝（Qajar Persia） | 地理区域 vs 恺加王朝 |
| 瓜廖尔 | 瓜廖尔（Gwalior） | 瓜廖尔土邦（Gwalior State） | 城市 vs 土邦 |
| 越南 | 越南（Vietnam） | 法属印度支那（French Indochina） | 国家/区域 vs 殖民地政体 |

处理后：

- KU 总数：10,457 → **10,456**
- place/polity 同名组：16 → **10**
- 已修正：6；剩余 **4 组 place 重复待合并**
- `duplicate_titles` 0；`cross_type_same_name` 122
