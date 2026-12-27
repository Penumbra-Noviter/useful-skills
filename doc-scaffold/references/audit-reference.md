# 文档审计参考

优先复用已有载体。参考项目只提供结构示例。按目标项目的读者、维护责任和实际入口选择文档。职责示例见 [规范模板](standards-template.md)。

## 检查兼容性

以下为内置脚本的使用前提，已有项目以本地实现为准。

- `scripts/pool_cleanup_check.py` 检查任务池和候选池，先核对文件名、表头及状态。无任务池时无需引入。
- `scripts/doc_sync.py` 面向采用对应机械标记的 CODE_WIKI。检查测试收集和文件引用范围，保留项目定制。
- `scripts/doc_standards_check.py` 依赖根目录登记、模板第一及第四节的精确标题和 `scripts/pre-commit.sh` 对三项检查的调用。仅做职责登记时无需启用它。
- `scripts/pre-commit.sh.template` 与 `scripts/install-hooks.bat.template` 供明确要求配套门禁时参考。钩子会调用任务池和总表检查，有 CODE_WIKI 且能导入 pytest 时才跑同步。先核实工具和路径，跳过的检查不能算通过。
- 如采用显式文件登记，同步新文件引用。若已自动扫描，核验扫描范围即可。
