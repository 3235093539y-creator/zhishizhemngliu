# workflow-copy-manifest.json 说明

该文件是便携副本生成时的 provenance 记录，保留源路径与 SHA-256。

2026-11-11 按《知识蒸馏系统搭建手册》整理后，目录已重命名：

- `04-knowledge` → `03-knowledge`
- `03-processing` → `04-processing`
- `scripts` → `05-scripts`
- `05-outputs` → `06-ui-preview`

因此 manifest 中的旧路径与当前树不再逐一对应，哈希也不再对应当前路径。**不伪造新哈希**；如需新的 provenance，请用 `portable/build_workflow_copy.py` 重新生成 manifest。
