# Doc Scaffold 修订日志

- 2026-12-06 — dao-skill Mode E 返观进化（依据 ctrl 项目 doc-standards 批次真实失败记录）+ 六项修复：
  - **P0-1 绿而漏消除**：`doc_standards_check.py` 的「pre-commit 挂载」检查原为**全文子串匹配**——钩子头部注释逐条列出三道脚本名，删掉真正的调用语句检查仍绿。改为剔除整行注释后再比对。A/B 实证：同一违规（删调用留注释）旧版 exit 0 漏判、新版 exit 1 拦住。
  - **P0-2 存量钩子内联形态**：目标项目常把钩子体内联在 `install-git-hooks.sh` heredoc，只在 `.git/hooks/` 生效、源码树不可见，第三道无处可挂。新增 Workflow 步骤 4.5「存量项目改造」探测表（钩子抽离 / 补挂 / 脚本版本取舍 / 登记补全）+ 「先 4.5 再 4」顺序约束；`install-hooks.bat.template` 补「pre-commit.sh 是钩子体唯一源，禁止内联」契约与缺失即报错。
  - **P0-3 falsify 进完成门**：原完成门只要求「三检查全绿」——绿只证明当前无违规，不证明违规时会红。步骤 5 增加必做反向验证（每道门禁各构造一个应拦违规并确认变红，附最短三例）。
  - **P1-1 能力边界写入 SKILL**：明确三道门禁只覆盖机械层；叙述层缺陷（ADR 正文与修订记录脱节、PROJECT_REFERENCE 越界承载技术细节、跨文档同一事实过期）不在覆盖内，报告须在「已知局限」如实标注，不得因门禁全绿声称文档健康。
  - **P1-2 报告契约扩充**：Output Protocols 增加「存量改造」字段与 falsify 结果列。
  - **P2-1 回滚说明订正**：原文称「本 skill 目录未跟踪、无法 git 回滚」已过期——实际已被 git 跟踪（`git log -- doc-scaffold/` 有历史），改为 git + `D:\tmp` 备份双回滚点；并补记「改完立刻 grep 验证补丁真落盘」的实证（PowerShell `-replace` 的 `$1`/`` `n `` 提前展开会让替换静默失败，本次踩过两次）。
  - 验证：隔离夹具上 F1 基线绿 / F2 未登记根级 .md 红 / F3 删 doc_sync 调用留注释红 / 还原绿；A/B 对照旧版漏判新版拦住。证据级别 E2（真实失败记录 + 隔离复现 + A/B 对照），未在第三方项目重放。

- 2026-09-05 — dao-skill Mode D 评估（78/100 MVP，E2 干跑）+ 六项修复：
  - P1-1 `doc_standards_check.py` 门禁脚本存在性档位自适应（标准档无 CODE_WIKI.md 时豁免 `doc_sync.py` 存在性——模板门禁表可原样复制，无需按档位删行）
  - P1-2 完整档 CODE_WIKI §3 文件树必须引用分发的 `scripts/*.py`（doc_sync files 双向覆盖会要求全部 .py 被引用）
  - P2-① `doc_sync.py --check` 通过时输出「同步 OK」行（与另两道检查的可见性对齐）
  - P2-② 本文件 + SKILL.md「自身回归」命令
  - P2-③ SKILL.md「调用方与交接」声明（project-kickoff 骨架搭建步骤为编排方）
  - P2-④ `pre-commit.sh.template` python/python3 跨平台探测
  - 回归验证：标准档陷阱回归 + 完整档全链路 + 负向测试，详见 SKILL.md「自身回归」
