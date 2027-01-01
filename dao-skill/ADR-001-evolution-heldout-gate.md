# ADR-001：进化协议补「留出集 + 严格提升门」实验规则

日期：2026-09-20

> **状态更新（2026-11-04）**：已采用——「采用后应落的补丁」已落入 `references/evolution-protocol.md`（Holdout Gate And Strict Upgrade Rule 节），随 ADR-003 批次本地提交。

## 决策背景

2026-09-20 调研微软 [SkillOpt](https://github.com/microsoft/SkillOpt)（skill 文本空间优化器），结论是整体不引入（无转录源 / 数据边界 / 基准不匹配 / 与本地优先冲突），但其 sleep 引擎有两处已验证的机制 dao-skill 的进化协议尚缺，值得作为实验规则吸收：

1. **留出集纪律**：验证必须在与「产生本次学习的样本」不相交的任务上做，且同一任务多次独立重放提供对比信号（holdout 与 training 分离）；
2. **严格数值门**：candidate 得分**严格高于** current 才 accept，否则 reject / 隔离。

SkillOpt 实证（`docs/sleep/RESULTS.md`）：同一校准时序、相同候选编辑，**无门** 时优化器采纳「看似合理实则错误」的规则，5 夜从 0.554 崩到 0.026（−52.8pt）；**开门** 全程维持 0.570 不倒（0.0）。门是自进化「安全 / 崩溃」的分界，而非锦上添花。

dao-skill 的 `references/evolution-protocol.md` 已具备：基线捕获、反测 prompt、`full_test / independent_judge / old_vs_new / dry_run` 验证枚举、部署状态（accepted / provisional / quarantined / rejected）与回滚条件。缺的正是上面两点数值判定纪律。

## 前提拆解（第一性原理）

- **不可变事实**：
  - dao-skill 的「学习」定义不可动摇：feedback 必须变成持久规则/引用/示例/脚本/检查才算学习（SKILL.md Non-Negotiables）——本规则只是给这条加判定通道，不改变定义；
  - 留出纪律要成立，必须有可运行的判定信号；dao-skill 现有验证枚举（independent_judge / old_vs_new / full_test）正是现成的留出通道，无需新增执行机制；
  - 协议的状态机（accepted / provisional / quarantined / rejected）与回滚语义已存在，本规则只约束「如何落进这些状态」，不新建状态机。
- **习得惯例**：借用 SkillOpt gate 的术语与判定（`candidate > current` 才 accept，否则 reject）；「dry_run 不升级为独立证据」已是 dao-skill 既有惯例，本规则不推翻它，独立_judge / old_vs_new 才是留出通道。

## 可选方案

1. **方案 A（候选采纳）：协议补一节，作为实验规则** — 在 `references/evolution-protocol.md` 验证节加入「留出集 + 严格提升门」小节：有判定信号时强制 holdout 分离 + 数值门；无判定信号时明示降级并如实标注。单文件改动，可回滚。
2. **方案 B：写进 SKILL.md 作 Non-Negotiable** — 强制力最强，但本仓库技能多为流程/判断型（写作、grilling、obsidian-vault、diagram-design），大多没有可判定的正确性信号；写死强制会让大量进化跑被迫降级，产生仪式噪音。
3. **方案 C：引入 SkillOpt-Sleep 引擎** — 已否决：本机无 `~/.claude` 转录可 harvest（ZCode 环境）、真实后端须把会话摘录发给第三方 provider（违背本地优先）、gate 成立前提是「有可检查正确性信号的重发任务」与本仓库技能形态不匹配。

## 最终选择

✅ **方案 A（候选 ADR：先作实验规则，不强制）**

## 理由

- SkillOpt 的「门开/关」对照是本领域少见的清晰实证，且其结论方向与 dao-skill 已有惯例（dry_run 不算独立证据、无 pass/fail 不部署）一致——新机制补的是**数值判定**，不是范式替换；
- 落地成本最小：只动 `evolution-protocol.md` 一个文件，状态机与验证通道复用现有语义；
- 选候选而非强制：多数技能无判定信号，逐步实证（先在有信号的进化跑上生效）比一步写死更符合 dao-skill「最小证据化改进」的 Non-Negotiable；
- 与上一轮调研结论一致：SkillOpt 的真正增量收敛为这两点，其余机制（harvest/mine/replay 基建、benchmark）不进本仓库。

## 影响

- 正面：dao-skill 进化产出将出现「留出集通过才 accepted」的证据等级，补上主观判断与独立证据之间的空档；多轮实证有效后，本 ADR 可作为升级为强制的依据档案；
- 代价：D/E 流程多一个可选检查项；本 ADR 是候选，不改变当前行为——只有后续实际采用（走 dao-skill 自身 D/E 流程）才生效；
- 回滚：删除本节/恢复 `references/evolution-protocol.md` 即回滚；无外部依赖、无云调用。

## 采用后应落的补丁（供 D/E 执行时参考）

在 `references/evolution-protocol.md` 的「### 8. Validate And Decide」补充：

- 判定信号可用时，验证任务集须与产生学习的轨迹**不相交**（留出集）；
- 同一验证任务做 ≥2 次独立重放取对比信号（防单样本巧合）；
- 通过标准改为数值判定：留出集得分须**严格高于** baseline 才 `accepted`，持平或下降 → `quarantined` / `rejected`。