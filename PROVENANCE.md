# PROVENANCE — Skill 库来源登记

本文件记录每个 skill 的**当前状态**：上游来源、License、本地版本、本地改动保留点与同步方式，是更新 skill 库时的事实依据；变更过程与批次记录见 `DEV_LOG.md`。

**本地流程适配**　本地按用户要求调整过开发技能的默认触发与文档示例；同步上游时保留按需路由、显式授权及仓库验证约束，执行以当前技能入口为准。

判定口径：**vendored** = 直接复制上游文件；**distilled** = 蒸馏/改写，非逐字复制；**自研** = 无上游，本地原创；**封装** = 本地写的外壳 + 调用第三方工具。

**入库范围**　`project-kickoff` 与 `dao-skill`（§26）在 Git 跟踪范围内。`universal-exam-cram-coach`（§27）和 `reverse-engineer-anything`（§28）由本机单独维护。

---

## 总览

| Skill | 类型 | 上游 | License | 本地版本 | 最近核对 | 可追踪更新 |
|---|---|---|---|---|---|---|
| cangjie-skill | vendored（官方 Release 包）+ 手工合入 main 修复 | [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill) | MIT（v2.5.0 起） | 2.5.0（+main #31/#32） | 2026-12-30 | ✅ |
| mattpocock 批次 ~46 个 skill | vendored + 逐 skill 本地定制 | [mattpocock/skills](https://github.com/mattpocock/skills)（用户 2026-08-13 确认） | 见上游 | 无版本号 | 2026-12-30 | ✅ |
| nature-skills 批次（25 个 + nature-shared） | vendored | [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills)（用户 2026-12-30 指定） | Apache-2.0（主体；skill 自带 LICENSE / UPSTREAM-LICENSE 保留） | main @1486a1f | 2026-12-30 | ✅ |
| nature | 自研（科研域编排层） | 无 | 仓库根 MIT | — | 2026-12-30 | — |
| vibehub | vendored | [oil-oil/vibe-hub-skill](https://github.com/oil-oil/vibe-hub-skill) | MIT | — | 2026-12-30 | ✅（config.json 已记） |
| zine-ui | distilled | [Zeejay0/gathered-scenes-zine-skill](https://github.com/Zeejay0/gathered-scenes-zine-skill) + photo-abstract-editorial（Codex） | personal non-commercial | 1.0.0 | 2026-12-30 | ✅ |
| diagram-design | vendored + 本地定制层 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT | 2.6.298 | 2026-12-30 | ✅ |
| museon-cli | 封装 | [Museon-AI/museon-cli](https://github.com/Museon-AI/museon-cli) | — | wheel v3.13.0 | 2026-12-30 | ✅（wheel URL） |
| vision | vendored + 改造 | [asuojun/claude-vision-skill](https://github.com/asuojun/claude-vision-skill) | — | — | 2026-12-30 | ✅（本地 README 已记） |
| finesse-ui | 自研 + 部分派生 | 派生自 taste-skill v2 / emilkowalski/skills / VoltAgent/awesome-design-md（非 mattpocock 内容） | MIT | 0.21.0 | — | 部分（仅派生源） |
| to-ppt（原 open-kimi-ppt） | 自研（逆向）+ 机制吸收 | 无主上游（Moonshot PPTD 格式；机制吸收自 [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)，MIT） | MIT（吸收来源） | — | — | ❌（机制部分可追踪） |
| neat-freak | vendored + 本地化重写 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills)（neat-freak/，用户 2026-08-13 确认） | — | 4.0.1-zh（上游 4.0.1 + 本地保留 v3 结构） | 2026-12-30 | ✅ |
| project-kickoff | 自研 | 无 | 仓库根 MIT | 见 REVISIONS.md | — | Git |
| simplify-codebase | vendored + 适配 | [tt-a1i/simplify-codebase](https://github.com/tt-a1i/simplify-codebase) | MIT | — | 2026-12-30 | ✅ |
| agent-reach | vendored（skill 文档层，冻结） | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | MIT（上游） | 15 平台（上游 16，未合并） | 2026-12-30 | ✅（已冻结，不跟随） |
| reverse-skill（选择性吸收） | vendored(3 refs) + distilled(1) | [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | MIT（主体；CTF 子包 GPLv3 未吸收） | v1.0.1 | 2026-12-30 | ✅ |
| writing-humanizer | distilled + 吸收 lieflat 实测层 | [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) + [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | MIT + CC BY-NC 4.0（见 §29） | — | 2026-12-30 | ✅（分源对账） |
| engineering | 自研（工程域编排层） | 无 | 仓库根 MIT | — | 2026-12-30 | — |
| research-flow | 自研（调研域编排层） | 无 | 仓库根 MIT | — | 2026-12-30 | — |
| code-review（本地蒸馏补强） | distilled（补 2 机制） | [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) | MIT | — | — | ✅ |
| simple-logic | distilled（cangjie-tools v2.5.0 生成） | 《简单的逻辑学》(D. Q. McInerny) 经 [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill) 蒸馏 | 原书文本衍生 | v2.5.0（生成器） | — | — |
| ghidra-cookbook（reverse-flow 附加吸收） | distilled | [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | Apache-2.0 | — | — | ✅（文件头标注） |
| life-decision-guide | distilled（冻结） | [eternity4719/HowToLiveBetter](https://github.com/eternity4719/HowToLiveBetter) | Unlicense | — | 2026-12-30 | ✅（已冻结，不跟随） |
| implement-spec | vendored | mattpocock/skills（`skills/engineering/implement-spec/`） | 见上游 | — | 2026-12-30 | ✅（并入批次） |
| pr | vendored + 本地化 | mattpocock/skills（`skills/engineering/pr/`，源头 Humanlayer show-me） | 见上游 | — | 2026-12-30 | ✅（并入批次） |
| retro | vendored + 本地化改写 | mattpocock/skills（`skills/engineering/retro/`） | 见上游 | — | 2026-12-30 | ✅（并入批次） |
| distill-lesson | 自研 | 无（AGENTS.md §3.5 蒸馏流程执行器） | 仓库根 MIT | — | — | — |
| skill-authoring | distilled（三合一整合层） | skill-creator（Apache-2.0）+ writing-great-skills / writing-for-agents（mattpocock） | Apache 2.0（随附 LICENSE.txt） | — | — | ❌（源已删，本地演化） |
| writing | 自研（编排层） | 无 | 仓库根 MIT | — | — | — |
| fetchflow | 自研（编排主体；吸收附件见 §14/§28） | 无 | 仓库根 MIT | — | — | — |
| reverse-flow | 自研（工作流主体；吸收附件见 §14/§21） | 无 | 仓库根 MIT | — | — | — |
| doc-scaffold | 自研 | 无 | 仓库根 MIT | — | — | — |
| kb-search | 自研 | 无 | 仓库根 MIT | — | — | — |
| officecli | 封装 + vendored 文档层 | officecli CLI（officecli.ai 官方发布物） | 见上游 | — | — | 部分（仅安装 URL） |
| product-facets | 自研 | 无 | 仓库根 MIT | — | — | — |
| threat-model | 自研 | 无 | 仓库根 MIT | — | — | — |
| quarkclouddrive | vendored（官方 Skill） | 夸克网盘官方（openclaw 生态分发） | 见上游 | 1.0.20 | — | ❌（官方分发无 repo） |
| dao-skill | vendored clone + 本地硬化（已入库） | [gnipbao/dao-skill](https://github.com/gnipbao/dao-skill) | 见上游 | 本地硬化层（主仓库维护） | 2027-01-01 | ❌（上游停止维护） |
| universal-exam-cram-coach | 机器特定外部 skill | 来源未登记 | — | — | — | — |

已移除（仅存溯源）：`skill-creator`（原属 mattpocock 批次，Apache 2.0 LICENSE.txt 随 `skill-authoring` 延续）、`context-monitor`（自研推断，与宿主 token 监控重复）、`improve-python-architecture`（上游已删，职能并入 `improve-codebase-architecture`）、`setup-pre-commit`（上游 2026-12 删除，本地已跟随移除）。

---

## 逐条详情

### 1. mattpocock 批次（~46 个 skill）— vendored + 逐 skill 定制

- **上游**：https://github.com/mattpocock/skills（"Skills for Real Engineers"，main 分支，无 tag 版本）；`skills/` 下分 engineering / productivity / misc / in-progress / deprecated
- **License**：见上游
- **同步方式**：clone 上游 → 以上轮同步锚点做「本地文件 vs 锚点快照」逐文件对账：CLEAN 整取上游 HEAD，MODIFIED 定点合入并保留本地定制。最近核对上游 head `558baad`（2026-12-28）。
- **本地有、上游当前 main 已无（有意保留）**：`obsidian-vault`；`research/findings-agent-ticket-sizing.md`（本地独有）
- **本地已删除**：batch-grill-me、design-an-interface、edit-article、find-skills、qa、request-refactor-plan、ubiquitous-language、writing-for-agents（本地有意删）、writing-great-skills、skill-creator、improve-python-architecture、setup-pre-commit
- **上游有、本地不引入**：in-progress 类（chief-of-staff / ea、perfect-docs、software-factory 等）
- **本地改动保留点**：
  - `code-review`：本地深度定制版——Falsify 轴、Report credibility gate、Review-file manifest、单轴/四轴、negative checklists、falsify-pitfalls（上游为子集）
  - `ask-matt`：10 域路由 + CONTEXT 化 + 本地流程适配
  - `domain-modeling`：术语文档统一用 `CONTEXT.md`（不用 GLOSSARY.md）
  - `setup-matt-pocock-skills`：AGENTS.md 唯一（不保留 CLAUDE.md）、CONTEXT.md、bounded context 信号
  - `setup-ts-deep-modules`：AGENTS.md 唯一
  - `handoff` / `claude-handoff`：固定落盘路径 `D:\Desktop\Craft\handoff`（不存临时目录）
  - `implement`：栈级坑（`references/stack-pitfalls.md`）、交付标准、四状态报告、本地按风险开发流程
  - `implement-spec`：原样 vendored
  - `pr`：本地化 `GLOSSARY.md` → `CONTEXT.md`，保留 `CREDITS.md`
  - `retro`：本地化去除 `writing-for-agents` 依赖（改读 AGENTS.md / `skill-authoring`）、AGENTS.md 唯一
  - `teach`：本地扩展——`QUIZ-FORMAT.md` + SKILL.md「Quiz bank and provenance」「Review loop」段（HTML 注释 `本地扩展（非上游）` 为同步锚）、`LEARNING-RECORD-FORMAT.md` 的 `next_review` 字段、`WORKSPACE.md` 与复习工作区收敛（学生面 `README.md` + `lesson/` + `reference/` + `test/`，题源 `reference/_assets/quiz-bank.json`）
  - `wayfinder` / `grilling` / `tdd` / `diagnosing-bugs` / `to-tickets` / `improve-codebase-architecture`：保留本地精简、钢人模式、切片上限与本地流程约束
  - `wizard/template.sh`：跟随上游修复版
- **挂起待决**：上游 `teach` 判 `GLOSSARY-FORMAT.md` orphaned 并删除——本地保留该文件（正文无引用，删除待用户确认）
- **更新提示**：本地定制多篇已 12-27/12-28 重写（按风险开发流程），与上游措辞重叠时以本地入口为准；code-review 勿被上游覆盖

### 2. skill-creator — vendored · 已移除

- 已移除，由 §23 `skill-authoring` 继承其结构/工作流/脚本；Apache 2.0 `LICENSE.txt` 随 `skill-authoring` 延续。重发布相关代码时按 Apache 2.0 处理。

### 3. vibehub — vendored（来源记录最规范）

- **上游**：https://github.com/oil-oil/vibe-hub-skill（`skills/vibehub`）
- **License**：MIT，Copyright (c) 2026 oil-oil
- **记录**：`vibehub/LICENSE` 末尾 + `vibehub/vibehub.config.json`（schemaVersion 1，siteUrl/repositoryUrl/skillPath）
- **本地改动**：本地版 = 上游 SKILL.md + 「## 边界」小节（finesse 分工）+ skill-root 路径解析纪律 + 本地 LICENSE；`scripts/vibehub.mjs` 为本地自维护副本，不随上游同步

### 4. zine-ui — distilled

- **上游 1**：https://github.com/Zeejay0/gathered-scenes-zine-skill（拾景纸刊）— personal, non-commercial use only，商业使用需作者书面许可；共享输出保留署名 "Visual language: 拾景纸刊 by @Zeejay0"
- **上游 2**：photo-abstract-editorial（Codex skill）— 无 license，仅作参考材料
- **License**：personal non-commercial，**不覆盖于 finesse-ui 的 MIT 条款**
- **本地改动**：蒸馏为三路径（实景拼贴 / 影像蒸馏 / 抽象记忆面板），继承 finesse-ui craft floor；不逐目录跟随上游

### 5. diagram-design — vendored + 本地定制层

- **上游**：https://github.com/cathrynlavery/diagram-design（作者 Cathryn Lavery，littlemight.com，MIT）
- **本地版本**：**2.6.298**（上游 main @`53c3158`）；54 种图型
- **同步方式**：`assets/`、`references/`、`scripts/` 全域整取上游 HEAD；本地 `LICENSE` 保留（上游 skill 目录内无 LICENSE）；`SKILL.md` 以上游正文为基底重放本地定制层。
- **本地定制层（SKILL.md，必须保留）**：
  - 中文 `description` + 双语触发词 54 型、`when_to_use`、`user-invocable`、`argument-hint`、`version: 2.6.298`、`license: MIT`
  - `Inherited constraints` 段（继承 finesse-ui craft floor + cheapness blacklist + a11y 门）
  - `Origin & license` 段
  - `Loading guide（选型先行，按型加载）` 段（指向 `references/visual-type-guide.md` / `semantic-patterns.md` / `drawing-checklist.md` / `primitives-core.md` / `layout-budget.md` / `reporting.md`，并保留 `self_check.py` + `verify_geometry.py` 两步）
- **当前内容要点**：54 图型；语义模式含 Context map → Architecture、Route strip → Timeline；内置 12 个脚本（`scripts/`）；仅仓库 checkout 可用的 verify-*/lint-* 不在本地包
- **保护点**：仅上述 SKILL.md 定制层；本地 SKILL.md 因中文 frontmatter 超过上游 24,000 字节上限，属有意保留
- **更新提示**：上游更新时整取上游目录（保留 LICENSE），然后重建 `SKILL.md`（本地 frontmatter + 上游正文 + 本地三段）

### 6. museon-cli — 封装

- **上游**：https://github.com/Museon-AI/museon-cli（SKILL.md 安装命令里的 wheel URL 即上游发布物）
- **本地角色**：安装 + 操作指南外壳，非复制上游代码
- **当前版本**：wheel pin **v3.13.0**（`https://github.com/Museon-AI/museon-cli/releases/download/v3.13.0/museoncli-3.13.0-py3-none-any.whl`）；操作契约靠 `museoncli schema` 动态发现
- **更新提示**：仅需更新 SKILL.md 安装 URL 中的版本号与文件名

### 7. vision — vendored + 改造

- **上游**：https://github.com/asuojun/claude-vision-skill
- **本地形态**：node `vision.js` + 多模型回退链 + `DASHSCOPE_*` 配置面（本地能力为上游超集）；上游为 Python 单文件路线
- **不合入**：上游 Python 版本、剪贴板读取通道（本地保留截屏/文件路径通道）

### 8. finesse-ui — 自研 + 部分派生

> **保护条款（用户确认）**：finesse-ui 经用户编写 + 蒸馏其它仓库后**已与任何原生 skill 不一致**。SKILL.md 主体、references 大部分、examples、design-md、scripts 均为用户原创/深度改写。**任何同步/更新只允许人工定点合入具体段落，禁止整文件、整目录覆盖或批量替换。**

- **派生来源**（分散于 references）：
  - `references/dials.md` — layout/motion/density anchors 派生自 taste-skill v2 §7（github.com/Leonxlnx/taste-skill，MIT）
  - `references/page-skeleton.md` — Hero hard rules 蒸馏自 taste-skill v2 §4.7（MIT）
  - `references/motion.md` — 决策框架/数值表/配方蒸馏自 emilkowalski/skills（MIT，React→vanilla JS 翻译）
  - `design-md/README.md` — design-md 语料来源 VoltAgent/awesome-design-md
- **License**：MIT（frontmatter）；仓库根 LICENSE 为 Penumbra-Noviter 本人
- **本地版本**：0.21.0
- **更新提示**：taste-skill 只影响 `dials.md`、`page-skeleton.md`，其余为本地演化，不要整文件覆盖

### 9. to-ppt（原 open-kimi-ppt）— 自研（逆向）+ 机制吸收

- **无上游 repo**：本地产物，逆向 Kimi 制作 PPT 的能力；依赖 Moonshot PPTD 格式 + neo-ppt 浏览器编辑器（`editor/neo-ppt/` 离线镜像）；PPTX 导出 WASM 本地打补丁（`scripts/local-export/export-pptd.mjs --no-sign`）
- **License**：本体无；吸收自 [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)（MIT © 2025-2026 Hugo He）→ `reference/planning-communication-contract.md`（六问沟通契约 + 阅读模式 + 素材偏离度/事实溯源）与 `reference/native-depth-checklist.md`（原生深度可编辑优先 + 交付验证），文件头标注来源
- **未吸收**：ppt-master 的 SVG→DrawingML 管线、preset_shape_svg/shape_boolean helpers、workflows/profiles 体系
- **命名**：前端/路由名为 `to-ppt`；npm 发布包名保留旧名 `open-kimi-ppt-skill`

### 10. neat-freak — vendored + 本地化重写

- **上游**：https://github.com/KKKKhazix/khazix-skills（路径 `neat-freak/`，用户 2026-08-13 确认）
- **本地版本**：**4.0.1-zh**（上游 4.0.1；SKILL.md 为本地整体重写，保留 v3 结构：六事实面完成合同、权限四档、轻量/完整双路径、真相矩阵、12 态发布状态机、两阶段汇报模板、最终自检 10 条）
- **本地结构**：`SKILL.md` + `references/`（agent-paths / governance / sync-matrix / verification）+ `scripts/audit-inventory.sh`；`evals/` 不引入
- **上游 4.0.1 同步口径**：SKILL.md 合入上游规则语义（编辑≠记录员、可信度顺序、发布证据、删除授权分档、只读/他人工作区边界、交接写进既有文档、记忆删除前留原因）并保留本地结构；SKILL.md 上游措辞与本地重写不直接对拷；已合入 4.0.1 的盘点边界与分类筛选口径（已有等效清单可复用、脚本软链/断链与跳过依赖缓存、脚本分类只供筛选、归档样例不作现行指令、链接去重与跨范围同文分别核对）。
- **script 现状**：`scripts/audit-inventory.sh` 为上游 v3（字段转义、软链/断链标注、`project-candidates` 分类、`GIT_OPTIONAL_LOCKS=0`、unborn HEAD 容忍）**保留本地平台裁剪**：平台目录无 `.agents`、规则链无 `.gemini`/`GEMINI.md`，`other-agent-rule-artifacts` 仅 6 项（`.cursorrules .windsurfrules .cursor/rules .qoder .trae .iflow`）
- **更新提示**：正文中文改写版人工合入；references 缺失时优先补齐上游 4 篇；script 合入上游新版本后重放上述平台裁剪

### 11. context-monitor — 自研（推断）· 已移除

- 已移除；功能与 ZCode/dsh 原生实时 token 占用监控重复。

### 12. project-kickoff — 自研

- 在 `project-kickoff/` 维护；按 Git 历史回溯，本地自研，无上游。

### 13. simplify-codebase — vendored + 适配

- **上游**：https://github.com/tt-a1i/simplify-codebase（"先证明，再删除"的代码简化审计/执行器；Survey 只读 / Change 授权修改 × Focused / Broad；9 字段证明记录制）
- **License**：MIT（© 2026 simplify-codebase contributors）
- **本地改动保留点**：
  1. description 中文触发词扩展（简化代码 / 删除死代码 / 清理冗余 / 减少复杂度 / 冗余审计 / 墓碑代码 / 交付前清理 / 临时代码清理）
  2. description 尾部路由边界（模块加深→improve-codebase-architecture，变更评审→code-review）
  3. 5 处 reference 链接文本改为完整路径反引号 `` `references/x.md` ``
  - 本地独有：`references/tombstone-code.md`
- **已与上游对齐**：Finding ID / Locus / Topology 三字段、ID 稳定性纪律、scan-friendly 交付段、Change 回执不得被地图替代；可视化 companion（`references/visual-reporting.md`、`visualization/` 29 文件、`docs/visual-report-example.md`）；`PRODUCT.md`；双语 README 与 `docs/validation.md`
- **不引入**：`.github/workflows/cleanup-map.yml`（上游 CI）
- **更新提示**：上游更新逐文件对账；保留上述 3 项 SKILL.md 本地改动与本地独有文件

### 14. reverse-skill（选择性吸收）— vendored + distilled

- **上游**：https://github.com/zhaoxuya520/reverse-skill（v1.0.1）
- **License**：主体 MIT（Copyright (c) 2026 zhaoxuya520）；`CTF-Sandbox-Orchestrator/` 为 GPLv3，**未吸收**
- **吸收清单**（4 个文件，3 vendored + 1 distilled）：
  1. `reverse-flow/references/frida-cookbook.md`（472 行，vendored，文件头来源标注）
  2. `reverse-flow/references/ollvm-deobfuscation.md`（501 行，vendored，文件头来源标注）
  3. `reverse-flow/references/apk-security-checklist.md`（230 行，vendored，文件头来源标注）
  4. `fetchflow/references/network-profile.md`（distilled：scope-contract 四档网络画像 + 离线样本合法化，fetchflow 术语改写）
- **本地接线**：`reverse-flow/SKILL.md`「Bundled resources」3 行引用；`fetchflow/SKILL.md`「Resource Guide」+「Workflow Step 0」+「Output Protocol」
- **更新提示**：只对账上述 4 个吸收文件；SKILL.md 侧为本地接线，勿被上游覆盖

### 15. writing-humanizer — distilled

- **上游**：https://github.com/op7418/Humanizer-zh（核心翻译自 blader/humanizer，参考 hardikpandya/stop-slop，知识基底为维基百科 Signs of AI writing）
- **License**：MIT，Copyright (c) 2026 歸藏
- **本地形态**：distilled——编辑约束优先级层 + 31 条模式目录（A-F 分类，三栏示例）；改写为 writing 家族子 skill（`disable-model-invocation: true` + `<what-to-do>/<supporting-info>`），含写作家族分工边界与触发词；`writing/SKILL.md` Step 4 接线；上游 `tests/` 不引入
- **更新提示**：只对账 31 模式清单与编辑约束层；SKILL.md 勿整文件覆盖

### 16. code-review（本地蒸馏补强）— distilled

- **上游**：https://github.com/affaan-m/everything-claude-code（取 `agents/code-reviewer.md` 与 `agents/silent-failure-hunter.md` 两处机制）
- **License**：MIT
- **吸收机制**：
  1. Report credibility gate（code-reviewer）：置信度过滤、Pre-Report Gate 四问、HIGH/CRITICAL 三件套证据、零发现合法、常见误报清单
  2. Silent-failure hunt（silent-failure-hunter）：Falsify 轴静默失败专项（空 catch、错误折 null/空数组、危险 fallback、丢失堆栈、泛化重抛、缺超时/回滚）
- **本地接线**：并入 `code-review/SKILL.md`（不新增独立 skill）；`references/falsify-pitfalls.md`、`references/negative-checklists.md` 等配套
- **更新提示**：同步时保留 §1 code-review 既有本地改动与本节内容；只对账 code-reviewer / silent-failure-hunter 两处

### 17. agent-reach — vendored（skill 文档层，已冻结）

- **上游**：https://github.com/Panniantong/Agent-Reach（Python 包形态；`agent_reach/skill/` 为 skill 文档源）
- **License**：上游 MIT；本地 frontmatter `homepage` 指向上游
- **本地形态**：MCP 优先 + 已装 CLI（opencli/bili/yt-dlp/gh/mcporter）混合路由；SKILL.md + 7 个 references（search/social/career/dev/web/video/finance），依赖用户独立安装上游 `agent-reach` CLI
- **冻结判定（用户 2026-11-24）**：上游已改为 `agent-reach` CLI 单入口结构（references 合并为 capabilities/maintenance/sessions 3 篇），与本地架构不可整取；跟随需先装 CLI 并重配 15 平台登录态、本地 7 篇 references 全废，维持本地版不引入。本地唯一吸收：SKILL.md「选路（先用 MCP，再走本地 CLI）」小节
- **挂起**：Boss直聘 channel（上游 16 平台 vs 本地 15）
- **更新提示**：保持冻结；若解冻需先决策是否替换为上游 CLI 单入口

### 18. simple-logic — distilled（cangjie-tools v2.5.0 生成）

- **来源**：《简单的逻辑学》（D. Q. McInerny）经 [cangjie-skill](https://github.com/kangarooking/cangjie-skill)（v2.5.0）蒸馏为 9 张能力卡 + 全书入口
- **本地形态**：`SKILL.md` + `references/`（overview / glossary / cheatsheet / capability-index）+ `references/capabilities/` 9 张能力卡（fallacy-detector、argument-evaluator、fact-confirmation、clear-communication、conditional-argument、quantifier-audit、define-terms、root-cause、attitude-check）
- **生成元数据**：`cangjie.bundle-id: bundle.simple-logic`、`cangjie.capability-count: 9`；再生成用同一 cangjie-tools 版本，勿手工混改元数据区
- **定位**：AGENTS.md「对抗性自检」执行层

### 19. life-decision-guide — distilled（已冻结）

- **上游**：https://github.com/eternity4719/HowToLiveBetter（《高性价比人生指南》，自带 `skills/life-decision-guide/SKILL.md`）
- **License**：Unlicense
- **本地形态**：只携带「怎么查、怎么排、怎么守边界」的规则，不内联正文条目；正文按需从本地仓库（`README.md` + `book/`）或远程浅克隆/curl 取用；frontmatter 仅 `name` + `description`（触发词：该不该/值不值/要不要/划不划算/怎么选/帮我决定/这样犯法吗/能领什么/先做什么/性价比）
- **本地改动**：规则化改写（执行流程/边界/验证）+ `examples/retest-prompts.md` 反测集；保留「第 0 步止损 / 五步流程 / 验证节」
- **冻结判定**：不引入上游的 `book/` + `index.tsv` 随包离线模式（本机无该产物，会指向不存在目录）；本地继续按仓库根 `index.html` 现算，缺索引时降级列原始标签
- **更新提示**：仅当上游改 `skills/life-decision-guide/SKILL.md` 规则原文时才需对账；正文更新不影响本地

### 20. v1.3 毕业三件（implement-spec / pr / retro）— vendored + 本地化改写

- **上游**：mattpocock/skills v1.3（`skills/engineering/` 正式 skill，随 §1 批次同步）
- **本地改动**：
  - `implement-spec`：原样 vendored，零改写
  - `pr`：`GLOSSARY.md` → `CONTEXT.md`；`CREDITS.md` 保留
  - `retro`：去 `writing-for-agents` 硬依赖（改读仓库 AGENTS.md + 需要时 `skill-authoring`）；`CLAUDE.md`/`AGENTS.md` → 仅 `AGENTS.md`；Files 节写作建议改为仓库约定
- **本地接线**：ask-matt 与 README 已登记
- **更新提示**：上游 retro 仍依赖 writing-for-agents，后续同步须重放本节改写；implement-spec/pr 可整文件跟随上游

### 21. ghidra-cookbook（reverse-flow 附加吸收）— distilled

- **上游**：https://github.com/NationalSecurityAgency/ghidra（Apache-2.0）
- **本地形态**：`reverse-flow/references/ghidra-cookbook.md`（134 行），聚焦 analyzeHeadless 批量工作流 + Version Tracking 版本比对；文件头标注来源/吸收日期/本机工具路径（`F:\tools\apps\ghidra`，check-tools.py 已验证）
- **接线**：`reverse-flow/SKILL.md`「Bundled resources」1 行引用
- **更新提示**：只对账本文件；reverse-flow 为本地 skill，SKILL.md 勿整文件覆盖

### 22. 本地自研 skill 群（无上游）

- **共同性质**：无上游、本地原创；License 一律随仓库根 MIT；无上游对账需求
- **distill-lesson**：AGENTS.md §3.5 知识库闭环的蒸馏（写）执行器——会话教训 → demo vault 原子笔记；frontmatter 强制 `summary` + `provenance`，缺来源不落盘
- **doc-scaffold**：文档体系审计流程——标准档四件套 + 可选 CODE_WIKI + DOCUMENTATION_STANDARDS 总表 + 机械检查；超长文档索引化（Workflow 3.5 + `scripts/long_doc_check.py`）
- **kb-search**：demo vault 经验实时检索（只读）——hy-memory 向量语义检索优先，server 停机/零命中自动落 grep 三步兜底链；与 distill-lesson 构成读写闭环
- **writing**：长篇写作编排层——核对已有产物文件判定阶段，路由三件套（fragments/shape/beats）与 writing-humanizer
- **fetchflow 主体**：采集+逆向薄编排（crawl/reverse/chain，Step 0 授权预检 + 四档网络画像）；吸收附件见 §14/§28
- **reverse-flow 主体**：guided RE 工作流（二进制/固件/APK/脚本/协议/样本）；吸收附件见 §14/§21
- **product-facets**：立项 on-ramp——从基调（交付意图 × 业务性质 × 质量强度）推导正交「面」
- **threat-model**：写码前 STRIDE 威胁建模 → 可验证安全需求清单

### 23. skill-authoring — distilled（三合一整合层）

- **来源**：整合 `skill-creator`（Anthropic，Apache-2.0：结构/工作流/脚本）+ `writing-great-skills`（Matt Pocock：词汇/失败模式）+ `writing-for-agents`（Matt Pocock：通用 agent 文档原则）；三个源 skill 已删
- **License**：Apache 2.0（`LICENSE.txt` 随附）；重发布按 Apache 2.0 处理并保留版权声明
- **本地演化**：ADR-002-hardening-dao-authoring-routing.md 记录与 dao-skill 的创作路由契约
- **更新提示**：无上游对账需求

### 24. officecli — 封装 + vendored 文档层

- **上游工具**：officecli CLI（officecli.ai 官方发布物，单二进制 .docx/.xlsx/.pptx CLI，无需 Office 安装；SKILL.md 内安装 URL `d.officecli.ai`）
- **本地形态**：SKILL.md 为 CLI 参考手册（L1 read → L2 edit → L3 raw XML 分层）+ 本机专用扩展段（L437「与文档插件族的内联契约，非上游」——载入 documents/presentations/spreadsheets 插件族设计规范后由 officecli 执行渲染）
- **更新提示**：CLI 语法以 `officecli help` 为准；CLI 本体升级独立于本 skill

### 25. quarkclouddrive — vendored（夸克官方 Skill）

- **上游**：夸克网盘官方发布 Skill（openclaw 生态分发，frontmatter `canonicalSkillId: quarkclouddrive_816db00f`）；无公开 repo，不可追踪更新
- **本地版本**：1.0.20
- **入库策略（.gitignore 白名单）**：仅入库 `SKILL.md` + `references/` + `scripts/`；运行态子目录（明文 accessToken / 搜索结果 / 日志）一律排除
- **硬约束**：`get-share-update-files` / `saveas-update` 成功后返回的 `msg` 必须原样展示、禁止改写（SKILL.md 与 ask-matt 双侧一致）
- **更新提示**：更新靠重新获取官方 Skill 包比对 frontmatter `version`，逐文件对账

### 26. dao-skill — 本地硬化版（已入库）

- **上游**：https://github.com/gnipbao/dao-skill（上游已停止维护；2027-01-01 按用户指示将本地硬化版纳入本仓库 Git，原嵌套 `.git` 移至 `D:/Deepseek harness/.dsh/dao-skill.git-backup-20270101`，不再独立 pull）
- **本地硬化层（随本仓库版本治理）**：
  - ADR-001 进化协议留出集 + 严格提升门（吸收 SkillOpt 验证门）
  - ADR-002 skill-authoring 创作路由契约（SKILL.md 路由节 + `references/routing-authoring-contract.md`）
  - ADR-003 评测时代升级：`references/evaluation-protocol.md` 评测协议四件套、语义判据、Iron Law / Delta-only 进 Non-Negotiables、行为夹具 19 case、repository allowlist 支持 ADR 前缀
  - 钩子行为验证：留出门 E3 确认（old/new 对照）、F1 语义冲突修复（Compound Requests 限定句 + 夹具 expected 对齐）、映射表适用域注记
- **定位**：skill 改进/进化循环的唯一控制者（元设计器/生命周期管理），README 域 0 行
- **同步**：不再跟随上游；若恢复上游更新，对照仓库外备份 `.git` 的历史手工合并

### 27. universal-exam-cram-coach — 机器特定外部 skill

- **形态**：实体目录，不随本仓库 git 分发（`.gitignore` 排除）；与 `.cc-switch` 侧内容镜像一致
- **来源**：无上游信息、无 git 历史——推断为 .cc-switch 侧独立维护的机器特定 skill
- **待办**：来源/许可待补——若为上游蒸馏则补登记，自研则在 .cc-switch 侧立档

### 28. fetchflow 内 REA 工具链引用（部分吸收 morluto/rea）

- **形态**：非独立 skill；rea 可移植机制吸收进 `fetchflow/modules/reverse/references/rea-toolchain.md` + 三处指针（`fetchflow/SKILL.md` Resource Guide、`modules/reverse/SKILL.md` 工具链分层节、`references/tool-matrix.md`）
- **来源**：https://github.com/morluto/rea（v6.8.0，MIT）
- **吸收范围**：仅决策层——覆盖面路由表、接入探针三档（MCP→CLI→回落）、Evidence 纪律 5 条、连接/恢复阶梯；不复制上游 552 行 SKILL.md 本体
- **本机状态**：已安装 rea-agents 6.7.0（npm 全局）；`rea setup --yes --client zcode --client dsh` 已注册 MCP（`~/.zcode/cli/config.json` + `D:\Deepseek harness\.dsh\cordis.patch.yml`，各带 `.rea.backup`），stdio 握手实测 207 工具
- **bundled skill 落点**：`rea setup` 将 `reverse-engineer-anything` 装入本仓库物理目录（`~/.zcode/skills/` 为软链），`.gitignore` 不入库（setup 自管、随 npm 升级覆盖）；工具细节权威源为该已装副本

### 29. writing-humanizer 吸收 lieflat-less-ai-tone 实测层（部分吸收）

- **形态**：非独立 skill；机制并入既有 `writing-humanizer`
- **来源**：https://github.com/larashero3-dotcom/lieflat-less-ai-tone（快照 commit `53160078`，2026-11-05），**CC BY-NC 4.0（© 2026 shiujan）**
- **吸收范围**：
  - `scripts/detect.py`（546 行）+ `scripts/report.py`（490 行）：纯 stdlib，原样 vendor，本地未改逻辑
  - `references/semantic-criteria.md`（语义层四类封闭判据，原样）
  - `references/measured-rules.md`（规则 1–13 / F 级指纹 / X 级永不改清单 / 改写原则 / 人审区）
  - `references/research-basis.md`（实验设计、判定门槛、测量失误、局限、参考值出处——压缩转录非原文）
  - `SKILL.md` 重构为双入口：默认一次润色 + 报告闸门（脚本检测 → 语义层判读 → 改前报告 → 确认 → 最小改写 → 复测对比）；原有 31 条模式移入 `references/patterns-31.md` 并交叉标注
- **本地改动点**：双入口编排；规则集与 31 条清单冲突裁决（规则集优先，X 级表否决权）；不复制上游 `RESEARCH.md` 全文与示例目录
- **许可边界（重要）**：上游 **CC BY-NC 4.0 非商用**；vendor 的脚本与规则文本**不随本仓库 MIT 授权**，商业使用需上游作者书面许可；新增文件保留上游署名；README「来源与许可」已单列
- **证据边界**：上游语料不入库，研究数字本地不可复算；skill 内已明确不得据研究语料断言单篇或作者/模型
- **同步方式**：上游新增或改判据时按对账流程；`detect.py` / `report.py` 上游改动优先原样合入，本地只改文档层

### 30. nature-skills 批次（25 个 skill + nature-shared）— vendored

- **上游**：https://github.com/Yuan1z0825/nature-skills（main 分支 `1486a1fe39fb175152ec4ee71b093bb4c26b2e41`，核对日期 2026-12-30）
- **License**：上游根 `LICENSE` 为 **Apache-2.0**；各 skill 目录自带许可保留原位——`nature-downloader/LICENSE` (MIT, © 2026 baihe26)、`nature-image2ppt/LICENSE` (MIT, © 2026 Image2PPT contributors / ningzimu)、`nature-gds-figure/UPSTREAM-LICENSE.txt` (MIT, © 2026 czechiuu)、`nature-paper2word/UPSTREAM-LICENSE.txt` (MIT, md-to-word)。未另行添加 LICENSE 副本（与 mattpocock 批次同处置）。
- **安装范围**：上游 `skills/` 下全部 26 个 `nature-*` 目录整目录 vendored 到库根，与上游逐文件一致（仅过滤 `__pycache__` / `.pytest_cache` / `.DS_Store` / `*.pyc` / `*.pyo`）；共 855 个文件。目录名即 slug。
- **本地改动保留点**：新增仓库自研入口 `nature`。为 26 个子目录补 `disable-model-invocation: true`，并在 `agents/openai.yaml` 中关闭隐式调用，保留用户直接点名和 `nature` 入口按需读取的能力。`nature-shared` 继续作为依赖包，不单独调用。治理登记（README / SKILL_MAP / ask-matt / skill-ecosystem）同步维护。
- **特殊事实**：
  - `nature-shared` 是共享引用支持包（`core/`、`journal-formats/`），被 `nature-writing`、`nature-polishing`、`nature-response`、`nature-reader`、`nature-paper2ppt` 等以 `../nature-shared/...` 相对路径引用；必须与其他 skill 同级共存，不单独调用。
  - `nature-rockmech` 引用 `../nature-polishing/static/fragments/...`，依赖 `nature-polishing` 同级存在。
  - `nature-proposal-writer` 的 frontmatter `name: researchwrite` 是上游为兼容既有安装有意保留（SKILL.md 明示迁移前勿改）；目录名与注册 slug 仍为 `nature-proposal-writer`，ZCode 按声明名 `/researchwrite` 调用，dsh 按目录名识别。
  - 部分 skill 有额外依赖（`requirements.txt`、`install.sh`、外部 CLI/服务，如 `nature-academic-search/install.sh`、`nature-downloader/requirements.txt`、`nature-image2ppt/requirements.txt`）；本库只安装文件，依赖按各 skill 的 README/SKILL.md 按需安装。
- **同步方式**：重新 clone 上游 → 将 26 个 `nature-*` 目录整目录覆盖（同样过滤）→ 重放本地 `disable-model-invocation` 与 `allow_implicit_invocation: false` 标记 → 核对 `../nature-shared` / `nature-polishing` 相对引用与新增依赖 → 更新本文件版本与 README「来源与许可」。`nature/SKILL.md` 与路由登记独立于上游批次维护。

---

## 同步流程

1. **查本文件**对应条目 → 拿到上游 URL、本地版本、本地改动保留点
2. **确认上游最新版本**（git clone / gh api / 上游 README）
3. **对账 diff**：以上轮同步锚点做「本地文件 vs 锚点快照」，CLEAN 整取 / MODIFIED 定点合入
4. **保留本地改动点**（每条目已列）。**自研/深度改写类（finesse-ui、to-ppt、neat-freak）默认只允许人工挑选合入，禁止任何形式的覆盖**
5. **同步后更新本文件当前状态**（本地版本 / 最近核对日期 / 改动保留点），批次过程记入 `DEV_LOG.md`
6. 若涉及 license 变化 → 同步更新对应 LICENSE 与 frontmatter

## 已知缺口

- [ ] skill-creator 的 Apache 2.0 LICENSE.txt 与 mattpocock 批次其余 skill 条款不协调（疑源自 anthropics/skills），重发布时注意
- [ ] agent-reach Boss直聘 channel 合入（用户挂起）
- [ ] universal-exam-cram-coach 来源/许可待补（§27）
- [ ] teach 上游已删 `GLOSSARY-FORMAT.md`，本地保留待用户确认删除
