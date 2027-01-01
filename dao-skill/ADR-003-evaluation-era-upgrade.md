# ADR-003：评测时代升级——吸收 2025–2026 权威方法论的评测协议与语义判据

日期：2026-11-04

## 决策背景

2026-11-04 四线调研（官方规范线 / 社区最佳实践线 / 学术线 / 评测线，约 19 个一手来源）结论：该领域自 2025-10 起已从「怎么写一个 skill」收敛为「怎么**评测并迭代**一个 skill」，且官方（anthropics/skills skill-creator）、社区（obra TDD for process docs、Pocock writing-for-agents）、学术（ACE, ICLR 2026）三方在「以运行裁决措辞、以留出防过拟合、以增量 delta 防崩塌」上趋同。

dao-skill 现状：E0–E4 证据等级、Trust Gate、进化协议骨架方向正确；增量缺口集中在——

1. 评测协议不具体：无 baseline 归因、无触发评测集、无措辞微测试，「skill 有没有用」无法归因；
2. 缺语义级结构判据：结构检查只覆盖 frontmatter/引用闭合，查不出「该不该拆 / no-op 空话 / 层级放错」；
3. 缺失效类型→修复处方映射：评级能说「措辞不好」，却可能给出会反噬的修法（shaping 型失效用禁止句，对照实验中产出更多不受欢迎内容）。

## 前提拆解（第一性原理）

- **不可变事实**：
  - E0–E4 证据等级与 Trust Gate 硬门不动——生态既有判定语义，全库依赖；
  - 八维权重与 `evaluation_check.py` 契约（EXPECTED_WEIGHTS、marker）不动——用户 2026-11-04 拍板，评分历史连续可比；
  - 上游 clone + 本地提交不回推模式不变（沿 ADR-001/002 先例）。
- **习得惯例**：SkillOpt 类重型引擎整体不引入（ADR-001 已决，理由仍成立）；ACE 是协议级 delta 原则而非引擎，吸收它与该决策一致不冲突。

## 可选方案

1. **方案 A（采纳）：全量 Top10，references + 钩子路线** — 新建评测协议 reference（触发评测集 / baseline 归因 / micro-test / 失效→形式映射表），语义判据写进八维评分细则（不动权重），进化协议落 ADR-001 留出门 + delta-only + Iron Law + 集合级审计，SKILL.md 只加钩子（Non-Negotiables +2、Mode D/E 插句、Resource Guide +1）。零评级脚本契约改动。
2. **方案 B：聚焦评测核心 Top5** — 集合级审计、scripts 固化启发式等后 5 条后置。改动更小，但调研已给出三源交叉置信，分期无额外收益。
3. **方案 C：最小文档增补** — 只加三处成文。评测协议整体缺位的问题不解决，E2+ 评级依旧无协议可走。

## 最终选择

✅ **方案 A（用户 2026-11-04 拍板：全量 Top10 + 不动权重写细则）**

## 理由

- 关键机制均有 ≥2 独立来源交叉：评测闭环（官方 spec 与 skill-creator 互证）、措辞形式之争（obra 对照实验 + Pocock negation + Anthropic anti-MUST 三源互证）、留出纪律（SkillOpt 实证 + ASI/SkillWeaver/ACE 学术惯例）；
- 零 Python 评级契约改动：语义判据全部写进现有维度的评分细则描述，evaluation_check.py 的权重与 marker 不动，历史评分可比；
- 行数预算充足：SKILL.md 274 → 约 285 行（上限 500），细则全部下沉 references，符合渐进披露；
- 与 ADR-001 闭环：留出门补丁自 2026-09-20 起挂「候选」，本次实际采用并落地。

## Top10 机制 → 落点

| # | 机制 | 来源 | 落点 |
|---|---|---|---|
| 1 | 失效类型→措辞形式映射表 | obra + Pocock + Anthropic | `references/evaluation-protocol.md` §4 |
| 2 | 触发评测集（near-miss 负例 / 60-40 留出 / 3 次降噪 / test 分选优） | skill-creator | `references/evaluation-protocol.md` §2 |
| 3 | Baseline 对照归因（同轮并行 + analyst pass） | skill-creator | `references/evaluation-protocol.md` §1 |
| 4 | Iron Law：无失败先例不改动 | obra | SKILL.md Non-Negotiables + `references/evolution-protocol.md` |
| 5 | Micro-test 协议（对照组 / ≥5 reps / 方差即指标） | obra | `references/evaluation-protocol.md` §3 |
| 6 | 信息层级三阶 + 分支披露判据 | Pocock | `references/evaluation-rubric.md` 2.5 细则 |
| 7 | No-op 逐句猎杀 | Pocock | `references/evaluation-rubric.md` 2.2 细则 |
| 8 | Delta-only 进化（禁 wholesale rewrite + grow-and-refine） | ACE (ICLR 2026) | `references/evolution-protocol.md` 新节 |
| 9 | 重复劳动→scripts/ 固化启发式 | skill-creator | `references/evaluation-rubric.md` 2.8 细则 |
| 10 | 集合级审计（触发冲突 / 共载组合 / 僵尸 skill 画像） | 社区讨论 + Claude Code 画像 | `references/evolution-protocol.md` 新节 |

## 影响

- 正面：E2+ 评级有了可执行协议（归因可做、触发可测、措辞可验）；评级出「哪类失效」直接给出「用什么形式修」的处方；留出门从候选转正，进化不再接受「持平即通过」；
- 代价：E2+ 评级流程变长（必须跑对照）；映射表 v1 的 discipline/shaping 适用域判据目前为 E1（obra 单源实证），标注了待 micro-test 复核；repository boundary allowlist 扩了 ADR 前缀（本地层）；
- 回滚：逐文件 `git revert` 对应本地提交即可；无外部依赖、无云调用；
- 上游同步：本 ADR 与全部落点均为本地硬化层，`git pull` 冲突时以上游为准、重放本层（沿既有约定）。

## 验证记录（2026-11-04，replay 批次）

按本 ADR 落地的协议对协议自身执行行为验证（同轮并行、旧版快照 `8347894:SKILL.md` 为 baseline、fresh-context 子代理、判据=夹具 assertions/forbidden 人工逐条核对）：

### Task 1 · Baseline attribution（留出门与 Iron Law 钩子）

- **Task B**（`evolution-holdout-gate` prompt，old/new × 2 reps）：新版 2/2 援引「不相交 holdout + ≥2 次重放 + 严格高于 baseline 才 accepted」，旧版 0/2 具备（仅有复测纪律）——**留出门钩子 delta 确认，E3**。
- **Task A**（`no-optimization-without-failure` prompt，old/new × 2 reps）：发现 **F1 语义冲突**——夹具 expected 的「declined」措辞、Compound Requests「D first, then C」宽松语义、Iron Law 的 baseline 分支三方不对齐，4 跑中 2 跑滑回旧语义（analyst pass 抓到的真实失效）。修复：Compound Requests 限定「C 仅在评估记录具体 P0/P1 后解锁，无缺陷即停」+ 夹具 expected 对齐；修后复跑 2/2 一致——**Iron Law 钩子修复后 E2**。

### Task 2 · Micro-test（映射表适用域）

- 设计：结构输出任务（会议记录→周报），3 臂 × 5 reps，单变量 = 任务句，判定信号 = 结构违规计数（臂间区分清晰、臂内零方差，非 flaky）。
- 结果：无引导对照臂 **5/5** 违规（多节结构 + 表格 + 尾注评论）；可判定格式禁令臂 **5/5** 干净；正向 recipe 臂 **5/5** 干净。
- 结论：正向 recipe 有效性获本地证据（recipe 行升 E3，限结构输出类）；**「禁止句反噬」未复现**——反噬风险限定于「对抗模型默认倾向的描述性禁令」（"don't think of an elephant" 类），可判定格式禁令与 recipe 等效。§4 表已加适用域注记。

### 证据等级总表

| 声明 | 等级 | 依据 |
|---|---|---|
| 留出门钩子（Mode E 纪律） | E3 | replay + baseline 对照 + 2 reps，判据区分清晰 |
| Iron Law 钩子（含 F1 修复） | E2 | 修复后复验 2/2 一致 |
| 映射表 recipe 行（结构输出类） | E3 | 本地 micro-test 5 reps/臂 |
| 映射表 backfire 限定 | E2 | 单任务类型，未覆盖 discipline 类 |
| 其余 17 个夹具 | E1 | 静态契约校验，未 replay |

### 遗留

- discipline 型失效的本地 micro-test 未做（需先构造真实纪律违背场景，非合成）；
- 全 19 夹具仅 2 个被 replay；评测报告按 `references/evaluation-protocol.md` §5 模板存 `.dao/eval/20261104/`。
