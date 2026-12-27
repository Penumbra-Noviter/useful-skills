# 文档职责与验证

> 按目标项目实际文件裁剪示例行。未启用关联检查时可省略相应章节。

## 一、文档清单与单一事实来源分配

| 文档 | 角色 | 唯一来源 |
|---|---|---|
| `README.md` | 用户入口 | 使用与导航 |
| `AGENTS.md` | 开发约束 | 项目专属要求 |
| `PROJECT_REFERENCE.md` | 项目事实 | 验收与决策依据 |
| `CODE_WIKI.md` | 技术导览 | 模块与接口说明 |
| `TO-TICKETS.md` | 任务池 | 已立项范围与状态 |
| `TECH_DEBT.md` | 候选池 | 有证据、值得回访的未立项问题 |
| `DEV_LOG.md` | 经验 | 其他产物未解释的失败原因或验证边界 |
| `DOCUMENTATION_STANDARDS.md` | 文档职责 | 文件分工及检查入口 |

## 二、维护

变更历史交给 Git。状态只更新原记录。引用已有决策和实验，避免复写数据。

## 三、验证

按项目约定验证变更，保留失败路径与历史回归保护。

## 四、机械门禁

| 门禁 | 挂载点 | 作用 |
|---|---|---|
| `scripts/pool_cleanup_check.py` | pre-commit | 任务池状态 |
| `scripts/doc_sync.py` | pre-commit | 机械标记与引用 |
| `scripts/doc_standards_check.py` | pre-commit | 登记与挂载 |
