# Skill 生态分工记录（2026-08-27 建档，2026-10-23 对齐）

> 整个用户 skill 库实际是一个 git 仓库目录 `D:\Deepseek harness\.dsh\skills`（branch `main`）。
> `C:\Users\Administrator\.zcode\skills` 是指向它的 **Junction（目录联接）**，不是副本、不是软链符号——所以「zcode 侧路径」与「真实仓库路径」指的是同一份文件，改哪边都是改这里。
> dao 三件套与下面的同构 skill 同处一库，无物理分仓。
> 本文与 `SKILL_MAP.md`、`README.md`、`ask-matt` 用于导航。执行条件以各技能当前入口为准。

## 调用分层约定

本库保持顶层目录平铺，以兼容宿主的 skill 发现机制。分类通过编排入口、路由契约和调用标记表达，不通过搬动目录表达。

| 层 | 作用 | 调用策略 |
|---|---|---|
| 域编排入口 | 接住一类任务，做最小只读判断并推荐应显式调用的 `/skill` 与区分理由，等待用户调用或确认执行 | 保持模型可调用，描述只写触发面、推荐行为和边界 |
| 细分执行器 | 完成一个阶段或一种产物 | 默认由域入口推荐后由用户显式调用；仅当用户点名或回复「直接执行」时按需读取，只有存在独立高信号触发时才保留模型调用 |
| 交叉底层能力 | 供多个入口复用的术语、诊断和安全检查 | 保持模型可调用，避免复制到各入口 |
| 资源与外部插件 | 参考资料、脚本、插件族或宿主能力 | 不进入顶层自动路由列表 |

`disable-model-invocation: true` 只用于已有明确入口的细分执行器。默认由域入口推荐 `/slug` 并停下，由用户显式调用；用户点名或明确回复「直接执行」时再读取对应 `SKILL.md`，不依赖它出现在隐式调用列表中。这样既保留渐进式披露和较低常驻成本，也让用户清楚知道每个任务对应哪个 skill。

## 一、dao 三件套（skill 领域的元编排，2026-08-27）

### 分层架构

```text
dao-skill（元设计器/生命周期管理层）
  ├── 归根（Mode A）— 根问题分析
  ├── 设计（Mode B）— skill 形态定位
  ├── 生成（Mode C）— 路由到执行器
  ├── 评估（Mode D）— Trust Gate + 证据分级 + 评分 + P0/P1/P2
  ├── 返观进化（Mode E）— 失败复盘 + 保守补丁 + 回滚
  └── 自化吸收（Mode F）— 外部方法论/证据 → 体系内规则/参考/SkillBank
                            ↓
              ┌───────────────┴──────────────┐
              ↓                              ↓
      skill-authoring                cangjie-skill
      （创作层：写 skill 内容）            （长内容蒸馏：书/视频/播客→skill）
       
      - 结构（anatomy）              - RIA-TV++ 流水线
      - 写作原则（principles）        - 5 并行提取器 → 三重验证 → RIA++ 构造
      - 调用机制（invocation）        - 压力测试（诱饵/跨 skill 混淆）
      - 创建流程（process）           - 输出 darwin-compatible skill
      - 脚本（init/package/validate）
```

### 分工

| 职责 | 谁做 | 谁触发 |
|---|---|---|
| 根问题分析、评估、进化、吸收外部方法论 | **dao-skill** | 用户说"评估/进化/吸收" |
| 写具体 skill 文件（SKILL.md + 结构 + 原理） | **skill-authoring** | dao-skill 的 Mode C/D/E 路由，或用户直接说"写个 skill" |
| 从书/长视频/播客/课程蒸馏出一组 skill | **cangjie-skill** | dao-skill 的 Mode F 吸收外部方法论时路由，或用户直接说"拆书/蒸馏" |

调用策略保持两个必要例外。`dao-skill` 是模型可调用的 skill 生态入口。`skill-authoring` 继续保持模型可调用，因为 dao-skill 的文件生产契约要求它参与实际写作与打包。`cangjie-skill` 也保留独立模型触发，因为“拆书/蒸馏”本身是稳定且高信号的任务入口。其它由它们生成或读取的资源不进入顶层隐式选择面。

### 安装位置

三个都在库根，直接用路径 `D:\Deepseek harness\.dsh\skills\<name>`：

- `dao-skill` — 本地硬化版，已入库（2027-01-01；上游停止维护，嵌套 `.git` 移至仓库外备份），纳入本库版本治理
- `skill-authoring` — 整合版（含 ADR-001），入库
- `cangjie-skill` — 复制落地，AGPL v3 上游，排除了营销 assets；v2.5.0 起上游转 MIT；入库

### 调用策略与元数据的三宿主映射（2027-01-01）

- **dsh**：读取 `SKILL.md` frontmatter 的 `name`、`description`、`when_to_use` 与 `disable-model-invocation`；被禁用的技能不进入模型目录，描述上限 500 字。
- **Codex CLI**：读取同目录 `agents/openai.yaml` 的 `policy.allow_implicit_invocation`；设为 `false` 的技能不进入模型初始清单。默认 `omit_skill_descriptions = true` 会省略全部描述，需在本机 `config.toml` 设 `[features] omit_skill_descriptions = false` 才与另外两端等价。
- **ZCode**：读取 `SKILL.md` 的 `name`、`description`、`when_to_use`；忽略 `disable-model-invocation` 与 `agents/openai.yaml`，始终列出所有技能（无 per-skill 模型禁用）。目录行把 `description`（必要时追加 `when_to_use`）截断到 250 字；`skills.metadataBudget` 默认 20000，全库目录超过预算时退回只列名称与路径，需调高（本地 80000）。
- **统一约束**：所有顶层技能 `description` 规范化后不超过 250 字，保证三端显示同一段描述；`SKILL.md` 与 `agents/openai.yaml` 的调用策略由 `scripts/validate_repo.py` 校验一致，三端可见性/描述/配置由 `scripts/verify_host_parity.py` 验证。ZCode 仍会列出显式技能，这是当前宿主限制；若需要完全一致的隐式调用边界，只能在 ZCode 侧禁用技能或等待宿主支持策略字段。

## 二、同构 skill 树（编排/分工盘点，2026-08-29 建档，2026-10-23 复核）

库中与 dao 三件套同模式（编排入口 + 路由到执行器 / 领域内分工）的结构，按编排强度分三层。

### 第一层 · 编排/路由型（自己不干活，路由到命名执行器）

**ask-matt（全库路由器）** — 库中编排层级最高
- 定位：`Router over the skills in this repo`；整个库的顶层路由图，`disable-model-invocation`，用户手动 `/ask-matt` 触发
- 路由契约：
  - 按当前任务推荐能直接解决问题的入口。仅在需要时补充设计、分工或复核。
  - 词汇下垫层（model-invoked，跑在别的 skill 底下）：`/domain-modeling`（领域词汇 + ADR）、`/codebase-design`（深模块词汇，`/tdd` 与 `/improve-codebase-architecture` 共用）
  - 推理下垫层：`/simple-logic`（9 张逻辑能力卡，Falsify 轴、AGENTS.md 对抗性自检、grill 家族共用的具名检查表）
  - 仅在需要配置追踪器或标签时使用 `/setup-matt-pocock-skills`。
- 与 dao-skill 关系：同为"元路由"，作用域不同——ask-matt 路由全库工程流，dao-skill 路由 skill 领域

**fetchflow（采集+逆向薄编排层）** — 与 dao-skill 结构同构度最高
- 定位：不重写底层能力，只做三件事——路由决策、跨模块组合、统一证据协议
- 路由契约：按意图 route → **crawl**（`modules/crawl`，svc 名 `fetchflow-crawl`，委托 crawl4ai 引擎）/ **reverse**（`modules/reverse`，svc 名 `fetchflow-reverse`，委托 `reverse-flow` skill）/ **chain**（`crawl→reverse`：被反爬挡 → 先逆向 → 带对抗方案回 crawl；`reverse→crawl`：逆向出私有 API → 直接采）
- 门禁：Step 0 授权预检 `scripts/check_target.py <target>` → `ALLOW` / `CHECKPOINT`（停止摆给用户确认）/ `BLOCK`（红线停止，预检结果作为报告第一项证据）
- 输出：统一 `shared-evidence-protocol` 结构；证据绑 url/offset/函数/字符串/哈希/status_code
- 边界：不重写 crawl4ai 提取策略与反爬逻辑、不重写 reverse-flow 阶段流程与证据协议；红线=不采集受法律保护数据、不做 DoS

**project-kickoff（按风险编排）**
- 仅在用户明确点名时启用，从已有进度续接。阶段选择、隔离与验证见 [技能入口](project-kickoff/SKILL.md)。

**engineering（工程域编排入口）**
- 定位：接住软件开发任务，按当前阶段推荐应显式调用的规划、实现、测试、评审、冲突处理和收尾执行器，并附相邻边界区分后停下等待用户调用或确认。
- 调用策略：模型可调用。`code-review`、`doc-scaffold`、`git-guardrails-claude-code`、`implement`、`implement-spec`、`migrate-to-shoehorn`、`pr`、`prototype`、`resolving-merge-conflicts`、`scaffold-exercises`、`tdd` 等细分执行器默认不进入常驻隐式选择面，由入口推荐后由用户显式调用（或回复「直接执行」时按需读取）。
- 边界：调研走 `agent-reach` / `research`，长篇写作走 `writing`，UI 走 `finesse-ui`，skill 生态治理走 `dao-skill`。

**research-flow（调研域编排入口）**
- 定位：接住调研、外部证据、目标数据、样本分析和社媒运营请求，先判断证据目标，再推荐应显式调用的执行器并附区分理由后停下等待用户调用或确认。
- 调用策略：模型可调用。`research`、`fetchflow`、`reverse-flow`、`museon-cli` 默认由入口推荐后由用户显式调用（或回复「直接执行」时按需读取）。`agent-reach` 保留模型可调用，因为 URL 或平台名出现时它是强制入口。
- 边界：长篇写作走 `writing`，UI 走 `finesse-ui`，skill 生态治理走 `dao-skill`。

**finesse-ui（UI 域路由入口）**
- 定位：高端 Web 界面 skill 入口，按 register 路由
- 路由契约（§0.A）：brand（设计即产品）/ product（产品 UI，再分 dashboard/analytics、workflow、AI assistant 三 sub-register）/ zine / diagram 四 register；
  - 纸刊/拼贴/照片类 brief → 路由到独立 **`zine-ui`** skill（实景拼贴/影像蒸馏/抽象记忆面板三路径）
  - 架构图/流程图/时序图/ER 图等 → 路由到独立 **`diagram-design`** skill（**54 图型**，含架构增量/轴测/桑基/鱼骨/Wardley/服务蓝图/故事地图/包结构/程序图；draw.io/Mermaid/Excalidraw 导入；HTML/SVG/PNG 导出）
- 调用策略：模型可调用。隐式触发时默认先推荐 `/zine-ui`、`/diagram-design` 或 `/finesse-ui <verb>` 并附区分理由后停下；用户显式调用或回复「直接执行」时直接执行（路由到子 skill 时按需读取其 `SKILL.md`）。
- 继承契约：zine-ui 与 diagram-design 继承 finesse 的 craft floor + cheapness blacklist + a11y 门（全表在 finesse `references/design-dna.md` §1 与 `references/anti-cheap.md`）；无跨 register 继承（dashboard 不是品牌页加图表）

**nature（科研域编排入口）**
- 定位：接住文献、论文、统计、图表、投稿、返修、专利和实验记录请求，按科研产物与阶段推荐应显式调用的 `nature-*` 执行器并附区分理由后停下等待用户调用或确认。
- 调用策略：模型可调用。全部子 skill 默认由入口推荐后由用户显式调用（或回复「直接执行」时按需读取），`nature-shared` 只作为共享引用包加载，不作为用户工作流入口。
- 边界：通用长篇写作走 `writing`，通用调研走 `research-flow`，通用图示走 `diagram-design`，skill 生态治理走 `dao-skill`。

### 第二层 · skill 内子智能体分派（编排但不跨命名 skill）

- **code-review** 按变更选择相关评审轴。局部复核可直接进行。
- **implement-spec** 按依赖实现整份规格，独立工作可隔离并行。
- **wayfinder** 用决策地图澄清大型任务，规划完成后按目标交接。
- **research**：委托后台 agent 读 primary source，产出带引用的 markdown 文件，供主流程消费（喂给 grill-with-docs / to-spec）

### 第三层 · 领域内分工流水线（writer 域）

- **writing 三件套**（fragments/shape/beats 全部 `disable-model-invocation`，由编排层代跑）
  - **编排层 `writing`**（model-invoked，2026-08-29 补）：接写作意图 → 查产物文件判阶段（文件即状态）→ 推荐应显式调用的子 skill 与 pile/产物路径并停下等待用户调用或确认（用户点名或回复「直接执行」时再 Read 子 skill 的 `SKILL.md` 执行）。默认产物路径 `writing/fragments.md`（explore）+ `writing/article.md`（exploit）；阶段可跳过（有素材直接 exploit）；不重写三件套机制，冲突以子 skill 为准。成文后有去味需求 → 推荐 `writing-humanizer`
  - 分工契约：`writing-fragments`（explore：grilling 式访谈挖碎片，产出 H1 + `---` 分隔的碎片文件，只 append 不删改）→ `writing-shape`（exploit：起点驱动逐段成文，线性正式文章）**|** `writing-beats`（exploit：选择冒险式逐 beat 推进，叙事旅程）；**shape 与 beats 是替代关系不是接力**
  - 核心纪律：Grounding（概念先落地才能被引用；prerequisite 读者自带 vs introduced 文内引入；两块均可 lean 只能落在 grounded 上）；explore 声明"定结构越界"、exploit 声明"挖新料越界"——互斥认知模式的拆分
  - 产物契约：碎片文件手动喂给 exploit；exploit 视碎片文件为只读采石场，产出独立文章文件
  - `writing-humanizer` 只做**成文后的去味润色**，不接管 explore / exploit
- **grilling 原语 + 包装**：`grilling`（访谈原语，无包装）→ `grill-me`（无状态包装，无工作目录时）/ `grill-with-docs`（留 CONTEXT.md + ADR 纸面痕迹，有工作目录时）/ `loop-me`（限定本工作区内的工作流 spec 访谈）；triage / wayfinder / improve-codebase-architecture 内部也消费 grilling 原语
- **知识闭环双半环**：`kb-search`（读取：报错/写测试前/重构前查既有经验，只读）↔ `distill-lesson`（写入：把本次教训蒸馏成 Obsidian 原子笔记）

### 科研与学术批次（nature-skills，2026-12-30 入库）

- 顶层入口 `nature` 负责按科研产物和阶段推荐 `nature-*` 执行器并停下等待显式调用（或回复「直接执行」时按需读取）。25 个独立 skill + 共享引用包 `nature-shared` 保持顶层平铺，以兼容宿主发现机制。
- 调用策略：`nature` 保持模型可调用。所有 `nature-*` 子 skill 采用 `disable-model-invocation: true` 与 `allow_implicit_invocation: false`，用户仍可直接点名，入口路由时读取对应 `SKILL.md`。`nature-shared` 是依赖包，不作为用户工作流入口。
- 共享依赖：各 skill 以 `../nature-shared/...` 引用共享包，`nature-rockmech` 另引用 `../nature-polishing/...`——这些目录必须同级共存，不可单独搬运或删除。
- 边界：通用长篇写作仍归 `writing` 三件套 + `writing-humanizer`；通用演示归 `to-ppt`；通用图示归 `diagram-design`。学术论文/文献/投稿/返修走 nature 系列。
- 来源与许可：vendored 自 `Yuan1z0825/nature-skills`（Apache-2.0 主体），见 `PROVENANCE.md` §30。

## 三、治理文档与门禁（2026-10-23 新增）

### 入库边界

| 文件 | 是否入库 | 说明 |
|---|---|---|
| `README.md` | 入库 | 对外介绍 + 10 域 skill 表 + 编排架构 + 来源许可 |
| `PROVENANCE.md` | 入库 | 全库来源登记（vendored / distilled / 自研 / 封装判定、上游 URL、本地改动点、同步流程）；改 skill 前先查它 |
| `SKILL_MAP.md`（本文档同目录） | 入库 | 功能反向检索表（"要做的事 → 用哪个 skill"），含触发词 |
| `skill-ecosystem.md` | 入库 | 本文档：生态分工与编排层级记录 |
| `TO-TICKETS.md` / `TECH_DEBT.md` / `DEV_LOG.md` | **不入库**（`.gitignore`） | 本地参考，不纳入 git 版本治理 |

> 变更说明：2026-10-23 之前，本文件与 `SKILL_MAP.md` 放在 zcode 默认工作区（`C:\Users\Administrator\.zcode\workspace\default\`），README 里写着"仓库内不重复维护"。该约定已废止——两份图谱移入库根，README 对应条目同步改写，此后随仓库一起版本化。

### pre-commit 门禁

`.githooks/pre-commit` 按暂存区核对 `ask-matt` 与 `README` 中的技能登记。新增或删除时同步名称，定位变化时核对相关说明。

## 四、与 dao 三件套的关系

| 维度 | dao 三件套 | 同构 skill |
|---|---|---|
| 编排作用域 | skill 领域（元设计器 → 执行器） | 全库工程流（ask-matt）/ 工程域（engineering）/ 调研域（research-flow）/ 采集逆向（fetchflow）/ 工程流程（project-kickoff）/ UI 域（finesse-ui）/ 写作域（writing）/ 科研域（nature） |
| 编排机制 | 命名 skill 路由（dao → skill-authoring / cangjie） | 命名 skill 路由（fetchflow → crawl4ai+reverse-flow；finesse-ui → zine-ui+diagram-design）；writing 薄路由（→ fragments/shape/beats/humanizer）；或子智能体分派（project-kickoff / implement-spec / code-review / wayfinder） |
| 分工层级 | 元设计器 → 执行器（创作/蒸馏） | 路由器 → 执行器（同）；原语 → 包装（grilling；writing explore/exploit；kb-search/distill-lesson 读写双半环） |
| 编排范围 | 设计与写作 | 按具体技能请求选择阶段，委托和并行另看授权及隔离条件 |

## 五、本次对齐的变更（2026-10-23）

| 项 | 旧记录 | 现事实 |
|---|---|---|
| 库路径表述 | `~/.zcode/skills` → 符号链接 | Junction（目录联接）→ `D:\Deepseek harness\.dsh\skills`，同一份文件 |
| dao 三件套安装位置 | 写作 `C:\...\.zcode\skills\<name>` | 写作真实路径 `D:\Deepseek harness\.dsh\skills\<name>`（Junction 侧等价但易误判为独立副本） |
| 库规模 | 早期登记含失效条目 | 分发范围查 `PROVENANCE.md` 和 Git 跟踪清单 |
| diagram-design | 27 图型 | 54 图型 |
| code-review 轴 | 多轴固定并行 | 按影响选择，支持单轴 |
| 实现侧 | 只有 implement | 整份规格可用 implement-spec |
| 复盘 | 未记录 | 用户需要复盘时使用 retro |
| 推理层 | 未记录 | simple-logic（9 张逻辑能力卡），ask-matt 有独立 `Reasoning underneath` 章节 |
| 文档族命名 | `document-skills:docx/pdf/pptx/xlsx` | `documents:docx` / `pdf:pdf` / `presentations:pptx` / `spreadsheets:xlsx` |
| 图表编排 | `open-kimi-ppt` | 已改名 `to-ppt`（PPTD 工程 + 本地 .pptx） |
| context-monitor | 列为域 0 成员 | 目录已不存在，已移除 |
