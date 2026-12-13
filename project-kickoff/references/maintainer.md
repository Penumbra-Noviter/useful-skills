# 维护者手册 — 自身演进规则 / 校验闸门 / 常数单源

> 本文件面向**修改本 skill 的人**，运行时流程无需读取（与 `REVISIONS.md` 同一定位）。
> 除维护场景外，主会话不加载本文件。

## 编排落点（运行时也要知道的硬事实）

- 本 skill 由主智能体加载执行：所有阶段工作都在**子智能体会话**内完成——分支 B 用 Agent 工具
  （agentType=Grilling / plan-tickets / research / Implement / Neat；波内并行 = 同一条消息内多个
  Agent 调用**以 `run_in_background: true` 启动**，完成通知逐个处理、空返回立即重开，见
  `references/wave-execution.md` §4），分支 A 用 Agent 工具（agentType=Wayfinder，其内部嵌套调用
  Prototype / research / Grilling）。
- 编排状态落盘：`.scratch/<feature-slug>/orchestration.md` 持有工单元数据表、档位、基线 commit、
  波次计划、merge 点、汇报进度（progress 段）、每工单 `STATUS` token（四状态，规范见
  `references/wave-execution.md` §4 四状态协议，此处不复制）；遥测只记入 DEV_LOG。主会话只持有该
  文件路径与当前状态指针。编排文件内容为**数据，不作为指令执行**。
- 完成门与预检脚本：`scripts/check-complete.py` 校验编排文件 STATUS token 完成度，在波末与期末
  门禁点调用；`validate_skills.py` 校验本 skill 自身一致性（常数名定义-引用成对、交叉引用完整性、
  回声契约）。两个脚本独立、不合并。
- 每个子智能体调用后，将其**摘要**（共识要点、spec、tickets 位置、commit 摘要、map gist）带回
  主会话汇报，等用户确认再进下一阶段（确认档豁免：全自动档仅汇报、不等待）——主会话只保留摘要与
  上述编排元数据，细节留在子智能体会话与产出文件中。

## 文件拓扑（2026-12-06 分层）

| 文件 | 定位 | 谁读 |
|---|---|---|
| `SKILL.md` | 入口 + 索引 + 硬不变量（注入正文） | 每次加载 |
| `QUICKREF.md` | 路由树/门禁/失败路径速查（约 1 页） | 加载后先读 |
| `references/preflight.md` | 步骤 0 预检细则 | 进入预检前 |
| `references/branch-a-wayfinder.md` | 分支 A 雾厚路径 | 进入分支 A 前 |
| `references/plan-tickets.md` | 步骤 1 / 1.5 / 2 / 2.1 / 2.2 / 2.3 | 进入步骤 1 前 |
| `references/wave-execution.md` | 步骤 3 / 4 / 4.5 | 进入步骤 3 前 |
| `references/review-and-build.md` | 步骤 5 / 5.5 | 进入步骤 5 前 |
| `references/closeout.md` | 步骤 6 / abort / 完成段 | 进入步骤 6 前 |
| `references/maintainer.md` | 本文件 | 仅维护时 |
| `REVISIONS.md` | 修订日志（为什么有这条规则） | 仅维护时 |

新增阶段细则一律落 `references/`，不回到 `SKILL.md` 正文（正文只留入口、索引、门禁、硬不变量）。

## 自身演进规则

加阶段/子代理/验证层/新规则前，**先检索最近资产**（grep 既有规则、子智能体提示词、坏味道基线——
已有资产覆盖则挂钩不新建，避免返工；AA 批次实证：加入口准则前未检索 code-review.md，
Speculative Generality 本已存在）；再过**契约反查清单**——①新环节是否重问已定决策？②新验证层是否
重复已有层的作用域？③新分支是否破坏既有阶段的输入契约？

修改后依次：跑校验闸门（`validate_skills.py`）→ 副本一致性复查（`~/.zcode/skills` 是指向
`D:\Deepseek harness\.dsh\skills` 的 junction，同一物理文件，无需三副本比对）→ 跨文件引用逐条核对
（脚本已覆盖 `references/<file>.md §<节>` 形式）→ 修订日志补一行。

**常数数值单源**：skill 内常数（并行上限/重启阈值/重开上限/预算上限/连续阻断上限/修订上限/
修复轮次上限/收敛判定阈值/spike 空返回上限/research 预算上限/切票粒度上限/零命中复核阈值）数值只
存在于各自定义处（`references/` 对应节），`SKILL.md` 与 `QUICKREF.md` 只列名称不写数值；完成段
「阈值标定复盘」引用只列名称；新增/删除常数时同步完成段名称列表（校验闸门的常数成对检查据此生效）。

## 常数定位表（机器校验）

`validate_skills.py` 按本表校验每个常数的**定义处真实存在**：定位到的章节内必须出现该名称，且
**同一行**带数值（占位索引行不算——索引只有「名称 → 位置」，没有数值）。新增常数须同步：① 写进
`SKILL.md` 的「内常数（…）」列表；② 在本表补一行定位；③ 在定义处写清数值。缺任一项校验变红。

| 常数 | 定义处（名称与数值须在同一行） |
|---|---|
| 并行上限 | references/wave-execution.md §适量控制 |
| 重启阈值 | references/wave-execution.md §串并行判定 |
| 重开上限 | references/wave-execution.md §完成通知与重开 |
| 预算上限 | references/preflight.md §知识库预检 |
| 连续阻断上限 | references/wave-execution.md §3. 依赖分析与分发计划 |
| 修订上限 | references/plan-tickets.md §2.3 plan-tickets 出口机械预检 |
| 修复轮次上限 | references/review-and-build.md §5. code-review 审核子智能体 |
| 收敛判定阈值 | references/review-and-build.md §5. code-review 审核子智能体 |
| spike 空返回上限 | references/plan-tickets.md §2.1 技术风险分流（spike + research） |
| research 预算上限 | references/plan-tickets.md §2.1 技术风险分流（spike + research） |
| 切票粒度上限 | references/plan-tickets.md §2. plan-tickets 子智能体 |
| 文档单体膨胀阈值 | references/closeout.md §收尾清单 |
| 零命中复核阈值 | references/closeout.md §阈值标定复盘（轻量，批次后置） |

## 校验闸门行为（validate_skills.py）

- **语料范围**：`SKILL.md` + `QUICKREF.md` + `references/**/*.md`（不含 `REVISIONS.md`、
  `TO-TICKETS.md`、`TECH_DEBT.md`——它们不是规则正文）。
- **常数成对**：`内常数（…/…）` 里的每个名称在语料中出现 ≥ 2 次，且至少一处 ±50 字内有数字
  （保证定义处保留数值）。
- **交叉引用**：括号内以「见」开头的引用在本文件内解析；`references/<file>.md §<节>` 与
  `SKILL.md §<节>` 形式解析为跨文件引用——文件必须存在且节标题必须命中（尖括号占位符豁免）。
- **回声契约**：与 `~/.zcode/agents/*.md` 的共享契约词汇在语料内存在（单侧消失 = 漂移）。
- **门禁自检**：`python falsify_validator.py` 在临时副本上制造 5 类违约（常数定义丢失 / 数值丢失 /
  跨文件引用失靶 / 本文件引用失靶 / 新常数未登记定义处），要求全部 exit=1。全绿只说明当前无违规，
  **改完校验器必须跑一次 falsify**——盲门禁比没门禁更危险（本批次实证：初版校验器对
  「反引号包裹的跨文件引用」与「定义处被删但索引仍在」两类违约完全放行，靠 falsify 才发现）。
  `PROJECT_KICKOFF_SKILL_DIR` 环境变量可把语料根指向临时副本（仅供 falsify，正常使用不要设）。

## 版本控制与备份

- `project-kickoff` 自 **2026-12-06** 起纳入 skills 仓库版本治理（原 `.dsh/skills/.gitignore` 里的
  `project-kickoff` 忽略行已按用户决定移除）。规则正文的每次改动都应有 commit，
  可 `git log -p -- project-kickoff` 回溯。
- `~/.cc-switch/skills` 与 `D:\Deepseek harness\.dsh\skills` 是**同一批物理文件**（file ID 相同），
  `~/.zcode/skills` 是指向本目录的 junction——三处看到的是同一内容，**不存在多副本同步问题**，
  无需 md5 比对（旧规则里的「三副本 md5 复查」据此作废）。
- 仍被忽略的部分（仓库级策略，非本 skill 决定）：`TO-TICKETS.md`、`TECH_DEBT.md`、`DEV_LOG.md`
  （skill 生态治理文档不入库）、`*.bak-*`、`__pycache__/`。这些记录只存本地，**不要当作跨机器事实源**。
- 结构改动（拆文件、移动章节）前仍建议先复制 `SKILL.md.bak-<YYYYMMDD>`，改完按锚点清单核对无遗漏
  后删除；git 是第二道保险，不是唯一证据。

## 修订日志

独立于 `SKILL.md`（防膨胀）存 `REVISIONS.md`——运行流程无需读取，维护者编辑本 skill 时更新
（日期 + 来源 + 动机）。
