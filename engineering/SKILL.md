---
name: engineering
description: "工程开发编排入口。用户要把软件需求变成计划、规格、代码、测试、评审、合并收尾或交接时使用。先判断当前阶段，再读取并执行对应的细分 skill。不要把调研、长篇写作、UI 设计或 skill 生态治理的任务拉进本入口。"
---

# Engineering

工程域编排入口。只负责识别阶段、选择执行器和传递已有上下文，不复制执行器的规则。

## 路由

先读取用户指定的文件、规格、工单和当前 git 状态，再按最小必要路径选择执行器。

| 意图或阶段 | 执行器 |
|---|---|
| 需求还模糊，需要拆面、访谈或决定地图 | `product-facets`、`grilling`、`grill-with-docs`、`wayfinder` |
| 已有决定，需要形成规格或工单 | `to-spec`、`to-tickets` |
| 已批准的规格或工单需要落地 | `implement`、`implement-spec` |
| 先验证设计或测试策略 | `prototype`、`tdd` |
| 评审变更或排查架构摩擦 | `code-review`、`improve-codebase-architecture`、`simplify-codebase` |
| 处理疑难故障、安全边界或领域术语 | `diagnosing-bugs`、`threat-model`、`domain-modeling`、`codebase-design` |
| 处理合并冲突、仓库护栏或专项迁移 | `resolving-merge-conflicts`、`git-guardrails-claude-code`、`migrate-to-shoehorn` |
| 写 PR、补文档或生成练习骨架 | `pr`、`doc-scaffold`、`scaffold-exercises` |
| 任务完成后的复盘、收尾、沉淀或交接 | `retro`、`neat-freak`、`distill-lesson`、`handoff`、`claude-handoff` |

## 执行契约

1. 路由前不要复述执行器的完整手册。
2. 选定执行器后，读取对应目录的 `SKILL.md`，以它的流程为准。
3. 细分 skill 采用按需读取。不要假设它们会自动出现在模型的隐式调用列表中。
4. 用户明确点名某个 skill 时，直接尊重点名并读取它，不重新选择入口。
5. 当前任务跨越多个阶段时，只推进当前阻塞阶段，完成后再重新判断下一阶段。

## 边界

- 需要互联网搜索或用户给出平台名、URL 时，转到 `agent-reach`。
- 需要采集与逆向组合时，转到 `fetchflow`。
- 需要长篇写作时，转到 `writing`。
- 需要网页界面、纸刊或示意图时，转到 `finesse-ui`。
- 需要创建、评估或进化 skill 时，转到 `dao-skill`。
