---
name: engineering
description: "工程开发编排入口。用于需求拆解、规格与工单、单工单或整份规格实现、测试、变更评审（审查 diff、分支或未发版补丁中的缺陷与潜在回归，含先审后修）、故障诊断、合并收尾与交接。默认只做只读信号检查并推荐应显式调用的细分 skill 与区分理由，等待用户调用或确认后再执行。不要把调研、长篇写作、UI 设计或 skill 生态治理的任务拉进本入口。"
---

# Engineering

工程域编排入口。只负责识别阶段、选择执行器和传递已有上下文，不复制执行器的规则。

## 路由

先读取用户指定的文件、规格、工单和当前 git 状态，再按最小必要路径选择执行器。

| 意图或阶段 | 执行器 |
|---|---|
| 需求还模糊，需要拆面、访谈或决定地图 | `product-facets`、`grilling`、`grill-with-docs`、`wayfinder` |
| 已有决定，需要形成规格或工单 | `to-spec`、`to-tickets` |
| 实现单一工单或局部明确需求（即使来自整份规格） | `implement` |
| 按依赖实施整份规格或多张互相关联的工单并联调 | `implement-spec` |
| 先验证设计或测试策略 | `prototype`、`tdd` |
| 只读评审 diff、分支或未发版补丁（找缺陷、行为或性能潜在回归；含先审后修的首阶段） | `code-review` |
| 排查架构摩擦或清理多余抽象 | `improve-codebase-architecture`、`simplify-codebase` |
| 诊断已观测或可复现的运行时故障与性能退化（复现、定位根因） | `diagnosing-bugs` |
| 处理安全边界、领域术语或深模块设计 | `threat-model`、`domain-modeling`、`codebase-design` |
| 处理合并冲突、仓库护栏或专项迁移 | `resolving-merge-conflicts`、`git-guardrails-claude-code`、`migrate-to-shoehorn` |
| 写 PR、补文档或生成练习骨架 | `pr`、`doc-scaffold`、`scaffold-exercises` |
| 任务完成后的复盘、收尾、沉淀或交接 | `retro`、`neat-freak`、`distill-lesson`、`handoff`、`claude-handoff` |

## 执行契约

1. 路由前不要复述执行器的完整手册，也不预先读取或执行子 skill 正文。
2. 仅基于提示词与必要的只读信号（用户指定的文件、规格、工单、git 状态）选定唯一当前阶段执行器，然后按以下格式输出并**停下等待用户显式调用**：
   - **推荐调用**：`/<slug>`（阶段：<一句话阶段>）
   - **为什么选它**：<1 句，结合当前提示词与只读信号>
   - **为什么不是 `<相邻易混 skill>`**：<1 句边界区分>
   - **可直接复制**：`/<slug> <精简后的当前任务>`
   - 末行提示：回复「直接执行」可按推荐读取并执行；若任务跨多阶段，仅推荐当前阻塞阶段，另用 1 行标注后续阶段。
3. 仅当用户已显式点名某个子 skill 或明确回复「直接执行」时，才读取对应目录的 `SKILL.md` 并按其流程执行；不要假设细分 skill 会自动出现在隐式调用列表中。
4. 涉及多个阶段时，先推荐当前阻塞阶段；当前阶段完成后再重新推荐下一阶段。

## 边界

- 需要互联网搜索或用户给出平台名、URL 时，转到 `agent-reach`。
- 需要采集与逆向组合时，转到 `fetchflow`。
- 需要长篇写作时，转到 `writing`。
- 需要网页界面、纸刊或示意图时，转到 `finesse-ui`。
- 需要创建、评估或进化 skill 时，转到 `dao-skill`。
