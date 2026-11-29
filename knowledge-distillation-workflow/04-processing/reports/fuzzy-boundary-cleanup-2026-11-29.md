# 模糊边界清理：留大类、归位小类

> 日期：2026-11-29
> 依据：`fuzzy-boundary-audit-2026-11-29.md` 的 20 组
> 口径：同一实体/概念合并到主类型，另一类以 `sub_type` 记录；不同对象只补消歧。

## 一、合并到主类（13 组）

| 主类 | 合并组 |
|---|---|
| movement | 功能主义、反设计、折衷主义、新古典主义、新现代主义、晚期现代主义、自然主义、后现代主义（term 部分） |
| procedure | 包装设计、室内设计、摄影 |
| genre | 海报 |
| period | 战时共产主义 |

处理：

- 保留主类型卡；
- `sub_type` 追加 `+concept`，记录原 term 小类；
- 吸收 sources/relations/tags/aliases，重定向引用；
- 增加 `disambiguation`：保留主类，原 term 小类已并入。

## 二、保留区分（8 组，补消歧）

| 组 | 区分 |
|---|---|
| 包豪斯 | 学校/机构 vs 出版物 |
| 纽约时报 | 机构 vs 出版物 |
| 文化研究 | 运动 vs 出版物 |
| 后现代主义 | 运动/概念 vs 出版物 |
| 《设计专长》 | 出版物 vs 概念 |
| 《设计参与》 | 出版物 vs 概念 |
| 《编码，解码》 | 出版物 vs 概念 |
| 《工业设计》 | 出版物 vs 概念 |

每张卡都已补 `disambiguation`，互相指向。

## 三、结果

| 指标 | 处理前 | 处理后 |
|---|---:|---:|
| KU 总数 | 9,580 | **9,567** |
| 模糊边界组 | 20 | **8（全部已消歧）** |
| 缺 disambiguation | 20 | **0** |
| `cross_type_same_name` | 113 | **103** |
| relation-index 总边 | 18,122 | **18,095** |
| `title_format` | 546 | 546 |

## 四、验证

- 字段契约错误 0；必填缺失 0；type/目录不匹配 0
- 层级 9,567/9,567 完整
- 关系 broken 0、invalid 0、missing inverse 0、weak 0
- `pre_commit_check` 0；`audit_repo --strict` 0

## 五、说明

- `sub_type` 采用“原小类 + concept”形式，既保留主类型语义，也记录被合并的 term 小类。
- 不同对象的 publication/term 不合并，只补消歧。
- 剩余 8 组均为“出版物 vs 概念/机构”，不是重复。

## 六、文件

- 审计：`04-processing/reports/fuzzy-boundary-audit-2026-11-29.md`
- 脚本：`05-scripts/audit_fuzzy_boundaries.py`
