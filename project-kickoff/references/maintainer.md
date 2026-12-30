# 维护者手册 — 自身演进规则 / 校验闸门 / 常数单源

> 本文件面向**修改本 skill 的人**，运行时流程无需读取（与 `REVISIONS.md` 同一定位）。
> 除维护场景外，主会话不加载本文件。

## 编排落点

以 `SKILL.md` 为入口，只有使用波次时才应用 `references/wave-execution.md` 的隔离、STATUS 和完成检查。维护时区分运行规则与修订历史。

## 文件拓扑（2026-12-06 分层）

| 文件 | 定位 | 谁读 |
|---|---|---|
| `SKILL.md` | 入口 + 索引 + 硬不变量（注入正文） | 每次加载 |
| `QUICKREF.md` | 路由与故障速查 | 按需 |
| `references/preflight.md` | 步骤 0 预检细则 | 进入预检前 |
| `references/branch-a-wayfinder.md` | 分支 A 雾厚路径 | 进入分支 A 前 |
| `references/plan-tickets.md` | 步骤 1 / 1.5 / 2 / 2.1 / 2.2 / 2.3 | 进入步骤 1 前 |
| `references/wave-execution.md` | 步骤 3 / 4 / 4.5 | 进入步骤 3 前 |
| `references/review-and-build.md` | 步骤 5 / 5.5 | 进入步骤 5 前 |
| `references/closeout.md` | 步骤 6 / abort / 完成段 | 进入步骤 6 前 |
| `references/maintainer.md` | 本文件 | 仅维护时 |
| `REVISIONS.md` | 修订日志（为什么有这条规则） | 仅维护时 |
| `scripts/kickoff-gate.py` | 运行时门禁入口：route / record / check | 钩子、CI、维护时 |
| `scripts/check-complete.py` / `scripts/check-manifest.py` | 底层 STATUS 与清单结构检查（被 gate 复用） | gate 或单独调用时 |

新增阶段细则一律落 `references/`，不回到 `SKILL.md` 正文（正文只留入口、索引、门禁、硬不变量）。

## 自身演进规则

加阶段/子代理/验证层/新规则前，**先检索最近资产**（grep 既有规则、子智能体提示词、坏味道基线——
已有资产覆盖则挂钩不新建，避免返工；AA 批次实证：加入口准则前未检索 code-review.md，
Speculative Generality 本已存在）；再过**契约反查清单**——①新环节是否重问已定决策？②新验证层是否
重复已有层的作用域？③新分支是否破坏既有阶段的输入契约？

修改后核对实际入口、跨文件引用与代理契约，按下方规则运行校验和反向用例，在修订日志补一行。

常数数值只在下表指向的章节维护，改名或移除时同步入口列表和速查引用。

## 常数定位表（机器校验）

`validate_skills.py` 按本表校验每个常数的**定义处真实存在**：定位到的章节内必须出现该名称，且
**同一行**带数值（占位索引行不算——索引只有「名称 → 位置」，没有数值）。新增常数须同步：① 写进
`SKILL.md` 的「内常数（…）」列表；② 在本表补一行定位；③ 在定义处写清数值。缺任一项校验变红。

| 常数 | 定义处（名称与数值须在同一行） |
|---|---|
| 并行上限 | references/wave-execution.md §适量控制 |
| 重启阈值 | references/wave-execution.md §串并行判定 |
| 重开上限 | references/wave-execution.md §完成通知与重开 |
| 连续阻断上限 | references/wave-execution.md §3. 依赖分析与分发计划 |
| 修订上限 | references/plan-tickets.md §2.3 plan-tickets 出口机械预检 |
| 修复轮次上限 | references/review-and-build.md §5. code-review 审核子智能体 |
| 收敛判定阈值 | references/review-and-build.md §5. code-review 审核子智能体 |
| spike 空返回上限 | references/plan-tickets.md §2.1 技术风险分流（spike + research） |
| research 预算上限 | references/plan-tickets.md §2.1 技术风险分流（spike + research） |

## 校验闸门行为（validate_skills.py）

- **语料范围**：`SKILL.md` + `QUICKREF.md` + `references/**/*.md`（不含 `REVISIONS.md`、
  `TO-TICKETS.md`、`TECH_DEBT.md`——它们不是规则正文）。
- **常数成对**：`内常数（…/…）` 里的每个名称在语料中出现 ≥ 2 次，且至少一处 ±50 字内有数字
  （保证定义处保留数值）。
- **交叉引用**：括号内以「见」开头的引用在本文件内解析；`references/<file>.md §<节>` 与
  `SKILL.md §<节>` 形式解析为跨文件引用——文件必须存在且节标题必须命中（尖括号占位符豁免）。
- **工序硬规则结构**（2026-12-31 事故后加入）：`SKILL.md` / `preflight.md` /
  `wave-execution.md` / `review-and-build.md` / `closeout.md` / `QUICKREF.md` 里的关键标记（硬规则标题、
  批次清单、路由判据、独立复核触发、工序三问、工序证据、验证单元纪律、评审前清理、真实产物、kickoff-gate）
  必须存在。缺任一 = 流程重新变成「可跳过」，校验变红；防的是「删掉规则后一切仍绿」——本次事故的
  规则此前正是散文，无任何守卫。
- **回声契约**：与 `~/.zcode/agents/*.md` 的共享契约词汇在语料内存在（单侧消失 = 漂移）。
- **运行时门禁自检**：`scripts/kickoff-gate.py --self-test` 覆盖路由、清单阶段、证据收据、过期证据、占位符与非法 STATUS 的正反例；新增或改动 gate 必须跑它。`validate_skills.py` 只保护规则文本，**不证明模型运行时执行**；运行时执行靠 gate 的退出码与证据收据。
- **门禁自检**：`python falsify_validator.py` 在临时副本上制造 6 类违约（常数定义丢失 / 数值丢失 /
  跨文件引用失靶 / 本文件引用失靶 / 新常数未登记定义处 / 工序硬规则结构缺失），要求全部 exit=1。全绿只说明当前无违规，
  **改完校验器必须跑一次 falsify**——盲门禁比没门禁更危险（本批次实证：初版校验器对
  「反引号包裹的跨文件引用」与「定义处被删但索引仍在」两类违约完全放行，靠 falsify 才发现）。
  `PROJECT_KICKOFF_SKILL_DIR` 环境变量可把语料根指向临时副本（仅供 falsify，正常使用不要设）。

## 版本控制与备份

- `project-kickoff` 自 **2026-12-06** 起纳入 skills 仓库版本治理（原 `.dsh/skills/.gitignore` 里的
  `project-kickoff` 忽略行已按用户决定移除）。规则正文的每次改动都应有 commit，
  可 `git log -p -- project-kickoff` 回溯。
- 在当前技能 Git 仓库维护。其他入口先检查链接目标，避免按旧路径覆盖不同副本。
- 仍被忽略的部分（仓库级策略，非本 skill 决定）：`TO-TICKETS.md`、`TECH_DEBT.md`、`DEV_LOG.md`
  （skill 生态治理文档不入库）、`*.bak-*`、`__pycache__/`。这些记录只存本地，**不要当作跨机器事实源**。
- 结构改动（拆文件、移动章节）前仍建议先复制 `SKILL.md.bak-<YYYYMMDD>`，改完按锚点清单核对无遗漏
  后删除；git 是第二道保险，不是唯一证据。

## 修订日志

独立于 `SKILL.md`（防膨胀）存 `REVISIONS.md`——运行流程无需读取，维护者编辑本 skill 时更新
（日期 + 来源 + 动机）。
