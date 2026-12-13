# 步骤 0 — 开工预检 + 前置条件检查（preflight）

> 本文件是 `SKILL.md` 的节点细则。进入分支 B 主线前须读本文件全文（主会话执行）。

## 0. 开工预检 + 前置条件检查（preflight）

主会话执行，遵循全局 AGENTS.md §3.5 知识库闭环。

### 知识库预检

按知识库 `"D:\Desktop\knowledge base\demo"` 的 `模板/项目预检模板.md` 执行。
**最先读** `项目/<项目名>/persona.md`（L3 画像），再两级加载经验笔记：先扫摘要
（`path:经验 project:"<注册表项目名>"`，逐条读 `summary:` 判断相关性），只精读标记
相关的笔记；守卫反查 `path:经验 project:"<项目名>" -summary:*` 应为空（缺摘要的笔记
会漏读，先补再开工）；预算上限：单次预检注入 ≤ 5 条笔记 / ≤ 1000 字，超出部分只带
摘要。精读清单记入 `DEV_LOG.md` 一行（召回轨迹；轻量模式项目无 DEV_LOG → 记入 .scratch 预检记录）。

### 工程 preflight

`git rev-parse HEAD`（基线可记录）、测试框架存在性（pytest / 等价物）、`git worktree` 可用性、
主分支存在。任一项不满足 → **显式降级**：本流程并行段全部改串行（worktree 不可用走既有降级路径；
无测试框架则先补最小测试骨架，或与用户确认验收方式）。

**门禁守卫位置（2026-12-06）**：记录机械门禁的落地位置——本地 pre-commit hook / 远端 CI / 两者。
**只有本地 hook = 软门禁**：可被 `git commit --no-verify` 绕过、换机器即失效、无法约束他人。
仅本地时须记一条降级项，并在完成段汇报中带出，**不得据此宣称「已有持续门禁」**；有条件时优先把
同一套命令搬进 CI（命令不重写，直接调既有钩子体脚本，避免双份实现漂移）。

**依赖健康（2026-12-06）**：锁定文件存在性（`requirements*.txt` / `pyproject`+lock / `package-lock.json`）
与漏洞扫描可用性（`pip-audit` / `osv-scanner` / `npm audit`）。缺失 → 记降级项随交付汇报，
**不阻断**（个人项目属可选面）；仅在项目对外分发或引入新第三方依赖时升为必做。

### 技术债预检

任务池与候选池分离读取——**预检只读 TO-TICKETS.md / TICKETS.md 活跃工单**（自动认领为任务范围）；
`TECH_DEBT.md`（技术债候选区，条目带 编号 + 来源 + 强度 + 状态 + 归属方向）**不自动进入认领**，
仅当本批要消费候选时随预检记录带入 Grilling——上轮非阻断发现的消费入口（落盘条款见步骤 5）。

强度消费规则：**Strong → 必入工单清单；Worth exploring → 入候选由 Grilling 拍板（做/关闭）；
Speculative → 可关闭，关闭须「git grep 复核现状仍成立」一句话理由**（审计快照复核惯例）。

消费 = 显式「立项」（候选区取出 → 转入 TO-TICKETS.md 活跃工单）；
**低门槛可自动立项类型（2026-10-03 初设 / 2026-10-03 护栏修正**：借鉴 Bob「把高耗时低价值清理任务交 Agent」**）**：
仅**「变异测试补漏」**可凭类型标签自动立项——须锚定既有机制症状（上次周期体检 / 突变抽查记录的
**真实漏测点**；强度 Worth exploring 及以上 → 默认进工单清单，确认在 plan-tickets/分发计划门禁处
完成（全自动档并入最终交付认可），免一轮 Grilling 访谈）；
**「复杂度重构 / CRAP 修复」不凭类型标签自动立项**——本流水线**不定义 CRAP 值、且拒绝泛化复杂度
分数做门禁**（见步骤 0 架构约束工具「复杂度分数易被 Goodhart 化，不做」），此类须附**既有机制实测
症状**（import-linter/dependency-cruiser 违规项、突变抽查漏测、覆盖率为 0 的高风险路径）才可自动
立项，否则退回 Grilling 判「值不值得做」（复杂度类重构的方向/价值判断是 Grilling 的真实职责，
不在类型标签上豁免）；Speculative 类不随类型豁免，维持可关闭（grep 复核）。

多 session 防污染：不同 session 写不同文件（候选写入 TECH_DEBT.md，任务状态变更写 TO-TICKETS.md），
条目立项时声明归属方向，session 只认领匹配方向条目。不读则落盘白落；条目不随会话消失，
未立项条目保留原位。

### 先搜开源预检

立项前默认先问「是否已有成熟现成方案」——查**已知轮子清单**：项目仓库既有 assets（既有实现/依赖，
grep 核对）、领域已知轮子清单（re-toolchain 的 toolchain-map.md / awesome-osint-arsenal 仓库，
按项目领域相关时查）、技术债候选中的复用候选。清单命中 → 作为**复用候选**带入 Grilling 拍板；
清单未命中但判断可能有成熟开源方案 → 记入预检记录，由 Grilling 决定是否派 research 子智能体定向
调研（选型、库现状、开源对标，见 `references/plan-tickets.md` §2.1）——把「默认从零自研」变成需显式
决策的例外。产出并入预检记录；**轻量模式项目豁免**（见 SKILL.md「第一步：路由决策」第 5 项）。

### 交付形态确认

与用户确认交付形态——a) 源码跑通（默认，4.5 运行态冒烟即交付验证）；b) 打包产物（打包矩阵与工具
按全局 AGENTS.md，矩阵内容以 AGENTS.md 为唯一来源此处不复制，构建流程见 `references/review-and-build.md` §5.5）；
c) 发布（部署，按项目既有发布流程执行）。记入预检记录，步骤 5.5 按形态执行。
确认档豁免：全自动档默认 a) 仅汇报，b)/c) 形态并入最终交付认可时一并确认（不新增中期门禁）。

### 骨架检查/搭建

全新项目（git 无历史或用户确认）→ 先建最小骨架作为第 0 号前置项：README（一句话定位 + 怎么跑 +
技术栈）、.gitignore（语言惯例 + 密钥/缓存）、打包配置（pyproject.toml / package.json）、测试骨架
（最小用例）、TO-TICKETS.md 与 DEV_LOG.md 初始文件（轻量模式项目：不建后两者，见 SKILL.md「第一步：
路由决策」第 5 项）；已有项目 → 核对骨架要素，缺失补最小版。

**文档体系与机械门禁（标准档/完整档项目必做，轻量模式豁免）**：调 `doc-scaffold` skill
（`target` = 项目目录，`reference` 可选）落地文档档位判定、核心文档补建、`DOCUMENTATION_STANDARDS.md`
规范总表与三道 pre-commit 门禁（pool_cleanup / doc_sync / doc_standards）。存量项目按 doc-scaffold
步骤 4.5 处理接口不一致（钩子体内联在安装器 heredoc、脚本版本差异、登记表缺项）。

**完成判据 = 三道门禁各做过一次 falsify 并确认变红**（全绿只说明当前无违规，不说明违规时会红），
且 `sh .git/hooks/pre-commit` EXIT=0。产出记入预检记录（档位、存量改造项、falsify 结果）。

**能力边界**：三道门禁只覆盖机械层；叙述层缺陷（ADR 正文与自身修订记录脱节、PROJECT_REFERENCE
越界承载技术细节、跨文档同一事实过期）不在其覆盖内，由步骤 5 code-review 的 Standards 轴与收尾
Neat 核对承接。

### 架构约束工具

（P1-4 落地，2026-09-20，Fowler maintainability sensors 的机械落地）长期演进项目（标准档）在骨架
阶段可选启用——Python/FastAPI 用 **import-linter**（import contracts 固化分层：routes → application →
domain → infrastructure 方向，禁止跨模块内部 import）、Vanilla JS/ESM 用 **dependency-cruiser**
（`forbidden` 规则禁循环依赖与越层导入），**只机械禁止两类：跨模块导入内部实现、循环依赖；不做泛化
复杂度分数**（复杂度分数易被 Goodhart 化，不做）。启用后作为 diff 越界硬检查的机械依据（对应全局
AGENTS.md 变更出口门第 5 项「跨模块内部 import」越界判定）：违规 = 硬错误，派回修复。轻量模式项目
豁免（AGENTS.md 先搜开源预检同豁免口径）。

### 产出

预检记录（persona 要点、经验精读清单、preflight 结果、技术债候选区清单/待消费候选），主会话持有，
作为后续 Grilling 与分发计划的输入。
