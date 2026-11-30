# 剩余重复清理报告（2026-11-30 第二轮）

> 依据：`audit_content_quality.py`、`audit_semantic_duplicates.py`、`audit_place_polity.py`

## 一、同类型重复

- 同类型同 `name_en` 组：**0**
- `duplicate_titles`：**0**

## 二、台湾 place/polity 收尾

### place 重复合并

保留 `places/taiwan.md`，合并 3 张新书产生的台湾 place 卡：

- `2016-weng-zhuzhong-design-culture-place-058`
- `2019-huang-jianping-bauhaus-visual-design-taiwan-place-028`
- `2021-zhang-jiwen-bauhaus-craft-taiwan-place-024`

### polity 提升

- `2019-...-polity-038` 从占位标题“台湾（ch...）”改为 **日据台湾（Taiwan under Japanese rule）**
- 与既有 `ch36-polity-605` 同名同指，合并到 `ch36-polity-605`
- 保留 `disambiguation`：1895—1945 年日本统治下的台湾殖民地政体；地理区域见 taiwan

### 结果

- place/polity 同名组：10 → **9，全部已修正**
- 台湾 place 卡：4 → **1**

## 三、跨类型同名

- 跨类型同名组：148
- 缺 `disambiguation`：**0**
- 均为不同对象：公司/产品、机构/事件、出版物/概念、作品/事件等

## 四、库状态

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| KU 总数 | 12,820 | **12,816** |
| `duplicate_titles` | 0 | **0** |
| 同类型同 `name_en` 组 | 0 | **0** |
| `cross_type_same_name` | 148 | 148（全部已消歧） |
| place/polity 同名组 | 10 | **9（全部已修正）** |
| relation-index 总边 | 28,929 | **28,921** |
| 孤立单元 | 0 | **0** |
| `title_format` | 629 | 629 |

## 五、验证

- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 12,816/12,816 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0；孤立 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 六、剩余

- 148 组跨类型同名均已消歧，不再合并。
- 629 条标题格式债务，不是重复。
