---
name: nature
description: "科研域编排入口。用户要做文献检索、论文精读、科研写作、审稿回复、统计审查、数据与代码声明、科研绘图、学术 PPT、论文排版、实验日志、专利转写或学科专用研究工作时使用。也用于 research、paper、manuscript、Nature、literature 和 academic workflow 请求。默认只判断科研产物与阶段，推荐应显式调用的 nature-* skill 与区分理由，等待用户调用或确认后再执行。"
---

# Nature

科研域编排入口。只负责判断科研任务的产物、阶段和领域路由，不复制子 skill 的具体规则。

## 路由

先读取用户提供的论文、数据、图表、审稿意见、实验材料和目标期刊信息，再选择最小必要执行器。

### 文献与证据

| 目标 | 执行器 |
|---|---|
| 跨来源检索、MeSH 策略、引用管理或影响力审计 | `nature-academic-search` |
| Nature / CNS 系列支撑文献与 claim-to-source 映射 | `nature-citation` |
| 获取合法全文、CNKI、开放获取或 Supporting Information | `nature-downloader` |
| 多阶段文献发现、评分、阅读和归档流水线 | `nature-literature-pipeline` |
| 核对参考文献字段和来源 | `nature-ref-verifier` |

### 论文理解与翻译

| 目标 | 执行器 |
|---|---|
| 中英文对照、全文阅读、图表和公式对齐 | `nature-reader` |
| 论文精读卡、方法拆解和证据链分析 | `nature-paper-card` |
| 重建作者的问题起点、设计下注和证据边界 | `nature-paper-xray` |
| 英文论文 PDF 逐页翻译为中文 PDF | `nature-paper-trans` |

### 写作、审查与投稿

| 目标 | 执行器 |
|---|---|
| 新写或重构论文、章节和初投稿材料 | `nature-writing` |
| 已有学术文本润色、翻译或压缩 | `nature-polishing` |
| 模拟审稿或投稿前自审 | `nature-reviewer` |
| 审稿回复、修回包和 cover letter | `nature-response` |
| 统计设计、分析和统计报告审查 | `nature-statistics` |
| Data / Code Availability、数据仓库和 FAIR 元数据 | `nature-data` |
| 研究计划、开题报告和科研项目申请 | `nature-proposal-writer`（frontmatter 名 `researchwrite`，ZCode 调用 `/researchwrite`） |
| 社会科学选题、研究问题和主张边界审计 | `nature-social-science` |
| 岩石力学或采矿工程期刊稿件诊断与改写 | `nature-rockmech` |

### 图表、文件与科研记录

| 目标 | 执行器 |
|---|---|
| 科研绘图、多面板图、图形摘要和机制示意图 | `nature-figure` |
| GDSII 布局转可编辑三维器件图 | `nature-gds-figure` |
| 论文或图片重建为可编辑 PowerPoint | `nature-image2ppt` |
| 论文或阅读笔记制作学术 PPT | `nature-paper2ppt` |
| 学术 Markdown 排版为投稿级 Word | `nature-paper2word` |
| 论文或发明材料转中文专利草案 | `nature-paper-to-patent` |
| 图片、语音和文字整理为实验日志 | `nature-experiment-log` |

## 执行契约

1. 默认不预先读取或执行子 skill 正文，也不加载 `nature-shared`。仅根据用户提示词与必要只读信息（目标产物、文件类型、语言、期刊线索）选定唯一当前阶段执行器，按以下格式输出并**停下等待用户显式调用**：
   - **推荐调用**：`/<nature-slug>`（产物/阶段：<一句话>）
   - **为什么选它**：<1 句，结合当前提示词与只读信息>
   - **为什么不是 `<相邻易混 skill>`**：<1 句边界区分>
   - **可直接复制**：`/<nature-slug> <精简后的当前任务>`
   - 末行提示：回复「直接执行」可按推荐读取并执行；跨多阶段任务仅推荐当前阻塞产物，另用 1 行标注后续阶段。
2. 目标期刊、学科和语言不明确且会改变推荐时，先只问会改变路由的最小问题，再给出最终推荐。
3. 仅当用户已显式点名某个 `nature-*` skill 或明确回复「直接执行」时，才读取对应目录的 `SKILL.md` 并执行；执行时如子 skill 引用 `nature-shared`，只读取所需的具体参考文件，不预加载整个共享包。

## 边界

- 通用长篇写作走 `writing`。
- 通用调研与非科研证据任务走 `research-flow`。
- 通用网页界面、示意图或 Office 处理走 `finesse-ui`、`diagram-design` 或 `officecli`。
- 创建、评估或进化 skill 走 `dao-skill`。
