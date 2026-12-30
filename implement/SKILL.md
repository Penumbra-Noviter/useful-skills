---
name: implement
description: "Implement a single ticket or scoped change from an existing plan or spec."
disable-model-invocation: true
---

Implement only the requested single ticket or scoped change. Resolve references through the existing local plan or tracker. For an entire spec with interdependent tickets, use `implement-spec`. Ask about ambiguities only when they affect the outcome. For a defect, reproduce it first. Use `tdd` at the relevant public boundary.

## 栈级坑（Resource Guide）

涉及 FastAPI / SQLAlchemy / Pydantic v2 / PySide6 实现时，先读 `references/stack-pitfalls.md`——从知识库蒸馏的实现期反复踩坑清单（枚举值存取、response_model 序列化、静态挂载顺序、Qt block 范围、主题双消费者、替身 sys.modules 缓存等），每条给「反模式 → 正解 → 验证点」。别凭训练记忆重踩这些坑。

## 交付标准

### 测试诚实协议
报告实际命令和结果。失败须定位或说明，不得靠弱化断言或反复重试换取通过。只在编排、审计或恢复需要时保留单独证据。

### 四状态报告
参加波次编排时按以下状态返回。独立任务直接报告结果。

| 状态 | 含义 | 后续动作 |
|---|---|---|
| `DONE` | 正常完成，验收标准满足 | 进波末合并 |
| `DONE_WITH_CONCERNS` | 功能完成，但留有非阻断性顾虑 | 顾虑记入 progress 段，照常合并 |
| `NEEDS_CONTEXT` | 上下文耗尽或推理质量下降，无法完成剩余工作 | 触发交接摘要，按链中重启点机制接续 |
| `BLOCKED` | 遇到无法解决的阻塞（依赖冲突、环境问题、设计矛盾） | 禁止同模型重试，升级更强模型/新实现者 |

`BLOCKED` 状态下禁止同模型直接重试——升级模型档位或换新实现者，按「已定前提不得重开」声明接续。

## 执行

按仓库要求运行类型检查、受影响测试和关键路径。高风险扩大回归。对照需求、约束和反例自审。需要独立评审时由编排方统一安排，独立执行时按风险调用 code-review。只修复范围内的真实问题并复测。按仓库约定提交本次改动。
