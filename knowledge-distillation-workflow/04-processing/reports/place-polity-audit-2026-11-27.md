# place/polity 主卡审计

> 日期：2026-11-27
> 口径：同一地名应有一个 polity 主卡（国家/政体）与一个 place 地区卡（地理区域）。
> 只读审计；不批量合并，不猜历史政体。

## 摘要

- place/polity 同名组：**10**
- 已修正：**6**
- place 重复待合并：**4**

## 分组

| 组名 | place 卡 | polity 卡 | 规范 place | 规范 polity | 已有地区卡 | 建议 |
|---|---:|---:|---|---|---|---|
| 东德 | 1 | 1 | 是 | 是 | 是 | 已修正 |
| 南非 | 2 | 1 | 否 | 否 | 否 | place 重复待合并 |
| 古巴 | 1 | 2 | 是 | 是 | 是 | 已修正 |
| 塞尔维亚 | 2 | 1 | 否 | 否 | 否 | place 重复待合并 |
| 意大利 | 7 | 2 | 是 | 是 | 否 | place 重复待合并 |
| 捷克 | 2 | 1 | 否 | 否 | 否 | place 重复待合并 |
| 暹罗 | 1 | 2 | 是 | 是 | 是 | 已修正 |
| 美国 | 14 | 6 | 是 | 是 | 是 | 已修正 |
| 苏联 | 4 | 6 | 是 | 是 | 是 | 已修正 |
| 西德 | 1 | 1 | 是 | 是 | 是 | 已修正 |

## 重点

- **南非**（place 重复待合并）：place `ch14-place-251 / ch16-place-097`；polity `ch16-polity-292`
- **塞尔维亚**（place 重复待合并）：place `ch19-place-081 / ch25-place-030`；polity `ch19-polity-211`
- **意大利**（place 重复待合并）：place `ch08-place-166 / ch12-place-081 / ch15-place-127 / ch18-place-022 / ch25-place-058 / ch36-place-360 / italy`；polity `ch11-polity-188 / fascist-italy`
- **捷克**（place 重复待合并）：place `ch12-place-074 / ch18-place-029`；polity `ch11-polity-191`

## 说明

- “polity 待提升”表示只有占位 polity 卡，需人工决定提升哪一张或新建。
- “place 重复待合并”表示同一地名有多张 place 卡，先列清单，不自动合并。
- 安全修正仅限已有规范 polity、place 为占位卡的组。
