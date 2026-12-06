# 分支 A — 效果或实现路径雾厚 → Wayfinder + Prototype

> 本文件是 `SKILL.md` 的节点细则（步骤正文）。到达分支 A 前须读本文件全文。

## 分支 A：效果或实现路径雾厚 → Wayfinder + Prototype

**触发条件**：产品预期效果不确定，或实现路径整体雾厚（架构/技术路线定不下来）。区分：实现路径仅**单点**不确定（某技术点能否做到）≠ 雾厚，走分支 B 步骤 2.1 spike，不误入本分支。

**细分：轻雾直接消解，浓雾才拉 wayfinder**——先判断不确定的层次：
- 轻雾——只有一两个开放问题（没见过类似物、一问就清楚；或看一个 prototype 即定）→ 不拉 wayfinder，直接进分支 B 步骤 1，由 Grilling 消解（需看实物时先调一次 Prototype 子智能体）；
- 浓雾——决策多、规模大、路径不可见 → 走 wayfinder（下方步骤）。

先确定"做什么、长什么样"，再回到主线：

1. 调用 **Wayfinder 子智能体**（Agent 工具，agentType=Wayfinder）进入 Chart the map 模式：命名 destination → 广度优先探测 fog → 建 map → 建 decision tickets。
   wayfinder 探测后判定 **no-fog 早退**（路径已清晰、旅程一次会话装得下、无需地图）→ 不发地图，直接回分支 B 步骤 0，门禁 A 视为通过。
2. wayfinder 地图中的 **prototype** 类型 ticket → Wayfinder 子智能体嵌套调用 **Prototype 子智能体**（agentType=Prototype）解决（LOGIC/UI 分支按其系统提示词判断）。
3. wayfinder 地图中的 **research** 类型 ticket → Wayfinder 子智能体嵌套调用 **research 子智能体**（agentType=research）——用于决策依赖的外部事实采集（选型、库现状、最佳实践、开源对标），不等同于实验验证。
4. wayfinder 地图中的 **grilling** 类型 ticket → Wayfinder 子智能体嵌套调用 Grilling 子智能体。
5. 地图完成、路径清晰后，**回到主线**（分支 B 第 0 步起，预检 → Grilling），wayfinder 的 destination/decisions 一并传给 Grilling。

**门禁 A**：wayfinder 地图经用户确认完成后，才允许进入主线（no-fog 早退 = 空地图完成，同样视为通过）。确认档豁免：快速档/全自动档下地图认可并入 Grilling 共识确认（分支 A 折回时 Grilling 只审增量——一次确认覆盖地图 + 共识；若 map 完成时 frontier 已空而跳过 Grilling，则随 plan-tickets 汇报，不单独设门）。Wayfinder 子智能体返回的是摘要（map 位置、tickets 数、Decisions-so-far gist），主会话不持有地图细节。
