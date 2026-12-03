# 来源登记：2020-margolin-whd1-frontmatter

## 基本信息

- **doc_id**：`2020-margolin-whd1-frontmatter`
- **来源类型**：书籍前置部分（MinerU OCR 解析文本）
- **语言**：中文（简体）
- **登记日期**：2026-11-10
- **原始解析位置**：`/Users/guoyun/Desktop/知识元分析/文献仓库/02识别结果/01_世界设计史I/`

## 引用条目（Chicago 17th，中文）

维克多·马格林：《世界设计史》第一卷，王树良统稿，李砚祖主编，南京：江苏凤凰美术出版社，2020年。前置部分：目录、主编序（李砚祖）、作者序（马格林，汪芸译）、总论、个人附记、译后记（王树良）。

Margolin, Victor. *World History of Design*. London: Bloomsbury Academic, 2015. 中译本：维克多·马格林《世界设计史》，南京：江苏凤凰美术出版社，2020年。

## 资产清单

| 仓库文件 | 原始文件 | 内容 |
|---|---|---|
| `toc.md` | `1目录/1目录.md` | 卷一目录（OCR 表格，含识别噪声） |
| `preface.md` | `2主编序作者序/2主编序作者序.md` | 主编序（李砚祖，2020年5月清华园）+ 作者序（马格林，2019年6月，汪芸译） |
| `general-introduction.md` | `3总论/3总论.md` | 总论：设计史学科、方法论问题 |
| `personal-afterword.md` | `4个人附记/4个人附记.md` | 个人附记：成书过程、世界设计史研究、卷一导论性叙述 |
| `translator-afterword.md` | `译后记/译后记.md` | 译后记（王树良，2020年初春）：翻译分工与致谢 |

## 边界说明

1. 本包只覆盖《世界设计史》第一卷前置部分，不含第1–19章正文；正文将按后续 ingest 包登记。
2. 文本由 MinerU（VLM 模式，OCR 语言 ch）解析生成，存在 OCR 噪声（尤其 `toc.md` 的表格结构）；语义裁决以 Agent 完整阅读为准。
3. `02-sources/` 只追加不改写；来源版本指纹见 `04-processing/2020-margolin-whd1-frontmatter/manifest.json`。
