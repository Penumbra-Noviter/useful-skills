# useful-skills

个人技能库。各技能以 `SKILL.md` 描述适用条件，按需引用 `references/`、`scripts/` 和 `examples/`。

## 快速开始

```bash
git clone https://github.com/Penumbra-Noviter/useful-skills.git
# 把各 skill 目录放进你的 agent skills 目录（如 ~/.claude/skills/），或用符号链接
# zcode 环境的实际指向：D:\Deepseek harness\.dsh\skills
```

> `project-kickoff` 与 `dao-skill` 随仓库分发。其余外部安装项（`universal-exam-cram-coach`、`reverse-engineer-anything`）见 `PROVENANCE.md` 的入库范围。

不知道怎么用哪个技能时，直接问 **`/ask-matt`** ——它是全库的动态路由器（`disable-model-invocation`，用户手动触发），按「要做的事」路由到正确 skill 或流程。

## 生态总览（10 域）

下表按用途分组，插件能力以当前宿主实际提供的工具为准。

### 域 0 · Skill 生态自治

| Skill | 用途 |
|---|---|
| `ask-matt` | 全库动态路由器——不知道该用哪个 skill 时先问它 |
| `vibehub` | Vibe Coding 时把口语描述翻译成准确术语 |
| `dao-skill` | 设计/审计/优化/进化 skill 的元设计器 |
| `skill-authoring` | 编写、结构化、打包 SKILL.md / AGENTS.md 等 agent 文档 |
| `cangjie-skill` | 拆书/蒸馏长内容（书/视频/播客/课程）→ 一组可执行 skill |
| `simple-logic` | 《简单的逻辑学》能力卡（9 张：谬误识别/论证评定/事实确认/沟通清晰化/因果分析…），cangjie-tools 生成；Falsify 评审与对抗性自检的具名检查表执行层 |

### 域 1 · 立项与规划

| Skill | 用途 |
|---|---|
| `product-facets` | 立项时推导正交「面」（功能/UI/责任/安全/发布/运维…），逐面设计校验 |
| `grilling` | 对计划/想法做压力测试 |
| `grill-me` | 无状态访谈包装，打磨计划或设计 |
| `grill-with-docs` | 同 grill-me，顺带产出 ADR 与术语表 |
| `loop-me` | 关于工作流 spec 的访谈（限定工作区内） |
| `to-questionnaire` | 自己答不完的决策 → 转成给别人的问卷 |
| `to-spec` | 按请求整理规格，发布需授权 |
| `to-tickets` | 把计划/spec 拆成带阻塞边的工单 |
| `wayfinder` | 超大工程 → 画成决策 tickets 地图逐个攻破 |
| `project-kickoff` | 一句话工程目标 → 按风险选择共识、spec、实现、评审和收尾阶段 |
| `doc-scaffold` | 按需补全文档骨架和已有文档检查，不自动升档 |

### 域 2 · 编码实施

| Skill | 用途 |
|---|---|
| `engineering` | 工程域编排入口：只读判断阶段后推荐应显式调用的细分 skill 与区分理由并停下，确认或点名后按需读取 |
| `implement` | 按 spec/tickets 实现：按风险选择测试、类型检查、证伪和自审 |
| `implement-spec` | 按依赖实现整份规格，独立任务可隔离并行 |
| `pr` | PR 正文模板：最小可视摘要 + 前后证据 + 单向/双向门 |
| `tdd` | 测试驱动开发（red-green-refactor） |
| `prototype` | 一次性原型回答设计问题，答完即弃 |
| `setup-ts-deep-modules` | 给 TS 仓库接线 dependency-cruiser 深模块约束 |
| `setup-matt-pocock-skills` | 按需配置追踪器、标签或文档布局 |
| `migrate-to-shoehorn` | 测试里 `as` 断言迁移到 @total-typescript/shoehorn |
| `scaffold-exercises` | 生成练习目录结构（章节/问题/解答/讲解） |

### 域 3 · 架构与质量

| Skill | 用途 |
|---|---|
| `codebase-design` | 深模块设计：接口切分、seam 位置、可测试可导航 |
| `domain-modeling` | 构建/打磨领域模型（CONTEXT.md / ADR） |
| `improve-codebase-architecture` | 调查实际架构问题，按需提供可视报告 |
| `simplify-codebase` | 基于证据的简化审计：删死代码、去重、拆冗余抽象 |
| `code-review` | 按风险审核 diff，支持单轴复核 |
| `diagnosing-bugs` | 疑难 bug / 性能回归诊断闭环 |
| `retro` | 会话回顾 → 环境改进候选（导航/自动检查/编码标准/工具经济） |
| `resolving-merge-conflicts` | 解决进行中的 git merge/rebase 冲突 |
| `git-guardrails-claude-code` | 给 Claude Code 装 git 安全钩子，拦危险命令 |
| `triage` | issue/外部 PR 状态机：分类、验证、写 agent-ready 简报 |
| `neat-freak` | 收尾整理：文档/规则/记忆与代码事实对齐 |
| `distill-lesson` | 经验教训蒸馏成原子笔记写入 Obsidian 知识库 |
| `kb-search` | 程序开发知识库的实时经验检索（只读） |
| `threat-model` | 写码前 STRIDE 威胁建模 → 可验证的安全需求清单 |

### 域 4 · 情报与调研

| Skill | 用途 |
|---|---|
| `research-flow` | 调研域编排入口：按证据目标路由全网搜索、官方一手来源、采集+逆向、纯逆向或社媒运营 |
| `agent-reach` | 全网调研/搜索任何话题 |
| `research` | 对高信任一手来源做调研，结果存为仓库内 markdown |
| `fetchflow` | 采集 + 逆向编排（爬取/反爬对抗/接口逆向，可组合） |
| `reverse-flow` | 纯逆向工作流（二进制/固件/APK/脚本/协议/样本） |
| `reverse-engineer-anything` | REA 工具链入口（`rea setup` 自管安装，不入库）：产物级逆向，207 工具 + 覆盖面路由 |
| `museon-cli` | 社媒研究/运营：内容、账号、排期、发布、复盘 |

### 域 5 · 文档与内容生产

| Skill | 用途 |
|---|---|
| `to-ppt` | 演示文稿创建/编辑/复刻/导出（PPTD 工程 + 本地 .pptx，规划契约 + 原生深度） |
| `officecli` | Office 文档 CLI：创建/检查/排版/渲染 docx/xlsx/pptx |
| `writing` | 长篇写作编排入口：查产物文件判阶段后推荐应显式调用的子 skill 与路径并停下 |
| `writing-fragments` | 由 `writing` 推荐或确认后按需读取，挖原始素材碎片 |
| `writing-shape` | 由 `writing` 推荐或确认后按需读取，把素材线性排成文章 |
| `writing-beats` | 由 `writing` 推荐或确认后按需读取，把素材排成节拍旅程 |
| `writing-humanizer` | 由 `writing` 在成文后推荐或确认后按需读取，执行去 AI 味润色 |
| `diagram-design` | 由 `finesse-ui` 推荐或确认后按需读取，输出 54 种示意图的内联 SVG HTML |
| `obsidian-vault` | Obsidian 笔记搜索/创建/整理（wikilink + 索引） |

### 域 6 · UI 设计

| Skill | 用途 |
|---|---|
| `finesse-ui` | 高质量 web 界面（品牌/产品/工作流/AI 助手），防廉价感 |
| `zine-ui` | 由 `finesse-ui` 推荐或确认后按需读取，处理照片/诗意类 brief 的纸面材料语言 |

### 域 7 · 设备与环境自动化

| Skill | 用途 |
|---|---|
| `wizard` | 生成交互式 bash 向导，把只有人能做的步骤交给人类 |
| `vision` | 本地/网络图片的识别与分析 |
| `quarkclouddrive` | 夸克网盘：上传/下载（断点续传）、分享/转存、搜索、批量重命名、相册、AI 助手 |

### 域 8 · 交接与辅助

| Skill | 用途 |
|---|---|
| `handoff` | 当前会话压缩成交接文档 |
| `claude-handoff` | 立即把会话交给全新后台 agent |
| `wait-what` | 上一条没被理解：停下来重新表述 |
| `teach` | 在本工作区教一个新技能/概念 |
| `universal-exam-cram-coach` | 考前极速复习：解析大纲 → 知识库+题库 → 刷题判分 → 错题复盘 |
| `life-decision-guide` | 人生决策咨询：按《高性价比人生指南》查条目、按性价比排序作答（不内联正文，按需取用） |

### 域 9 · 科研与学术（nature-skills 批次）

> 顶层入口是 `nature`。它按科研产物和阶段路由到下方的 nature-* 执行器。上游 [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) 全量 vendored（Apache-2.0）；共享引用包 `nature-shared` 随同安装，不单独调用。

| Skill | 用途 |
|---|---|
| `nature` | 科研域编排入口：按科研产物和阶段路由文献、论文、统计、图表、投稿、返修与实验记录 skill |
| `nature-academic-search` | 多源文献检索、DOI/引用核验、严格他引审计、引用指标表 |
| `nature-downloader` | 合法获取学术全文/PDF（图书馆入口、CARSI、开放获取） |
| `nature-literature-pipeline` | 自动化文献发现管线：多源检索、六维评分、精读推送、本地归档 |
| `nature-citation` | 检索 Nature/CNS 系支撑文献，claim 映射，导出 ENW/RIS/Zotero RDF |
| `nature-ref-verifier` | 参考文献多源交叉验证，标记卷年冲突、作者编造、页码偏差 |
| `nature-reader` | 带来源锚点、图文对应、公式渲染的中英对照全文 Markdown reader |
| `nature-paper-card` | 单篇论文精读 → 01–16 节来源约束 Paper Card（方法逻辑/证据链/边界/批判） |
| `nature-paper-xray` | 把一篇论文读到能复述作者推理：出发点、承重设计、公式手算、证据边界 |
| `nature-paper-trans` | 英文论文 PDF 逐页生图翻译为中文图片型 PDF（保留源页尺寸/版式） |
| `nature-writing` | 起草/重构 Nature 风格手稿章节与首次投稿材料 |
| `nature-polishing` | 学术文本润色/翻译/精简为 Nature 风格英文，扫描术语、单位、数值精度与声称漂移 |
| `nature-proposal-writer` | proposal-first 科研写作状态机：开题报告/研究方案/项目申请书（目录 slug；frontmatter 名 `researchwrite`，ZCode 调用 `/researchwrite`） |
| `nature-social-science` | 社科及相邻学科写作与选题论证工作台（选题/文献版图/证据路线/新颖性审计） |
| `nature-rockmech` | 岩石力学/采矿工程英文期刊写作纪律覆盖层（IJRMMS、RMRE 等，非 Nature 期刊） |
| `nature-statistics` | 统计报告审查、改写或起草（实验单位/重复数/p 值/多重比较/效应量/图注统计） |
| `nature-data` | Data/Code Availability 声明、数据仓储方案与 FAIR 检查 |
| `nature-figure` | Nature/高影响力期刊投稿级科研图工作流（Python/R、多面板证据、子图对齐与 PDF 碰撞审计） |
| `nature-gds-figure` | GDSII 版图 → 可编辑 Blender 器件模型、分步工艺图、爆炸图 |
| `nature-reviewer` | 模拟 Nature 风格审稿：互盲 reviewer reports、Major/Minor 意见 |
| `nature-response` | 返修邮件解析 → 逐审稿人回复、cover letter、标红稿、LaTeX 返修包一致性检查 |
| `nature-paper2ppt` | 科研论文 → 中文 PPTX 文献汇报 deck |
| `nature-image2ppt` | 幻灯片图片/扫描 PDF/图片型 PPTX 重建为对象级可编辑 PowerPoint |
| `nature-paper2word` | 学术 Markdown → 期刊/学校规范 Word（OMML 公式、三线表、交叉引用、CSL） |
| `nature-paper-to-patent` | 论文/技术材料 → 证据约束的中国发明专利草稿（专利点挖掘/查新/交底书） |
| `nature-experiment-log` | 实验图片/语音/文字 → 带 YAML frontmatter 的 Obsidian 实验日志与材料归档 |
| `nature-shared` | nature 系列共享引用支持包（`core/`、`journal-formats/`），由 `nature` 的子 skill 按需读取，不单独调用 |

## 编排架构

仓库内有几层编排结构，理解它们能更快找到正确入口：

- **`ask-matt`** 根据需求推荐下一步，技能可单独使用。
- **dao 三件套（skill 领域元编排）**：`dao-skill`（元设计器/生命周期管理）→ 路由到 `skill-authoring`（创作层）与 `cangjie-skill`（长内容蒸馏）。
- **`project-kickoff`** 仅在明确点名时编排必要阶段，支持续接。
- **`engineering`** 是工程域的模型可调用编排入口：它先做最小只读判断，推荐应显式调用的细分 skill 与区分理由并停下等待用户调用或确认；确认或点名后再读取对应 `SKILL.md`。工程细分 skill 不再全部进入模型的隐式选择面。
- **`research-flow`** 是调研域的模型可调用编排入口：先判断证据目标，再推荐应显式调用的 `agent-reach`、`research`、`fetchflow`、`reverse-flow` 或 `museon-cli` 并停下等待调用或确认。URL 和平台名继续优先推荐 `agent-reach`。
- **`fetchflow`（采集+逆向薄编排）**：按意图路由到 crawl（crawl4ai）/ reverse（`reverse-flow`）/ chain 组合，Step 0 授权预检。
- **`finesse-ui`（UI 域路由入口）**：隐式触发时默认推荐 `/zine-ui`、`/diagram-design` 或 `/finesse-ui <verb>` 并停下；显式调用或确认后执行，共享 craft floor + anti-cheap 黑名单 + a11y 门。
- **`writing`（域内薄路由）**：核对产物文件判阶段 → 推荐 `writing-fragments`（explore）与 `writing-shape` / `writing-beats`（二选一的 exploit）或成文后 `writing-humanizer` 并停下；显式调用或确认后执行。
- **访谈** 由 `grilling` 支持 `grill-me` 和 `grill-with-docs`。

## 来源与许可

- 本仓库根 `LICENSE` 为 **MIT**（Copyright 2026 Penumbra-Noviter），覆盖自研/深度改写内容。
- 各 vendored / distilled skill 保留各自上游许可，**重新分发前请逐条核对** `PROVENANCE.md`：
  - `cangjie-skill` — MIT（v2.5.0 起，上游 [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill)）
  - `zine-ui` — personal non-commercial（商业使用需作者书面许可，上游 [Zeejay0/gathered-scenes-zine-skill](https://github.com/Zeejay0/gathered-scenes-zine-skill)）
  - `diagram-design` — MIT（上游 [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)）
  - `simplify-codebase` / `vibehub` — MIT 等（上游见 `PROVENANCE.md` §13/§3）
  - `writing-humanizer` — 混合许可：本地 31 条模式层为 MIT 谱系（§15）；**吸收的实测层（`scripts/` 与 `references/measured-rules.md`、`research-basis.md`、`semantic-criteria.md`）为 CC BY-NC 4.0 非商用**（上游 lieflat-less-ai-tone，商用需上游作者许可，见 §29）
  - `agent-reach` — 上游 [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)（本地 skill 文档层，CLI 需独立安装）
  - nature-skills 批次（25 个 skill + `nature-shared`）— Apache-2.0（主体，上游 [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills)）；`nature-downloader` / `nature-image2ppt` 自带 MIT LICENSE，`nature-gds-figure` / `nature-paper2word` 附 `UPSTREAM-LICENSE.txt`（见 `PROVENANCE.md` §30）
  - mattpocock 批次 ~46 个 — 见上游 https://github.com/mattpocock/skills
- `PROVENANCE.md` 是全库来源登记（vendored / distilled / 自研 / 封装判定、上游 URL、本地改动点、同步流程），更新 skill 前先查它。

## 维护约定

- 仅在名称、用途或来源变化时更新相应的路由、[功能图谱](SKILL_MAP.md)、[生态分工](skill-ecosystem.md) 或来源登记。内部措辞调整不要求重写导航。
- **pre-commit 门禁**（`.githooks/pre-commit`，自仓库内共享）：新增/删除/变更 skill 时，强制 `ask-matt` 全库路由与 `README` skill map 同步；另调用 `scripts/validate_repo.py` 校验 frontmatter 严格 YAML、`SKILL.md` 与 `agents/openai.yaml` 调用策略一致、名称/兼容别名、跨宿主目录描述上限（ZCode 250 字符 / dsh 500 字符）、嵌套相对路径、`SKILL_MAP` 登记与删除残留。新增 skill 未登记、删除 skill 未清残、或结构校验失败时提交被拦截。启用方式：`git config core.hooksPath .githooks`（一次性，本机生效），环境需要 Python 3 与 PyYAML。
- **多宿主等价验证**（`scripts/verify_host_parity.py`）：校验 dsh、ZCode、Codex 三端的技能发现、声明名、描述文本与调用策略一致性；要求 ZCode `skills.metadataBudget` 覆盖完整目录（本地 80000）、Codex `[features] omit_skill_descriptions = false`。ZCode 加载器仍列出全部技能，调用层策略由插件 `skill-policy` 强制；脚本会逐技能驱动该 hook，模型可见技能被拦、显式技能未点名未拦、或点名后仍被拦都判失败（`--no-zcode-policy` 跳过）。
