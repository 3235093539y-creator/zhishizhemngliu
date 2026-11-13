# 04-processing/catalog · 分类账

逐对象记录 `admit / reject / pending`，供追溯；下游不读本目录。

- 每条记录至少含：对象名、来源、角色、类型、准入结论、理由、日期。
- `reject` 的对象记 mention 表，不建 KU。
- 本副本当前为空脚手架；来源处理包已在 `04-processing/` 下迁入。
