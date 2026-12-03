# 全库边界模糊 / 含义重复复审报告（2026-12-03）

> 范围：13,830 个 KU
> 输入：`near-duplicate-audit-2026-12-03`（新增）、`semantic-duplicate-audit`、`fuzzy-boundary-audit`
> 复核：同类型 27 对 + 跨类型 216 对 + fuzzy 17 组

## 一、审计口径

此前只按 `name_en` 查重，本轮新增：

- 同类型 `title` / `name_en` / `aliases` 精确同键
- 同类型中文名包含关系（短名 ≥ 2 字且占比 ≥ 50%）
- 同类型英文 token 近似（首 token 相同、Jaccard ≥ 0.8、差 ≤ 1 token）
- 跨类型别名重叠
- 排除 slug 型占位 `name_en`，避免文档 ID 误配

## 二、候选与判定

| 批次 | 候选 | merge | disambiguate | keep |
|---|---:|---:|---:|---:|
| 同类型近义 | 27 | 15 | 11 | 1 |
| 跨类型别名/边界 | 216 | 17 | 15 | 184 |
| **合计** | **243** | **32** | **26** | **185** |

复核后追加 1 组：

- `west-germany-2` / `west-germany-3` 均为西德地理区域，合并为一张 place 卡；西德政体仍由 `west-germany` 承担。

最终合并 **33 张冗余卡**。

## 三、主要合并

- 同类型：HfG Ulm 两种拼写、海德格尔/马丁·海德格尔、两本《平面设计史》、两本 Design History 同名书、1923 包豪斯著作两种题名、FAD 两种名称、1980 年代两张卡、radio/radio set、1923 包豪斯展、里昂两种拼写
- 跨类型：前卫艺术 movement/term、high-tech 三卡收敛、包豪斯理念并入 movement、Bauhaus 运动并入机构主卡、3 组 place、民族志 procedure/term、照相蒙太奇 work/procedure、包豪斯丛书 publication/series、包豪斯舞蹈/风筝节 term/series、BK 展 event/work、通用字体 work/term

## 四、消歧修正

- 新增/补全 26 组双向消歧，涉及 39 张卡
- 修正 5 张卡的错误指向：
  - `harvard-2`：`harvard` → `harvard-university`
  - `west-germany-3`：`west-germany-2` → `west-germany`
  - `east-germany-3`：`east-germany-2` → `east-germany`
  - `west-germany` / `east-germany`：改为政体 ↔ 地理区域的双向说明

## 五、库状态

| 指标 | 复审前 | 复审后 |
|---|---:|---:|
| KU 总数 | 13,830 | **13,797** |
| `duplicate_titles` | 0 | **0** |
| 同类型同 `name_en` 组 | 0 | **0** |
| 同类型近义候选对 | 27 | **11**（均为不同对象） |
| 跨类型同名组 | 162 | **152** |
| 跨类型缺消歧 | 0 | **0** |
| 近义候选缺消歧 | 83 | **0** |
| relation-index 总边 | 31,004 | **30,937** |
| 孤立单元 | 0 | **0** |

## 六、剩余判定

11 对同类型近义候选均判定为不同对象，不合并：

- 艺术中心设计学院 vs 欧洲分院
- 共产党中央委员会 vs 俄国共产党中央委员会
- 国家美术馆 vs 维多利亚国家美术馆
- 理性主义 vs 意大利理性主义
- 19 世纪末 vs 20 世纪末
- 拼贴 vs 历史动机拼贴
- 蒙太奇 vs 照相蒙太奇
- 《时尚芭莎》 vs 《时尚》
- 人类学 vs 消费人类学
- 宣传 vs 宣传海报
- 工业化 vs 建造方法的工业化

## 七、验证

- 字段契约错误 0；层级 13,797/13,797 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0；孤立 0
- `pre_commit_check` 0；`audit_repo --strict` 0
- 新增审计脚本已登记到 `.agents/settings.json`

## 八、文件

- `04-processing/reports/near-duplicate-audit-2026-12-03.md/json`
- `06-runtime/checkpoints/full-duplicate-review-2026-12-03/same-type.jsonl`
- `06-runtime/checkpoints/full-duplicate-review-2026-12-03/cross-type.jsonl`
