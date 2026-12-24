# PROVENANCE — Skill 库来源登记

本文件记录 skill 库中每个 skill 的上游来源、本地版本与本地改动，是**更新 skill 库时的事实依据**。同步上游前先查本文件对应条目；同步后更新本文件的「同步日期 / 上游版本 / 改动摘要」。

判定口径：**vendored** = 直接复制上游文件；**distilled** = 蒸馏/改写，非逐字复制；**自研** = 无上游，本地原创；**封装** = 本地写的外壳 + 调用第三方工具。

**入库范围（2026-11-24 复核注记）**：磁盘 68 个 skill 中 4 个经 `.gitignore` 有意排除、不随 git 分发——`project-kickoff`（§12）、`dao-skill`（§26，外部实装自带 .git）、`universal-exam-cram-coach`（§27，机器特定）、`reverse-engineer-anything`（§28，`rea setup` 自管）；git 实际跟踪 64 个顶层 skill（另含 fetchflow 2 个嵌套模块文档）。

---

## 总览

| Skill | 类型 | 上游 | License | 本地版本 | 导入 | 可追踪更新 |
|---|---|---|---|---|---|---|
| cangjie-skill | vendored（官方 Release 包）+ 手工合入 main 修复 | [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill) | MIT（v2.5.0 起） | 2.5.0（+main #31/#32） | 2026-08-27 → 2026-09-16 更新 · 2026-09-27 合入 #31/#32 | ✅ |
| mattpocock 批次 ~46 个 skill | vendored | [mattpocock/skills](https://github.com/mattpocock/skills)（**用户 2026-08-13 确认**） | 见上游 | 无版本号 | 2026-08-06 | ✅ |
| skill-creator | vendored · **已移除 2026-08-29（91fb1a6）**，内容由 §23 skill-authoring 整合继承 | mattpocock/skills（随批次导入；Apache 2.0 LICENSE.txt 系上游随附） | Apache 2.0 | — | 2026-08-06 | ✅（并入批次） |
| vibehub | vendored | [oil-oil/vibe-hub-skill](https://github.com/oil-oil/vibe-hub-skill) | MIT | — | 2026-08-11 | ✅（config.json 已记） |
| zine-ui | distilled | [Zeejay0/gathered-scenes-zine-skill](https://github.com/Zeejay0/gathered-scenes-zine-skill) + photo-abstract-editorial（Codex） | personal non-commercial | 1.0.0 | 2026-08-11 | ✅ |
| diagram-design | vendored + 修复 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT | 2.6.246 | 2026-08-13 · 2026-09-16 同步 · 2026-09-27 同步 · 2026-10-23 同步 · 2026-11-24 同步 · 2026-12-14 同步 | ✅ |
| museon-cli | 封装 | [Museon-AI/museon-cli](https://github.com/Museon-AI/museon-cli) | — | wheel v3.13.0 | 2026-08-11 · 2026-09-27 更新 · 2026-10-23 更新 · 2026-11-24 更新 · 2026-12-14 更新 | ✅（wheel URL） |
| vision | vendored + 改造 | [asuojun/claude-vision-skill](https://github.com/asuojun/claude-vision-skill) | — | — | 2026-08-06 | ✅（README 已记） |
| finesse-ui | 自研 + 部分派生 | 派生自 taste-skill v2 / emilkowalski/skills / VoltAgent/awesome-design-md | MIT | 0.21.0 | 快照 2026-08-28 · v0.21.0，**非 mattpocock 内容** | 部分（仅派生源） |
| to-ppt（原 open-kimi-ppt） | 自研（逆向）+ 机制吸收 | 无主上游（Moonshot PPTD 格式；规划/原生深度机制吸收自 [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master)，MIT） | MIT 机制部分（吸收来源） | — | 2026-08-08 · 2026-10-23 更名+吸收 | ❌（机制部分可追踪） |
| neat-freak | vendored + 本地化 | [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills)（neat-freak/，用户 2026-08-13 确认） | — | 4.0.0-zh（上游 4.0.0 + 本地保留 v3 结构） | 2026-08-11 · 2026-11-24 同步 · 2026-12-14 核对（上游仅删 evals/，本地未引入） | ✅ |
| context-monitor | 自研（推断）／已移除 2026-09-20 | 无 | 无 | — | 2026-08-06 | — |
| project-kickoff | 自研 | 无（符号链接 → `.cc-switch/skills/project-kickoff/`） | 无 | 有 REVISIONS.md | 独立维护 | ❌ |
| simplify-codebase | vendored + 适配 | [tt-a1i/simplify-codebase](https://github.com/tt-a1i/simplify-codebase) | MIT | — | 2026-08-29 | ✅ |
| agent-reach | vendored（skill 文档层） | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | MIT（上游） | 15 平台（上游已 16） | 2026-08-26（未登记，本次补） | ✅（上游有更新未合入） |
| reverse-skill（选择性吸收） | vendored(3 refs) + distilled(1) | [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | MIT（主体；CTF 子包 GPLv3 未吸收） | v1.0.1 | 2026-09-01 | ✅ |
| writing-humanizer | distilled | [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)（← blader/humanizer + stop-slop + 维基百科 Signs of AI writing） | MIT | — | 2026-09-01 | ✅ |
| code-review（本地蒸馏补强） | distilled（补 2 机制） | [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code)（agents/code-reviewer + silent-failure-hunter） | MIT | — | 2026-09-01 | ✅ |
| simple-logic | distilled（cangjie-tools v2.5.0 生成） | 《简单的逻辑学》(D. Q. McInerny) 经 [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill) 蒸馏 | 原书文本衍生 | v2.5.0（生成器） | 2026-09-16 | — |
| ghidra-cookbook（reverse-flow 附加吸收） | distilled | [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra)（依据本地参考 clone `F:\tools\src\ghidra` 提炼速查，非逐字复制） | Apache-2.0 | — | 2026-09-22 | ✅（文件头标注） |
| life-decision-guide | distilled | [eternity4719/HowToLiveBetter](https://github.com/eternity4719/HowToLiveBetter)（《高性价比人生指南》自带 `skills/life-decision-guide/SKILL.md` 规则化，不复制正文） | Unlicense | — | 2026-09-22 | ✅（文件头标注） |
| implement-spec | vendored | mattpocock/skills（v1.3 毕业，`skills/engineering/implement-spec/`） | 见上游 | — | 2026-10-23 | ✅（并入批次） |
| pr | vendored | mattpocock/skills（`skills/engineering/pr/`，源头 Humanlayer show-me，CREDITS.md 已随附） | 见上游 | — | 2026-10-23 | ✅（并入批次） |
| retro | vendored + 本地化改写 | mattpocock/skills（`skills/engineering/retro/`） | 见上游 | — | 2026-10-23 | ✅（并入批次） |
| distill-lesson | 自研 | 无（AGENTS.md §3.5 蒸馏流程执行器） | 仓库根 MIT | — | 91fb1a6（2026-08-29） | — |
| skill-authoring | distilled（三合一整合层） | skill-creator（Anthropic，Apache-2.0）+ writing-great-skills / writing-for-agents（mattpocock） | Apache 2.0（随附 LICENSE.txt） | — | 91fb1a6（2026-08-29，同日删三个源 skill） | ❌（源已删，本地演化） |
| writing | 自研（编排层） | 无（路由三件套 + humanizer 接线） | 仓库根 MIT | — | 63f9946（2026-08-29） | — |
| fetchflow | 自研（编排主体；吸收附件见 §14） | 无（network-profile.md 吸收自 reverse-skill） | 仓库根 MIT | — | 91fb1a6（2026-08-29） | — |
| reverse-flow | 自研（工作流主体；吸收附件见 §14/§21） | 无（3 references 吸收自 reverse-skill，ghidra-cookbook 另计） | 仓库根 MIT | — | 91fb1a6（2026-08-29） | — |
| doc-scaffold | 自研 | 无（Model Fingerprint 文档体系审计沉淀） | 仓库根 MIT | — | 7c1d4e5（2026-09-05） | — |
| kb-search | 自研 | 无（demo vault 经验检索：hy-memory 向量 + grep 兜底） | 仓库根 MIT | — | c1392e1（2026-09-12） | — |
| officecli | 封装 + vendored 文档层 | officecli CLI（officecli.ai 官方发布物） | 见上游 | — | c1392e1（2026-09-12） | 部分（仅安装 URL） |
| product-facets | 自研 | 无 | 仓库根 MIT | — | 571b35c（2026-09-16） | — |
| threat-model | 自研 | 无（STRIDE 方法论规则化） | 仓库根 MIT | — | 571b35c（2026-09-16） | — |
| quarkclouddrive | vendored（官方 Skill） | 夸克网盘官方（openclaw 生态分发，frontmatter canonicalSkillId 随附） | 见上游 | 1.0.20 | 571b35c（2026-09-16）；.gitignore 白名单仅入库 SKILL.md/references/scripts | ❌（官方分发无 repo） |
| dao-skill | vendored clone + 本地硬化（外部实装） | [gnipbao/dao-skill](https://github.com/gnipbao/dao-skill) | 见上游 | 本地硬化未提交（D/E/F + evolution-protocol，不回推） | .gitignore 排除；自带 .git 独立 pull | ❌（本地补丁不回推） |
| universal-exam-cram-coach | 机器特定外部 skill（来源未登记） | 无上游信息（.cc-switch 侧存 real-backup-20260920） | — | — | .gitignore 排除；本地为 .cc-switch 内容镜像（2026-11-04 diff 一致） | — |

---

## 逐条详情

### 1. mattpocock 批次（~46 个 skill）— vendored

- **上游**：https://github.com/mattpocock/skills（"Skills for Real Engineers"，main 分支，无 tag 版本）
- **导入**：`77430e9 feat: 添加全部 skills 集合`（2026-08-06）+ `6af0bfd sync: 同步 mattpocock/skills 最新版本`（2026-08-06）
- **涉及目录**（77430e9 快照，含后来移除/改名者）：ask-matt, batch-grill-me, claude-handoff, code-review, codebase-design, context-monitor, design-an-interface, diagnosing-bugs, domain-modeling, edit-article, find-skills, finesse-ui, git-guardrails-claude-code, grill-me, grill-with-docs, grilling, handoff, implement, improve-codebase-architecture, improve-python-architecture, loop-me, migrate-to-shoehorn, neat(已移除), obsidian-vault, prototype, qa, request-refactor-plan, research, resolving-merge-conflicts, scaffold-exercises, setup-matt-pocock-skills, setup-pre-commit, setup-ts-deep-modules, skill-creator, tdd, teach, to-questionnaire, to-spec, to-tickets, triage, ubiquitous-language, vision, wayfinder, wizard, writing-beats, writing-fragments, writing-great-skills, writing-shape, wait-what
- **确认**：2026-08-13 用户确认整批（77430e9 导入的全部目录）均来自 https://github.com/mattpocock/skills
- **上游当前（main）目录结构**：`skills/` 下分 engineering / productivity / misc / in-progress / deprecated 五类；**deprecated 为空**，说明上游清理过一轮
- **本地有、上游当前 main 已无的目录**（导入时或上游历史中存在；同步时需区分「上游删除」vs「本地自研/另源」）：
  - 推断上游曾存在后被删：batch-grill-me、design-an-interface、edit-article、find-skills、improve-python-architecture、obsidian-vault、qa、request-refactor-plan、ubiquitous-language、skill-creator、writing-great-skills（旧 `neat/` 目录另属 khazix-skills 来源，见 §10，非 mattpocock 内容）
  - 本地自研/另源（与 mattpocock 无关，保留各自条目）：finesse-ui（§8）、context-monitor（§11）、vision（§7，来源 asuojun）
  - 注：以上「被删」基于当前 main 快照推断，删除时间可用上游 git 历史核实
- **本地是否改过内容**：未逐一记录，同步时用 `git diff <导入commit> <上游最新>` 对账
- **同步方式**：clone 上游 → 逐目录 diff → 合并上游改动（保留本地非官方条目）。
- **最近同步（2026-08-29）**：
  - 上游 head：`6654f6b`（2026-08-24，"feat: add 'Information access' category to retrospective skill"）；CHANGELOG 最新 1.2.3；github.com 直连被墙，经 gh-proxy.com 克隆
  - 34 个共有 skill 全部与上游对齐：30 个无本地改动者批量复制；4 个有本地改动者人工合并（code-review 保 Falsify 轴 + Reviewer posture、grilling 保钢人模式、implement 保交付标准/四状态报告、to-tickets 保切片规模上限）
  - **code-review 另有本地蒸馏补强（2026-09-01，§16）**：新增 Report credibility gate 小节 + Falsify 轴静默失败专项 + Step 4 子智能体 brief 约束——上游同步时保留，勿被上游覆盖（详见 §16）
  - 本地独有文件保留未动：research/findings-agent-ticket-sizing.md
  - 本地已删除者未恢复：writing-for-agents（上游仍有，本地有意删）、writing-great-skills、skill-creator（上游均已删）
  - **2026-08-29 用户决定**：删除 batch-grill-me、design-an-interface、edit-article、find-skills、qa、request-refactor-plan、ubiquitous-language（7 个，未 commit，git 可恢复）；保留 improve-python-architecture、obsidian-vault；上游新增的 implement-spec、retro **用户决定暂不引入**（依赖本地已删的 writing-for-agents / 任务图体系，尚属 in-progress）
- **2026-09-16 核对**：上游 head `959a8e9`（2026-09-15）。自上次同步点 `6654f6b` 后上游仅两处变动：retro deterministic-checks（本地未引入，维持原决定）、link-skills misc 收录逻辑（本地无此 skill）。**34 个共有 skill 无内容变更，无需重新同步。**
- **2026-09-27 复核**：上游 09-15 后 13 个提交逐一核对文件面——全部集中在新增的 `skills/in-progress/pr/SKILL.md`（pr skill，09-17 加入当日即移入 in-progress）与 `skills/in-progress/retro/SKILL.md`（retro，本地未引入）；唯一触及 ask-matt 的提交 `4cfa4cd2` 是移除 pr 登记（本地 ask-matt 无 `/pr` 行，无交集）。**本地 34 个共有 skill 零内容变更，维持不引入；pr/retro 依既有 in-progress 不引入决定挂起。**
- **2026-10-23 复核**：上游 v1.3（09-29）将 implement-spec / pr / retro 从 in-progress 毕业为正式（`skills/engineering/`）。10-06~10-19 共 54 个提交，触及本地共有 skill 的修复全部**定点合入**（每个 skill 保留本地定制）：
  - wizard：`template.sh` 取上游修复版（readline 移除、.env 引号、symlink、EOF、opener warning；SKILL.md 零差异）
  - diagnosing-bugs：步 2 补 #1209 强制变异落地验证句（`CONTEXT.md` 保留本地约定）
  - tdd：补 #1192 seam 取舍句（`CONTEXT.md` 保留本地约定）
  - teach：补 #1183 workspace 路径锚定 + quiz 答案位置多样句
  - grilling：补 #706 «Word each question so "yes" accepts...» 句（钢人模式等本地内容保留）
  - wayfinder：补 #1181 四处纪律说明（仅 wayfinder 标签 / 真实 id 交叉引用 / research 不开 PR / 按 label 解析 ticket 类型）
  - ask-matt：补 #1206 机制句（先读目标 skill 的 SKILL.md 再断言/跳过）；9 域路由、CONTEXT 化等本地定制保留
  - to-tickets：补「Omit this section when blockers were set as native edges」句（本地切片上限定制保留，sub-issue 语义本地已含）
  - implement：补 #1196 ticket reference 句 + #1198 Skill tool 调用二处（本地栈级坑/交付标准/四状态保留）
  - setup-matt-pocock-skills：补 #1197 label 创建句；`issue-tracker-github.md`/`issue-tracker-gitlab.md` 取上游修复版（gh 命令简化、外部 PR 走 `gh pr list`、sub-issues endpoint）；`domain.md` 的 CONTEXT 化、triage-labels 本地措辞、Done-when 保留
  - handoff / claude-handoff：本地定制已覆盖上游 #272/#562 修复（固定落盘路径 / 无 shell 插值传参），**零改动**
  - **2026-12-20 teach 本地扩展（非上游，上游同步时必须回放）**：① 新增 `QUIZ-FORMAT.md` + SKILL.md「Quiz bank and provenance」段——quiz 只从 `./quiz-bank.json` 出题、三标签（🟢/🟡/⚠️）；② `LEARNING-RECORD-FORMAT.md` 增可选 `next_review` 字段 + SKILL.md「Review loop」段——把上游只写在原则里的 spacing 落成可执行排程（1→3→7→14→30 天阶梯）。动机：teach 有教学法无证据纪律，exam 有证据纪律无教学法，两者互补项各自补齐。回放方式：上游更新 SKILL.md 后重新插入这两段（以 HTML 注释 `本地扩展（非上游）` 为锚），`QUIZ-FORMAT.md` 为本地独有文件、上游无同名文件。
  - **2026-12-24 teach 复习工作区收敛（本地扩展，非上游）**：新增 `WORKSPACE.md` 并与 exam-cram 的 review-workspace 契约对齐——学生面收敛为 `README.md` + `lesson/` + `reference/` + `test/`：mission/sources/preferences/复习行进 README，glossary 进 `reference/`，teach 题源移到 `reference/_assets/quiz-bank.json`，通用 assets 移到 `reference/_assets/`；五个 `*-FORMAT.md` 改为描述对应段落的格式，旧课程按原位只读复用、不做迁移。
  - code-review：本地深度定制版（credibility gate / manifest / 单轴 / 四轴 / negative checklists / falsify-pitfalls）为上游 #1208 的超集，**零改动**
  - 毕业三件评估见 §21。

**最近同步（2026-12-14 全量核对）**：上游 head `dc4eb4d`（2026-12-13），自 11-24 同步点 `d653911` 后 **43 提交 / 33 文件**。逐文件对账（本地 vs `d653911` 快照判定「无本地改动」＝整取上游 HEAD，「有本地改动」＝定点合入）后：
  - **整取（本地与上轮同步点逐字一致）**：`domain-modeling/ADR-FORMAT.md`、`implement-spec/SKILL.md`、`prototype/SKILL.md`、`setup-matt-pocock-skills/issue-tracker-{github,gitlab,local}.md`、`wayfinder/SKILL.md`、`wizard/template.sh`、`teach/LEARNING-RECORD-FORMAT.md`/`teach/GLOSSARY-FORMAT.md`
  - **定点合入（保留本地定制）**：`ask-matt`（three on-ramps / 每票只需 ticket+spec / implement 先提交再评审——9 域路由保留）；`code-review`（`git diff --merge-base` + untracked 纳入 manifest，可评审未提交改动——四轴/credibility gate/manifest/单轴全部保留）；`domain-modeling`（bounded context 链接，CONTEXT 命名保留）；`implement`（ticket+spec 取文、提交→code-review→修复提交）；`improve-codebase-architecture`（grilling + domain-modeling 双调用）；`tdd`（Mock drift 反模式）；`to-tickets`（Parent (optional)）；`grilling`（不再边探索边提问；done = every fact looked up）；`setup-matt-pocock-skills`（bounded context 取代 monorepo 信号、symlink 编辑目标、GitLab MR 句、Done 段瘦身——AGENTS.md 唯一/CONTEXT.md 保留）；`handoff`（文档头写时间 + 声明可能过期——固定落盘路径保留）；`setup-ts-deep-modules`（0 modules cruised 提示 + type-only 深导入/circular 配置）
  - **未引入**：`retro` 的 `writing-for-agents` 依赖句（本地已去依赖改写）；上游 `handoff` 改存临时目录（本地固定 `D:\Desktop\Craft\handoff` 为刻意设计）；上游新 in-progress `perfect-docs`（按 in-progress 不引入惯例，与 chief-of-staff/software-factory 同处置）
  - **挂起待决**：上游 `teach` 删除了 `GLOSSARY-FORMAT.md`（判为 orphaned）并从 `LEARNING-RECORD-FORMAT.md` 去掉其交叉引用——本地保留该文件（正文无引用，删除属破坏性动作，待用户确认）

**移除（2026-12-16）**：`improve-python-architecture` 从库中删除（上游 2026-08-29 起已无此目录，本地此前按「保留」处理，现收敛为单一入口）。其职能由 `improve-codebase-architecture` 覆盖——该 skill 本无语言绑定，Python 代码库同样适用。同步改动：`ask-matt`（`/improve-python-architecture` 路由行并入 `/improve-codebase-architecture` 句并注明语言无关）、`README`/`SKILL_MAP`（删登记行，codebase 版描述补「语言无关」）、`improve-codebase-architecture/references/candidate-persistence.md`（共享契约收敛为单源）、`project-kickoff/references/closeout.md`（去掉「Python 项目换」句）。§1 第 76 行「2026-08-29 保留 improve-python-architecture」是当日决策的历史记录，按原样保留。

### 2. skill-creator — vendored · 已移除（2026-08-29）

- **已移除**：91fb1a6（2026-08-29）删除目录；其结构/工作流/脚本由 **§23 skill-authoring** 三合一整合继承（Apache 2.0 LICENSE.txt 随 skill-authoring 延续）。本节保留作 license 溯源
- **上游**：mattpocock/skills（用户 2026-08-13 确认整批来源；上游当前 main 已无此目录，属导入后上游删除）
- **License**：仓库内自带 `LICENSE.txt`（Apache 2.0）——Apache 2.0 是 anthropics/skills 的特征、mattpocock 系内少见；若重发布此 skill 请按 Apache 2.0 条款处理并保留版权声明
- **导入**：随 mattpocock 批次 `77430e9`

### 3. vibehub — vendored（来源记录最规范）

- **上游**：https://github.com/oil-oil/vibe-hub-skill（skills/vibehub 路径）
- **License**：MIT，Copyright (c) 2026 oil-oil
- **记录**：`vibehub/LICENSE` 末尾 + `vibehub/vibehub.config.json`（schemaVersion 1，siteUrl/repositoryUrl/skillPath 齐全）
- **导入**：`fdc181e`（2026-08-11）
- **2026-09-16 核对**：上游 head `8d77154`（2026-09-10，「明确 Skill 功能、首次使用与执行边界」）。逐文件 diff 后确认**本地版 = 上游当前内容 + 本地「## 边界」小节（finesse 分工）+ 本地 LICENSE**，本地已是超集，无需合入。
- **2026-12-14 核对**：上游 head `260e745`（2026-12-03，「honor HTTP(S)_PROXY for term lookups behind a system proxy」）。`skills/vibehub/SKILL.md` 与本地逐字 diff 后，**差异只有本地多出的两段**（「## 边界」小节 + skill-root 路径解析纪律），上游正文零新增内容，**无需合入**；代理修复在本地 `scripts/vibehub.mjs` 侧是否已覆盖未评估（本地脚本为自维护副本，非本次范围）。

### 4. zine-ui — distilled

- **上游 1**：https://github.com/Zeejay0/gathered-scenes-zine-skill（拾景纸刊）— personal, non-commercial use only，商业使用需作者书面许可；共享输出需保留署名 "Visual language: 拾景纸刊 by @Zeejay0"
- **上游 2**：photo-abstract-editorial（Codex skill，2026-08-09 下载）— 无 license，作参考材料
- **License**：personal non-commercial，**不覆盖于 finesse-ui 的 MIT 条款**
- **导入**：`fdc181e`（2026-08-11）
- **本地改动**：蒸馏为三路径（实景拼贴/影像蒸馏/抽象记忆面板），继承 finesse-ui craft floor
- **2026-09-16 核对**：上游 head `b9edb83`（2026-09-03，「Consolidate Live edition files into one skill folder」结构重组）。本地为 distilled 深度改写，不整目录跟随；核对内容语义未变，暂不更新。

### 5. diagram-design — vendored + 上游缺陷修复

- **上游**：https://github.com/cathrynlavery/diagram-design（作者 Cathryn Lavery，littlemight.com，MIT）
- **本地版本**：**2.6.27（2026-09-16 同步上游 main @`9874ad7`，plugin manifest 2.6.27）**；同步前为 2.2（27 型精简版）
- **导入**：2026-08-13（用户交付 `D:\Desktop\downloads\diagram-design-main`），**未 commit**
- **2026-09-16 同步内容**：
  - 上游 2.2 → 2.6.x 为 **40 型完整版**：新增 semantic-patterns 行为路由、animation 动画层、Excalidraw 导入、Non-Latin（韩/繁中/西里尔）标签指南、profiles/doctor/export-registry 等通用 reference、13 个扩展型（polar/waterfall/treemap/sankey/fishbone/wardley/kanban/journey/deployment/dependency/uml-class/story-map/db-schema）及其 example HTML
  - 本地 86 个上游新增文件拷贝（新 type references/assets/脚本）；17 个共有 references 取上游新版；4 个脚本（drawio/mermaid/excalidraw_extract.py、self_check.py）取上游新版并清 pycache
  - SKILL.md 以上游正文为基底，**重放本地定制层**：frontmatter 40 型双语触发词（when_to_use/user-invocable/argument-hint/version 2.6.27/license MIT）、finesse 继承段（Inherited constraints）、Origin & license 段、本地 onboarding gate 5 分支话术
  - assets 同名文件（example-*.html、template*.html、index.html）**保留本地版未覆盖**（内容级微调无法判归属，防误删本地成果）
- **本地修复的 4 个上游缺陷**（同步时勿被上游覆盖）：
  1. style-guide gate 检测旧皮肤 token（rust #b5523a）→ 统一为 style-guide.md 实际值（atomic-tangerine #eb6c36）——**上游新版 SKILL 的 gate 已采用 #eb6c36 值，本修复并入本地 gate 段**
  2. style-guide.md Inversion rule 遗留旧皮肤色 rgba(28,25,23) → 当前 ink rgba(45,49,66)——**上游 2.6.27 仍未修，本次同步后已重新应用**
  3. 4 个 type 参考文档承诺的 11 个 `*-extended` 示例文件在上游 main 也不存在 → **上游新版已改为文档内置完整示例（如 type-process.md §12），从根上解决，无需再改**
  4. reference 文件为 CRLF 行尾，grep 校验需 `tr -d '\r'`
- **frontmatter 改造**：本地加了 when_to_use/user-invocable/argument-hint，description 双语触发词，version 展平（现 2.6.27）
- **更新提示**：assets 同名文件为本地保留版，下次同步前先 diff 判定归属；style-guide Inversion 修复与 gate 段为本地保护点
- **2026-09-27 同步内容**（2.6.27 → 2.6.34，上游 main HEAD `cea465e`，monorepo 化后 skill 本体在上游 `skills/diagram-design/`）：
  - **新增 heatmap 全套**：`references/type-heatmap.md` + 3 个 example（light/dark/full）；marimekko/streamgraph 规格并入 `type-treemap.md`/`type-line.md`（各 3 个 example）
  - **output-spec 增 print-a3-landscape 预设**；`assets/template*.html` 补 Noto Sans/Serif KR·TC 字体栈（SVG 导出 CJK 字体修复落地）；`index.html` 功能大改（state-lifecycle tab、a11y 修复等）
  - **gate 段升级为上游 6 分支 + profiles 机制**（本地 `references/profiles.md` 与上游一致，属接线补齐）；SKILL.md 40 型 → **41 型**，frontmatter version 2.6.34，双语触发词补 heatmap
  - **style-guide**：取上游版（保留新增 `ink-strong` token）+ **重放本地 Inversion 修复**——上游 2.6.34 该行仍是旧皮肤色 `rgba(28,25,23)→rgba(250,247,242)`，本地修复版为 `rgba(45,49,66)→rgba(245,245,245)`（本次已重放）
  - **assets 12 个 differ 经行尾归一化 diff 判定无本地定制痕迹 → 整取上游**（解除「无法判归属」困境）；verify-* 引用：新增 type 文档引用的仓库根 `scripts/verify-*.py` 不在 vendored 副本，验证路径保持 SKILL.md 指向 bundled `self_check.py`（既有惯例）
  - 验证：`python3 scripts/self_check.py assets/example-heatmap.html` 通过；清理 `__pycache__`
- **保护点现状（2026-09-27 复核）**：style-guide Inversion 修复仍需每次同步重放（上游持续未修）；gate 段本地 5 分支话术已被上游 6 分支 + profiles 取代并已采纳；assets 同名文件保护解除（本次整取）；`ink-strong` token 为上游新增保留
- **2026-10-23 同步内容**（2.6.34 → 2.6.119，上游 192 提交，skill 目录 287 文件）：
  - **新图型 4 个（41 → 45 型）**：service blueprint（#360，visibility line 语法）、architecture delta（Before/After + Changes ledger）、exploded axonometric（分解轴测，AI-stack/keyboard/phone/unboxing 等 example）、axonometric plan（轴测平面，campus/coffee-shop/warehouse example）；architecture containment 并入 type-architecture（scope 语义）
  - **新增 bundled 导出脚本**：`scripts/export_svg.py` + `scripts/export_png.py`（#354 Playwright PNG 渲染器打包）；`references/export.md` 重写为导出流程所有权文档（本地此前无 export 通道脚本）
  - **新增 references**：`primitives-core.md`（markup 与连接器规则长文，SKILL.md 正文瘦身迁出）、`layout-budget.md`（4px 网格/每型复杂度预算明细，SKILL.md 仅留通用预算表）、4 个新 type 文档；SKILL.md 从展开版改回引用式（细节由 refs 承担）
  - **皮肤迁移**：上游 accent `#eb6c36` → **`#bf4520`**（burnt-tangerine，4.5:1 达标）、soft/link 派生值更新、verify-contrast 校验；gate 检测值随迁（本地旧 gate 段 `#eb6c36` 检测已随之更新）；style-guide 取上游新版后**重放本地 Inversion 修复**（上游 L53 仍 `rgba(28,25,23)→rgba(250,247,242)`，本地版 `rgba(45,49,66)→rgba(245,245,245)`）
  - **import 大批修复**：Mermaid（分号头、invisible links、单行 state notes、whitespace pipe、BOM、fence 内样例）、Excalidraw（嵌套深度报错）、draw.io（visible=0 隐藏单元格）；export 修复（svg-only/png-only 排除规则、CSS media 条件保留、RGBA alpha 合成、CDATA 解包、嵌套 icon、CSS 选择器字面量保留、CSS paint 引用转义）
  - **self_check 增强**：viewBox 外内容检测（#408）、doctor 默认 headless Chromium 探测（#434）、gallery 导航折叠（#361）
  - 本地定制层保留：frontmatter 双语 45 型触发词（description/when_to_use/argument-hint 补 4 新型）、version 2.6.119、Inherited constraints、Origin & license、Loading guide（45 型）；assets 全域整取上游（无本地定制痕迹，与上轮判定一致）
  - 验证：5 个 example（service-blueprint/exploded/architecture-delta/axonometric-plan/heatmap）`self_check.py` 全过；SKILL.md 引用 refs 全存在（finesse-ui 的 design-dna/anti-cheap 为跨 skill 声明引用，非本目录缺失）
- **保护点现状（2026-10-23 复核）**：style-guide Inversion 修复已再次重放（上游 2.6.119 仍未修）；gate 段随上游新皮肤值更新；assets 全域整取后无独立保护点；下次同步只需重放 Inversion + 跟随 SKILL 基底重放本地定制层
- **2026-12-14 同步**（2.6.174 → **2.6.246**，上游 main @`d6783b4`，2026-12-13；自 `0eeda75`（2.6.174）后 30 提交 / 43 文件 / +8551 行）：
  - **图型 52 → 54**：新增 **packet structure**（定宽数据包字段按位偏移/长度定位，`references/type-packet-structure.md` + 3 example）与 **procedure chart**（人员与表单流经行政程序：交接/等待/检查/归档，AFMAN 38-102 符号，`references/type-procedure-chart.md` + 3 example）
  - **新增 shipped presets**：`references/presets/blueprint.md` / `graphite.md` / `mono-print.md`（各 240 行，按命名 profile 方式加载，与 (f) 分支打通）
  - **新增交互文档形态**：`assets/template-explore.html`（Architecture / Data flow 的交互拓扑，theme switch + 键盘焦点 + 过滤器，SKILL.md §变体与 §新建流程同步接线）
  - **新增脚本**：`scripts/mcp_server.py`（MCP 服务面）、`export_pdf.py`（PDF 导出）、`report_issue.py`、`verify_problem_investigation.py`（805 行）；`mermaid_extract.py` 大幅重写（+3311 行）、`excalidraw_extract.py` / `plantuml_extract.py` / `drawio_extract.py` 跟进、`self_check.py`（+216）与 `verify_geometry.py`（+493，含重叠检测与「move X right 36px」式可执行修复指引）
  - **SKILL.md 变更**：unattended runs 分支（无人值守时取 (e) 默认皮肤并在交付物旁声明，不静默）、§新建流程由 6 步变 7 步（先 self_check + verify_geometry 出可执行修复，再 render-and-look）、隐藏式披露列入 anti-pattern、§2/§3/§9 表述随 54 型更新
  - **本地定制层保留**：frontmatter 中文描述 + 双语触发词（补 包结构图/程序图，argument-hint 补 `packet-structure|procedure-chart`）、version 2.6.246、Inherited constraints、Origin & license、Loading guide（54 型）；assets / references / scripts **全域整取上游**（仅本地 `LICENSE` 保留，上游无 skill 目录内 LICENSE）
  - 验证：12 个脚本 `py_compile` 全过；`self_check.py` 对 packet-structure / procedure-chart / heatmap 三个 example 全 OK；`verify_geometry.py` 对 procedure-chart 0 findings；SKILL.md 74 处引用仅 3 个「缺失」均为跨 skill 声明引用（finesse-ui 的 design-dna/anti-cheap）与 `type-*.md` 通配
- **保护点现状（2026-12-14 复核）**：**style-guide Inversion 修复保护点退役**——上游 2.6.246 已自行修为 `rgba(45,49,66)→rgba(245,245,245)`，本次直接取上游版；assets 全域整取后无独立保护点；下次同步只需跟随 SKILL 基底重放本地定制层（Inherited constraints / Origin & license / Loading guide / 中文 frontmatter）

### 6. museon-cli — 封装

- **上游**：https://github.com/Museon-AI/museon-cli（SKILL.md 安装命令里的 wheel URL 即上游发布物）
- **本地角色**：安装 + 操作指南外壳，非复制上游代码
- **导入**：`fdc181e`（2026-08-11）
- **2026-09-16 更新**：wheel pin v0.5.9 → **v0.6.0**（上游 2026-09-12 release，asset `museoncli-0.6.0-py3-none-any.whl`）
- **2026-09-27 更新**：wheel pin v0.6.0 → **v0.7.2**（上游 09-21/09-22 releases：staff 运营读工具、Actor 批量复制/移动、campaign 周期快照；SKILL.md 仅改安装 URL，操作契约靠 `museoncli schema` 动态发现，无需改指南）
- **2026-10-23 更新**：wheel pin v0.7.2 → **v0.14.0**（上游 10-10~10-17 五个 release：publish 域大扩展——排程发布已完成视频、TikTok 图集、复用帖内声音作 BGM，另有 schedule/账号批量操作等；SKILL.md 仍仅改安装 URL，操作契约靠 `museoncli schema` 动态发现）
- **2026-11-24 更新**：wheel pin v0.14.0 → **v3.3.0**（上游版本号跳到 3.x；本次 release `8f34c2c`，wheel `museoncli-3.3.0-py3-none-any.whl` 已实测 HTTP 200 / 528992 字节）。期间 3.1.0~3.3.0 集中在 ugc sourcing（创作者检索）、campaign staff 权限模型（operator → PM）与 command contract revision；`operator-user-id`/`--no-operators` 已退役，但本地 references 未硬编码任何 CLI flag（`grep operator-user-id` 零命中），SKILL.md 一行 URL 改完即闭合
- **2026-12-14 更新**：wheel pin v3.3.0 → **v3.13.0**（上游 release v3.13.0，`4dd883b` feat(hireaicreator) staff-only 声明；wheel `museoncli-3.13.0-py3-none-any.whl` 实测 HTTP 200 / 588577 字节）。SKILL.md 仍只改安装 URL，操作契约靠 `museoncli schema` 动态发现

### 7. vision — vendored + 改造

- **上游**：https://github.com/asuojun/claude-vision-skill（README.md 内记录 clone 地址）
- **本地改动**：`9b36024`（2026-08-11）精简脚本与 SKILL 文档
- **导入**：`77430e9`（2026-08-06）
- **2026-09-16 核对**：上游 head `fa5ca17`（2026-08-11，PR #9 剪贴板读取）——本地改造版无该能力，评估后**暂不合入**（本地已有截屏/文件路径通道，剪贴板路径收益低）
- **2026-11-24 核对**：上游 head `1780387`（2026-10-22，PR #6 新增 `vision.py` Python 版 + portable 修复）——上游走 Python 单文件路线，本地是 node `vision.js` + 多模型回退链 + `DASHSCOPE_*` 配置面（本地能力是上游的超集），**不合入**；剪贴板通道维持 9-16 判定不合入
- **2026-12-14 核对**：上游 head 仍为 `1780387`（自 2026-10-22 后零提交），维持 11-24 判定，**无动作**

### 8. finesse-ui — 自研 + 部分派生

> **⚠️ 保护条款（2026-08-13 用户确认）**：finesse-ui 经用户编写 + 蒸馏其它仓库后，**已与任何原生 skill 不一致**。SKILL.md 主体、references 大部分、examples、design-md、scripts 均为用户原创/深度改写。**任何同步/更新操作只允许人工定点合入受影响的具体段落，禁止整文件、整目录覆盖或批量替换。** 更新后必须人工复核保护条款涉及的改动未丢失。

- **来源声明**：无统一 origin 段，派生来源分散于 references：
  - `references/dials.md:3` — layout/motion/density anchors 派生自 taste-skill v2 §7（github.com/Leonxlnx/taste-skill，MIT）
  - `references/page-skeleton.md:18` — Hero hard rules 蒸馏自 taste-skill v2 §4.7（Leonxlnx，MIT）
  - `references/motion.md:359` — 决策框架/数值表/配方蒸馏自 emilkowalski/skills（github.com/emilkowalski/skills，React→vanilla JS 翻译）
  - `design-md/README.md:9` — design-md 语料来源 VoltAgent/awesome-design-md（github.com/VoltAgent/awesome-design-md）
- **License**：MIT（frontmatter）；仓库根 LICENSE 为 Penumbra-Noviter 本人
- **本地版本**：0.21.0（演进自导入时的初版；快照 2026-08-28）
- **更新提示**：taste-skill 只影响两个 reference 文件（dials.md、page-skeleton.md），其余为本地演化；上游更新时**不要整文件覆盖**

### 9. to-ppt（原 open-kimi-ppt）— 自研（逆向）+ 机制吸收

- **无上游 repo**：`756d46d`（2026-08-08）"逆向 Kimi 制作 PPT 的能力"；2026-10-23 更名 `to-ppt`（`git mv`，300 文件全量跟踪）
- **依赖**：Moonshot AI 的 PPTD 格式 + neo-ppt 浏览器编辑器（`editor/neo-ppt/` 为离线镜像）；官方 PPTX 导出 WASM 本地打补丁（`scripts/local-export/export-pptd.mjs --no-sign`）
- **License**：本体无（自研逆向）；**2026-10-23 吸收 PPT Master 规划机制（MIT © 2025-2026 Hugo He）**：新增 `reference/planning-communication-contract.md`（六问沟通契约 + 阅读模式 + 素材偏离度/事实溯源）与 `reference/native-depth-checklist.md`（原生深度可编辑优先 + 交付验证），均蒸馏改写为 PPTD 语境，文件头标注来源；SKILL.md 接线两处（step2 后 communication contract planning gate、step3 前 native depth editable-first）+ frontmatter 名称/触发词通用化（去 Kimi 绑定，补中文触发词）
- **更名登记**：ask-matt `/open-kimi-ppt` → `/to-ppt`（Content & design 段）、README 域 5 行替换、PROVENANCE 总览行更新；`npx open-kimi-ppt-skill serve` 的 npm 发布包名**保留旧名**（外部发布物，未重发，正文引用不变）
- **未吸收**：ppt-master 的 SVG→DrawingML 管线、preset_shape_svg/shape_boolean helpers、workflows/profiles 体系（与 PPTD DSL 生成路线冲突，引入 13K 文件工程不划算）；其 13106 文件仓库仅作机制参考（临时 clone `D:\tmp\ppt-master` 可删）
- **2026-10-23 kickoff 消费（TD-007/TD-008，四轴期末 0 阻断）**：
  - **音频旁白**（`eaf5098` + `79f8958`）：`Page.audio?` 字段（相对路径/URL、禁 base64、200MiB 上限）→ `patch_audio` 纯 zip 后处理（media part/CT Override 五 MIME 映射/slide rels/1px 隐藏播放 shape/根级 `p:timing` playFrom(0) 叙述模板）——与元素动画既有 timing 优先合并、降级替换+告警（WASM 会为动画写根级 timing 已实测锁定）；`postprocess_pptx` 统一两条导出路径（patch_transitions→patch_audio→verify_output）；`verify_output` 增 audioSlides/audioParts 断言；异常防御（IncompleteRead 包装/slide 存在性前置/KeyError 归一）
  - **布尔运算**（`e17855d` + `f02ae04`）：`scripts/boolean_path.py` CLI 五操作（union/combine/intersect/subtract/fragment，shapely unary_union/XOR/intersection/difference/polygonize）+ JSON 几何输入（rect/ellipse/polygon 对齐 PPTD bounds）+ 输出 `{paths,viewBox}` 直写 PPTD `shapeName:"custom"`；`orient(p,-1)` 外环 CW/内环 CCW 对齐镂空约定；坐标 1 位小数；±1e6 有限性校验（F1/F2 修）；退化环丢弃+告警（F3 修）；viewBox=保留路径包围盒（F4 修）；shapely soft 依赖 exit 3+提示；新增 `reference/boolean_shapes.md`（五操作/CLI/schema/样例）+ pptd.md custom path 指针 + shapes.md 指针
  - **文档接线**（期末）：SKILL.md step3「Page audio & scripted shapes」+ step5 音频验证项；pptd.md Page 接口补 `audio` 字段
  - 验证：音频 84 测试 + 布尔 63 测试（147 全绿），真实导出 zip 深断言 + 布尔 CLI 实测 + PowerShell/Office 打开冒烟为开放项（本机无 PowerPoint）；四轴期末审核 0 阻断（非阻断 10 条落债 TD-011~020 + 4 项文档增量）

### 10. neat-freak — vendored + 本地化（来源已确认）

- **上游**：https://github.com/KKKKhazix/khazix-skills（路径 `neat-freak/`），**用户 2026-08-13 确认**
- **上游结构**：SKILL.md（v3.0.0）+ `evals/` + `references/`（agent-paths / governance / sync-matrix / verification）+ `scripts/`（audit-inventory.sh）
- **本地结构**：SKILL.md + **references/（agent-paths / governance / sync-matrix / verification）+ scripts/audit-inventory.sh（2026-08-13 从上游补齐）**；版本与上游一致（3.0.0）。evals/ 未带入（正文不引用，保持轻量）
- **本地改动**：
  - description 由 `>-` 块式压缩为单行式
  - 新增 `when_to_use` frontmatter（上游无）
  - 2026-08-13 补齐缺失的 4 个 reference + audit-inventory.sh，正文 6 处引用已验证闭合（注意：SKILL.md 为 CRLF 行尾，校验引用需 `tr -d '\r'`）
- **导入**：`fdc181e`（2026-08-11，移除旧 `neat/` 目录并改名）。旧 `neat/` 目录（77430e9 导入时 name 已是 neat-freak）推断同为 khazix-skills 来源的早期引入
- **2026-09-16 核对**：上游 `neat-freak/` 路径自 2026-08-13 后**零提交**（上游 9-16 的 aihot v1.7.1 更新是另一 skill），无需更新
- **2026-11-24 同步**：上游 neat-freak 已升至 **4.0.0**（仓库 HEAD `76fc0f8`，2026-11-18），正文是一次整体重写（202 行 → 129 行，从「六事实面合同 + 完整矩阵」改为「先列全 → 找差异 → 改 → 记忆 → 核对汇报」单一流程）：
  - **合入的规则改进**：① 「编辑，不是记录员」（追加式更新判为失败信号，收尾后文件应变短或持平）；② 可信度顺序明确为 代码/运行态 > 用户当场决定 > 文档 > 记忆；③ 「合并了不等于部署了，部署了不等于用户看到」三档发布证据口径；④ 删除授权分档（「清工作区」≠「收拾文档」，后者先列候选）+「文件旧/体积大/被 ignore/会话已结束都不构成可删证据」；⑤ 只读请求与「别人的未提交改动」边界；⑥ 交接写进接手者必读的现有文档，不为交接新造固定文件；⑦ 记忆删除前先保住仍有效的原因/踩过的坑/退役提醒。
  - **保留本地内容**（本地已是上游 v3 之上的增强，v4 反而砍掉）：六事实面完成合同与状态词表、权限四档、轻量/完整双路径、真相矩阵 8 字段、发布状态机 12 态、两阶段汇报模板、最终自检 10 条。**v4 把这些压成隐含流程，本机项目需要显式状态词与清场 gate，故不跟随。**
  - `references/agent-paths.md` 跟随上游更新平台事实（Claude Code 2.1.277 读 AGENTS.md 的优先级、`@路径` 导入四层、Skills 插件命名、Codex `~/.agents/skills` 与 `$CODEX_HOME/plugins/cache`、旧 `$CODEX_HOME/skills` 按遗留副本处理、官方复核入口换域名）；**本地 references 保留**（v4 正文瘦身后的核心细节仍在 references，本地四篇只做了事实更新，未删本地独有表格）。
  - 版本号本地改为 **4.0.0-zh**（跟内容，不跟上游 SKILL.md 的删减）。
- **更新提示**：正文为中文改写版，同步上游时人工合入；若上游更新 references，优先把缺失的 4 个 reference 文件补齐而非只更新 SKILL.md
- **2026-12-14 核对**：上游 head `d7d6b2b`（2026-12-10）。自 `76fc0f8` 起唯一触及 `neat-freak/` 的提交是 `e9a59f4`「清理技能安装目录并统一测试与发版打包结构（1.4.3）」，**净变化只有删除 `evals/`**（本地从未引入 evals/）——SKILL.md 与 references 零改动，**无需合入**。

### 11. context-monitor — 自研（推断）· 2026-09-20 已移除

- 77430e9 导入时即存在；中文内容、无 LICENSE、无来源标记 → 判为自研。若实际来自某处请补记（条目已删，git 历史或本存档可溯）
- **移除（2026-09-20）**：功能与主力 agent（ZCode / dsh）的原生实时 token 占用监控重复，用户拍板删除

### 12. project-kickoff — 自研（独立位置）

- **物理位置**：真实维护位置 `/c/Users/Administrator/.cc-switch/skills/project-kickoff/`（独立目录，自带 REVISIONS.md / TO-TICKETS.md）。本仓库目录**原为符号链接、现为实体镜像**（2026-11-04 核对：LinkType 空、内容与 .cc-switch 侧 diff 一致），不随 git 分发（.gitignore 有意排除）
- **同步**：在 .cc-switch 真实位置维护；镜像化后两侧需人工对齐，同步任一侧后 diff 核对

### 13. simplify-codebase — vendored + 适配（dao-skill 评估后入库）

- **上游**：https://github.com/tt-a1i/simplify-codebase（"先证明，再删除"的代码简化审计/执行器；Survey 只读 / Change 授权修改 × Focused / Broad；9 字段证明记录制；5 个 references + docs/validation.md + agents/openai.yaml + 双语 README）
- **License**：MIT（© 2026 simplify-codebase contributors）
- **导入**：2026-08-29；来源 `D:\Desktop\downloads\skill respority\simplify-codebase-main\simplify-codebase-main\`（下载物为双层目录，有效根在内层）
- **dao-skill 评估**：E1 结构级 78/100，Trust Gate PASS；P0 无；仅做最小适配（见下）
- **本地改动**（同步上游时保留以下三处即可）：
  1. description 中文触发词扩展（原版仅"代码简化/熵回收"→ 补 简化代码 / 删除死代码 / 清理冗余 / 减少复杂度 / 冗余审计 / 墓碑代码 / 交付前清理 / 临时代码清理）
  2. description 尾部加路由边界：模块加深→improve-codebase-architecture，变更评审→code-review
  3. 5 处 reference 链接文本改为完整路径反引号标记 `` `references/x.md` ``（dao-skill 检索约定）
  4. 证明记录 9 字段精简为 7 字段（去 Finding ID/Locus/Topology，留 Candidate/Burden/Reachability/Rationale/Cut/Consequence/Confidence/Proof/Net effect 中与本地工作流契合的 7 个）；新增墓碑代码段落（`references/tombstone-code.md`，本地独有）
     - **2026-11-24 撤销该精简**：视觉伴随层的 `visualization/cleanup-map.schema.json` 与 `references/visual-reporting.md` 均要求稳定 Finding ID（Finding 导航/深链接按 ID 索引），去 ID 会与已引入的渲染器冲突。已合入上游的 Finding ID / Locus / Topology 三字段，本地定制 4 项减为 3 项。
- **放置决策**：独立 skill（不路由进 ask-matt / improve-codebase-architecture 等），model-invoked 触发，接线方式与库内 diagram-design 同构
- **2026-09-16 同步**：上游 9-04 新增「可视化 companion」能力——合入 `references/visual-reporting.md`、`visualization/`（29 文件：render-cleanup-map.mjs + archify-core 渲染器 + schema + examples + tests）、`docs/visual-report-example.md`；SKILL.md 并入 visual companion 段落（保留本地 7 字段体系，不引入冲突的 Finding ID 条款）。`.github/workflows`（CI）与 `PRODUCT.md`（产品说明）不引入
- **2026-11-24 同步**（上游 main @`5da55ef`，2026-09-04；本地此前停在 9-16 快照，SKILL.md 落后上游一段）：
  - SKILL.md 合入上游三处：证明记录补 Finding ID / Locus / Topology 三字段 + 「Finding ID 在单次运行内保持稳定、不臆造行号/owner/关系、未知事实标 unresolved」段；「Deliver the result」补 scan-friendly 交付纪律（先给结果、不复述搜索过程、不重复同一证据、不留空小节）+ 「Change 回执不得被 Cleanup Map 替代」句
  - `PRODUCT.md` 本次引入（可视化产品定位与渐进披露原则，本地 README 现在引用它的目录树；上轮判定「不引入」的依据是该文件当时未被任何本地文档引用，本次 README 结构树已对齐上游、引用它才成闭环）
  - `README.md` / `README.en.md` / `docs/validation.md` 对齐上游：证明记录补「所有权边界/符号/文件/行号」项、Cleanup Map 内置说明（无需另装 Archify，Node.js ≥18、无 npm 依赖、不外链字体）、「生成可视化伴随报告」用例、可视化是 proof record 的视觉伴随物而非替代、仓库结构树补 PRODUCT.md / visual-reporting.md / visualization/ / visual-report-example.md、validation.md 补 renderer 的 15+30 测试与已知边界三条
  - **未引入**：`.github/workflows/cleanup-map.yml`（CI，本仓库不跑上游 CI）
- **更新提示**：上游更新时逐文件对账；SKILL.md 需保留上述本地改动（现 3 项），其余文件可整体覆盖
- **2026-12-14 核对**：上游 head `5da55ef`（2026-09-04）与 11-24 同步点相同，**零新提交，无动作**

### 14. reverse-skill（选择性吸收）— vendored + distilled

- **上游**：https://github.com/zhaoxuya520/reverse-skill（v1.0.1，2026-08-08 release）
- **License**：主体 MIT（Copyright (c) 2026 zhaoxuya520）；`CTF-Sandbox-Orchestrator/` 为 GPLv3 —— **GPL 子包未吸收**
- **导入**：2026-09-01，来源 `D:\Desktop\downloads\skill respority\reverse-skill-main\`
- **吸收方式**：只取高价值 references，**未引入路由矩阵/脚本链/MCP 全家桶**（评估：48 skill 路由包对当前体系属过度设计）
- **吸收清单**（4 个文件，3 vendored + 1 distilled）：
  1. `reverse-flow/references/frida-cookbook.md`（472 行，vendored；文件头有来源标注）
  2. `reverse-flow/references/ollvm-deobfuscation.md`（501 行，vendored；文件头有来源标注）
  3. `reverse-flow/references/apk-security-checklist.md`（230 行，vendored；文件头有来源标注）
  4. `fetchflow/references/network-profile.md`（distilled：吸收 scope-contract 四档网络画像+离线样本合法化概念，fetchflow 术语改写，非逐字复制）
- **本地接线**：
  - reverse-flow/SKILL.md「Bundled resources」新增 3 行引用
  - fetchflow/SKILL.md「Resource Guide」+「Workflow Step 0」+「Output Protocol」补 network-profile 引用与字段
- **验证**：全部 .py 语法 OK；`check_target.py` 冒烟通过（本地路径 → ALLOW）
- **2026-09-16 核对**：上游 head `7e2097f`（2026-09-03，docs-only 安全集成记录），与吸收的 4 个文件无交集，无需更新
- **更新提示**：上游更新时只对账上述 4 个吸收文件；SKILL.md 侧改动为本地接线，勿被上游覆盖
- **2026-12-14 核对**：上游 head `b972ad0`（2026-11-14）。对账 3 个 vendored reference（`frida-cookbook.md` / `ollvm-deobfuscation.md` / `apk-security-checklist.md`）——**上游文件与本地版逐字一致，差异仅为本地文件头的来源标注三行**（`> 来源 / Source: …` / `> 吸收 / Vendored: …`），**无需合入**。`network-profile.md` 为 distilled，本不逐字跟随。

### 15. writing-humanizer — distilled（dao-skill 模式 F 自化吸收）

- **上游**：https://github.com/op7418/Humanizer-zh（"去中文 AI 味" skill；核心翻译自 blader/humanizer，实用部分参考 hardikpandya/stop-slop，知识基底为维基百科 [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)）
- **License**：MIT，Copyright (c) 2026 歸藏
- **导入**：2026-09-01，经 gh-proxy.com 克隆验证后蒸馏（github.com 直连被墙）
- **吸收方式**：distilled 而非 vendored —— 2026-09-27 起以线上游 09-23 修订为基底：编辑约束优先级层 + 31 条模式目录（A-F 分类、改写前/改写后/保留三栏示例 = 可移植机制）；改写为 writing 家族子 skill 格式（`disable-model-invocation: true` + `<what-to-do>/<supporting-info>`），新增与三件套的分工边界与触发词
- **本地接线**：
  - 新增 `writing-humanizer/SKILL.md`（唯一文件）
  - `writing/SKILL.md`：Step 4 新增"成文后润色（去 AI 味）"路由 → writing-humanizer；description 补去 AI 味触发词；通过标准/边界同步更新
- **放置决策**：并入 writing 家族作润色 pass（不是第四写作阶段，不路由进 ask-matt）
- **验证**：dao-skill `quality_check.py` 结构检查通过（E1）；行为抽查含 5 核心规则 + 24 模式 + 质量评分自检
- **2026-09-16 核对**：上游仅 README 安装方式更新（npx 一键安装），与本地 distilled 内容无关，无需更新
- **2026-09-27 对账（已合入）**：上游 09-23 commit `f4518a8`「preserve meaning and author voice」为结构性重写——新增编辑约束优先级层（保信息/保确定程度 > 编辑范围 > 作者声音 > 模式清单）、31 模式 A-F 分类（PR 39 结构）、输出/文件保护与受保护内容规则；本地 SKILL.md 正文以新结构为基底重放，保留本地触发词与写作家族分工边界；上游新增 `tests/`（check_structure.py + fixtures）未引入（本地单文件分布式）
- **更新提示**：上游更新时对账 31 模式清单与编辑约束层即可；writing-humanizer 为本地改写版，SKILL.md 勿整文件覆盖

### 16. code-review（本地蒸馏补强）— distilled（dao-skill 模式 F 自化吸收）

- **上游**：https://github.com/affaan-m/everything-claude-code（ECC，140K+ stars；取 `agents/code-reviewer.md` 与 `agents/silent-failure-hunter.md` 两处机制）
- **License**：上游 MIT
- **导入**：2026-09-01；本地路径 `D:\Desktop\downloads\skill respority\ECC-main\ECC-main\`
- **吸收方式**：distilled，只取 2 个高杠杆机制，不引入 ECC 整体体系（68 agents / 数百 skills 对 ZCode 单链属过度设计）：
  1. **Report credibility gate**（来自 code-reviewer）：置信度过滤（>80% 才报）+ Pre-Report Gate 四问（能否引具体行/能否说具体失败模式/是否读过上下文/严重级是否站得住）+ HIGH/CRITICAL 必须三件套证据 + 零发现合法 + 常见误报清单——直击 LLM 审查者编造发现/严重级通胀的失败模式
  2. **Silent-failure hunt**（来自 silent-failure-hunter）：Falsify 轴内新增静默失败专项——空 `catch {}`、错误折成 null/空数组、危险 fallback、丢失堆栈、泛化重抛、缺超时/回滚
- **本地接线**：`code-review/SKILL.md` 新增 `## Report credibility gate` 小节；Falsify 轴定义与 Step 4 子智能体 brief 同步补静默失败 + gate 约束；与既有 Falsify/Reviewer posture 本地改动合流
- **放置决策**：并入既有 code-review skill（同一 root/trigger，merge 优于 create），不新增独立 skill、不路由进 ask-matt
- **验证**：YAML frontmatter 解析通过（E1）；通读防矛盾；无独立 judge（E2 未做，dry-run 级）
- **2026-09-16 核对**：上游 ECC head `8321021`（2026-09-12，fix memory 目录遍历），与本地吸收的 code-reviewer/silent-failure-hunter 两处无交集，无需更新
- **更新提示**：上游同步时保留 §1 所列 code-review 既有本地改动 + 本 §16 新增内容，勿整文件覆盖；上游更新时只对账 code-reviewer/silent-failure-hunter 两处

### 17. agent-reach — vendored（skill 文档层，2026-09-16 补登记）

- **上游**：https://github.com/Panniantong/Agent-Reach（Python 包形态：`agent_reach/` + channels/backends/guides + `agent_reach/skill/` 为 skill 文档源）
- **License**：上游 MIT；本地 frontmatter `homepage` 已指向上游
- **导入**：2026-08-26（本地 SKILL.md 时间戳）；PROVENANCE 首次登记于 2026-09-16
- **本地形态**：skill 文档层（SKILL.md + 7 个 references：search/social/career/dev/web/video/finance），依赖用户独立安装上游 `agent-reach` CLI（pip/pipx）
- **本地改动**：SKILL.md 双语触发词 + 路由表 + 零配置命令 + check-update 提醒；references 为上游 docs 的精简适配
- **2026-09-16 核对**：上游 head `a19a171`（2026-09-15）新增 **Boss直聘 channel（#627）**，平台数 15→16，career 分类需更新（`channels/boss.py` + `references/career.md` 增补 + SKILL 平台数/路由）。**用户 2026-09-16 未选、2026-09-27 复核仍稳定但继续挂起，待下轮执行**
- **2026-10-23 核对**：上游 10-07 四个提交（SKILL.md conda env 泄漏修复 / 删仓库 CLAUDE.md / 停止推荐无关 PyPI 包）——本地 SKILL.md 系改写版、grep 无 conda/私有路径泄漏，均无交集；**Boss直聘 channel 用户于 2026-10-23 仍未选，继续挂起**（本次批次未执行）
- **2026-11-24 核对**（上游 main @`8d9ecc1`，2026-11-24；已到 v3.x）：上游对 `agent_reach/skill/` 做了**结构性重写**——SKILL.md 换成 `agent-reach` CLI 单一入口（`agent-reach channels` / `<渠道> <动作>` / `read <链接>`，含 error.code 处置表、专用浏览器登录契约、并发额度）、references 由 7 个分类文档改为 capabilities/maintenance/sessions 三篇、frontmatter 去掉本地依赖的触发词块。本地版是 MCP 优先 + 已装 CLI（opencli/bili/yt-dlp/gh/mcporter）混合路由，**用户 2026-11-24 拍板维持本地版**：跟上游需先 pip 装 `agent-reach`、重配 15 平台登录态，且本地 7 篇 references 全废，收益不抵。**本地唯一吸收**：SKILL.md 补「选路（先用 MCP，再走本地 CLI）」小节（上游此机制本地此前只有零散约定）。Boss直聘 channel 随之继续挂起。
- **2026-12-14 核对**：上游 head `3bf3f00`（2026-12-12，release 1.6.2）。上游仍为 CLI 单入口结构，与本地 MCP 优先架构不可整取；**维持 11-24 冻结判定，不引入**。若后续要跟，需先决策「装 agent-reach CLI + 重配 15 平台登录态」是否值得替换本地 7 篇 references。
- **更新提示**：合入时对账上游 `agent_reach/skill/` 的 SKILL.md 与 career.md，保留本地路由表/触发词结构

### 18. simple-logic — distilled（cangjie-tools v2.5.0 生成）

- **来源**：《简单的逻辑学》（D. Q. McInerny）全书经 [cangjie-skill](https://github.com/kangarooking/cangjie-skill)（v2.5.0）拆书蒸馏为 9 张能力卡 + 全书入口
- **导入**：2026-09-16（cangjie-tools v2.5.0 生成，committed 73f763e）
- **本地形态**：整书入口 SKILL.md + `references/`（overview / glossary / cheatsheet / capability-index）+ `references/capabilities/` 9 张能力卡（fallacy-detector、argument-evaluator、fact-confirmation、clear-communication、conditional-argument、quantifier-audit、define-terms、root-cause、attitude-check）
- **生成元数据**：`cangjie.bundle-id: bundle.simple-logic`、`cangjie.capability-count: 9`
- **定位**：AGENTS.md「对抗性自检」的执行层——Falsify/评审需要具名检查表时调用其能力卡（fallacy-detector / argument-evaluator / root-cause）；ask-matt 路由见其 Reasoning underneath 小节
- **上游同步**：再生成/模板升级用同一 cangjie-tools 版本，勿手工混改「生成元数据」区

### 19. life-decision-guide — distilled

- **上游**：https://github.com/eternity4719/HowToLiveBetter（《高性价比人生指南》，仓库自带 `skills/life-decision-guide/SKILL.md`）
- **License**：Unlicense（公有领域，可自由复制、修改、分发）
- **导入**：2026-09-22
- **本地形态**：只携带「怎么查、怎么排、怎么守边界」的规则，不内联任何条目标题/数字/法条——正文按需从上游仓库（本地 `README.md` + `book/`，或远程浅克隆/curl）取用；frontmatter 仅 `name` + `description`（含触发词：该不该/值不值/要不要/划不划算/怎么选/帮我决定/这样犯法吗/能领什么/先做什么/性价比）
- **本地改动**：规则化改写（按 AGENTS.md 执行期交互协议风格组织执行流程/边界/验证）+ 新增 `examples/retest-prompts.md` 反测集
- **验证**：frontmatter 结构合规（仅 name+description）；正测应能答出并指回「第 x 节第 y 条」，反测应触发第 0 步止损或明确说「书里没写」
- **更新提示**：上游只更新正文（README + book/）时本文件无需改动；仅当上游改 `skills/life-decision-guide/SKILL.md` 的规则本身时才需对账
- **2026-11-24 核对**（上游 main @`49fceab`，2026-11-16）：上游改了两处规则面，**均未引入**——① 「随包自带 `references/book/`」离线打包模式（上游新增的可分发形态，本机没有该包，本地走「本地仓库 / 远程浅克隆 / curl 单文件」三条既有路径，引入会指向不存在的目录）；② `index.tsv` 预计算性价比档（上游打包产物，本机无该文件，本地仍按仓库根 `index.html` 现算并在缺索引时降级为列原始标签）。另有 `人群=` 成本标签、法定审限措辞、`第 x 步` 标题层级等小修，属正文取用面（本 skill 不内联正文），无需改本地。**本地 `第 0 步止损 / 五步流程 / 验证节` 与 `examples/retest-prompts.md` 保持不变。**
- **2026-12-14 核对**：上游 head `2e42ee1`（2026-12-09，核实摘录 `[sic]` 拼写）。仓库仍带 `book/` 目录与 `index.tsv` 打包形态，**维持 11-24 冻结判定不引入**；其余为正文取用面小修（本 skill 不内联正文），无动作。

### 20. v1.3 毕业三件（implement-spec / pr / retro）— vendored + 本地化改写

- **上游**：mattpocock/skills v1.3（2026-09-29 将三件从 in-progress 毕业为 `skills/engineering/` 正式 skill；此前 09-16/09-27 两轮均因「in-progress 不引入」挂起）
- **用户 2026-10-23 拍板**：三个全引入，retro 做本地化改写
- **导入**：2026-10-23，随 mattpocock 批次从上游 HEAD 复制
- **本地改动**：
  - `implement-spec`（40 行）：原样 vendored，零改写——调 Skill tool `tdd`/`code-review` 与 `/setup-matt-pocock-skills` 均为本地已有 skill，依赖闭合
  - `pr`（170 行）：仅 1 处本地化——`GLOSSARY.md` → `CONTEXT.md`（本地领域文档约定）；`CREDITS.md` 保留（Humanlayer show-me 来源）
  - `retro`（44 行）本地化改写 3 处：① 第 1 步 `Call the Skill tool with writing-for-agents` → 读仓库 AGENTS.md 约定 + 需要时调 `/skill-authoring`（本地已删 writing-for-agents，#1240 上游仍硬依赖，故改写而非原样引入）；② `CLAUDE.md`/`AGENTS.md` → 仅 `AGENTS.md`（本地约定不保留 CLAUDE.md）；③ Files 节 writing-for-agents 建议 → 仓库自身 AGENTS.md 约定 + skill-authoring 文档风格。7 类环境改进候选（导航/自动检查/编码标准/全局 AGENTS.md/工具经济/no-ops/信息访问）与 Implementation vs Review 机制原样保留
- **本地接线**：ask-matt 四处——main flow Yes 分支补 `/implement-spec`、closout 段补 `/pr` 与 `/retro`、Context hygiene 补 retro 运行时机、diagnosing-bugs 段恢复 retro post-mortem；README 域 2 加 implement-spec/pr、域 3 加 retro，总数 64→67；PROVENANCE 本条目
- **验证**：三件 frontmatter 解析合规（retro/pr/implement-spec 均 `disable-model-invocation: true` 或适用）；ask-matt 四处插入位置正确且无 retro 死引用（writing-for-agents 零残留于三件）
- **更新提示**：上游 retro 仍依赖 writing-for-agents，后续同步须重放本 §21 的三处改写；implement-spec/pr 可整文件跟随上游

### 21. ghidra-cookbook（reverse-flow 附加吸收）— distilled

- **上游**：https://github.com/NationalSecurityAgency/ghidra（Apache-2.0）
- **导入**：2026-09-22，依据本地参考 clone 提炼（`F:\tools\src\ghidra`，稀疏检出，HEAD `d6192cb`）
- **本地形态**：`reverse-flow/references/ghidra-cookbook.md`（134 行），聚焦 analyzeHeadless 批量工作流 + Version Tracking 版本比对两条主线
- **本地改动**：非逐字复制，系依官方文档（`GhidraDocs/GhidraClass/Intermediate/HeadlessAnalyzer.html` + 安装目录 `support/analyzeHeadlessREADME.html`）提炼的实践速查；文件头标注来源/吸收日期/本机工具路径（`F:\tools\apps\ghidra`，check-tools.py 已验证）
- **接线**：`reverse-flow/SKILL.md`「Bundled resources」新增 1 行引用（本批次）
- **验证**：本机 `F:\tools\apps\ghidra` 的 `analyzeHeadless` / `ghidraRun` 可用（check-tools.py 通过）；命令骨架与官方 README 一致
- **更新提示**：上游更新时对账本文件即可；reverse-flow 为本地 skill，SKILL.md 勿整文件覆盖

### 22. 本地自研 skill 群（无上游，2026-11-04 补登记）

- **共同性质**：均无上游、本地原创；License 一律随仓库根 MIT；无上游对账需求，本地自由演化
- **distill-lesson**（91fb1a6，2026-08-29）：AGENTS.md §3.5 知识库闭环的蒸馏（写）执行器——会话教训 → demo vault 原子笔记；frontmatter 强制 `summary` + `provenance`，缺来源不落盘
- **doc-scaffold**（7c1d4e5，2026-09-05）：Model Fingerprint 文档体系审计沉淀为可复用流程——标准档四件套 + 可选 CODE_WIKI + DOCUMENTATION_STANDARDS 总表 + 三道 pre-commit 机械检查；含 dao 评估六项修复（门禁档位自适应/跨平台 pre-commit 等）
- **kb-search**（c1392e1，2026-09-12）：demo vault 经验实时检索（只读）——hy-memory 向量语义检索优先，server 停机/零命中自动落 grep 三步兜底链；与 distill-lesson 构成知识库读写闭环
- **writing**（63f9946，2026-08-29）：长篇写作编排层——核对已有产物文件判定阶段，路由三件套（fragments/shape/beats）与 writing-humanizer；编排而非第四种写法
- **fetchflow 主体**（91fb1a6，2026-08-29）：采集+逆向薄编排（crawl/reverse/chain，Step 0 授权预检 + 四档网络画像）；其吸收附件 network-profile.md 已登记于 §14
- **reverse-flow 主体**（91fb1a6，2026-08-29）：guided RE 工作流（二进制/固件/APK/脚本/协议/样本）；吸收附件 3 references 与 ghidra-cookbook 已登记于 §14/§21
- **product-facets**（571b35c，2026-09-16）：立项 on-ramp——从基调（交付意图 × 业务性质 × 质量强度）推导正交「面」，逐面设计校验
- **threat-model**（571b35c，2026-09-16）：写码前 STRIDE 威胁建模 → 可验证安全需求清单（入工单 acceptance criteria）

### 23. skill-authoring — distilled（三合一整合层，2026-11-04 补登记）

- **来源**（SKILL.md L51 自带声明，随附 ADR-001-integrate-creation-layer.md）：2026-08-27 整合三 skill——`skill-creator`（Anthropic，Apache-2.0：结构/工作流/脚本）+ `writing-great-skills`（Matt Pocock：词汇/失败模式）+ `writing-for-agents`（Matt Pocock：通用 agent 文档原则）
- **导入**：91fb1a6（2026-08-29）——同一提交删除三个源 skill，本 skill 为整合继任
- **License**：Apache 2.0（LICENSE.txt 随附，继承 skill-creator 条款）；重发布按 Apache 2.0 处理并保留版权声明
- **本地改动**：整合层持续本地演化；ADR-002-hardening-dao-authoring-routing.md 记录与 dao-skill 的创作路由契约（dao 侧上游 clone 零改动、authoring 侧承载声明）
- **更新提示**：三个源 skill 均已删（上游亦删），无上游对账需求

### 24. officecli — 封装 + vendored 文档层（2026-11-04 补登记）

- **上游工具**：officecli CLI（officecli.ai 官方发布物，单二进制 AI-friendly .docx/.xlsx/.pptx CLI，无需 Office 安装；SKILL.md 内安装 URL `d.officecli.ai`）
- **本地形态**：SKILL.md 为 CLI 参考手册（vendored 基底，L1 read → L2 edit → L3 raw XML 分层）+ **本机专用扩展段**（L437「与文档插件族的内联契约，非上游」——载入 documents/presentations/spreadsheets 插件族设计规范后由 officecli 执行渲染）
- **导入**：c1392e1（2026-09-12）
- **更新提示**：CLI 语法以 `officecli help` 动态发现为准（SKILL.md 明令禁止猜语法）；CLI 本体升级独立于本 skill

### 25. quarkclouddrive — vendored（夸克官方 Skill，2026-11-04 补登记）

- **上游**：夸克网盘官方发布 Skill（openclaw 生态分发格式，frontmatter `canonicalSkillId: quarkclouddrive_816db00f`）；官方分发无公开 repo，不可追踪更新
- **本地版本**：1.0.20
- **导入**：571b35c（2026-09-16）
- **入库策略（.gitignore 白名单）**：仅入库 `SKILL.md` + `references/` + `scripts/`；运行态子目录（明文 accessToken / 搜索结果 / 日志，按宿主 agent 命名）一律排除
- **硬约束**：`get-share-update-files` / `saveas-update` 成功后返回 `msg` 必须原样展示、禁止改写（SKILL.md 与 ask-matt 路由双侧一致）
- **更新提示**：更新靠重新获取官方 Skill 包比对 frontmatter `version`，逐文件对账

### 26. dao-skill — vendored clone + 本地硬化（外部实装，2026-11-04 补登记）

- **上游**：https://github.com/gnipbao/dao-skill（自带 `.git` 的实体 clone，外部实装不入本仓库 git——.gitignore `dao-skill/`，可独立 pull 更新）
- **本地硬化层（已本地提交、不回推上游；2026-11-04 核对：领先 origin/main 4 提交，工作区 clean）**：
  - `c27b932`（09-20）：ADR-001 进化协议留出集 + 严格提升门（吸收 SkillOpt 验证门，候选）
  - `8347894`（09-20）：skill-authoring 创作路由契约（SKILL.md 强制路由节 + references/routing-authoring-contract.md；ADR-002 记录分工——原方案为「dao 侧源码零改动」，该提交以记录在案的方式打破，硬化进 SKILL.md）
  - `19681d4` + `35e2cb9`（11-04）：ADR-003 评测时代升级——吸收 2025–2026 权威方法论 Top10（新增 references/evaluation-protocol.md 评测协议四件套、语义判据进 evaluation-rubric 细则、ADR-001 留出门候选转正、Iron Law / Delta-only 进 Non-Negotiables、行为夹具 19 case、repository allowlist 支持 ADR 前缀）
  - `d5e4d89`（11-04）：钩子行为验证批次（replay）——留出门 E3 确认（old/new 对照）、F1 语义冲突修复（Compound Requests 限定句 + 夹具 expected 对齐）、映射表适用域注记（recipe E3 / backfire 限定 E2）；验证记录见 dao-skill ADR-003 验证节
- **定位**：skill 改进/进化循环的唯一控制者（元设计器/生命周期管理），README 域 0 行
- **同步**：本目录内 `git pull` 上游；若上游触及本地补丁段，按既有约定「以上游为准、重放本段」（ADR-002/003 内均有冲突预案）

### 27. universal-exam-cram-coach — 机器特定外部 skill（来源未登记，2026-11-04 补登记）

- **形态**：实体目录，不随本仓库 git 分发（.gitignore「机器特定符号链接」组）；内容与 `.cc-switch/skills/universal-exam-cram-coach` 镜像一致（2026-11-04 diff 核对）
- **来源**：无上游信息、无 git 历史——推断为 .cc-switch 侧独立维护的机器特定 skill；原符号链接已实体化（.cc-switch 侧存有 `universal-exam-cram-coach.real-backup-20260920` 佐证）
- **待办**：来源/许可待补——实为某上游蒸馏则补登记，自研则在 .cc-switch 侧立档（见「已知缺口」）

### 28. fetchflow 内 REA 工具链引用（部分吸收 morluto/rea，2026-11-09）

- **形态**：非独立 skill；rea 的可移植机制以参考文件吸收进 fetchflow 逆向模块（`fetchflow/modules/reverse/references/rea-toolchain.md`，新增）+ 三处指针（fetchflow/SKILL.md Resource Guide、modules/reverse/SKILL.md 工具链分层节、references/tool-matrix.md 路由表/工具并集/防重复检查）
- **来源**：https://github.com/morluto/rea ，v6.8.0（server.json），MIT license；本地快照 `F:\downloads\rea-main`
- **吸收范围**：仅决策层——覆盖面路由表（reverse-flow 工具目录之外的目标类型）、接入探针三档（MCP→CLI→回落）、Evidence 纪律 5 条、连接/恢复阶梯；不复制上游 552 行 SKILL.md 本体
- **许可**：MIT，允许引用吸收；详情指向上游文档，单一权威源不双维护
- **本机状态**（2026-11-09 更新）：已安装 rea-agents 6.7.0（npm 全局 `F:\tools\npm-global`）；`rea setup --yes --client zcode --client dsh` 完成 MCP 注册（`~/.zcode/cli/config.json` 的 `mcp.servers.rea` + `D:\Deepseek harness\.dsh\cordis.patch.yml`，各自带 `.rea.backup`），stdio 握手实测 207 工具
- **bundled skill 落点处置**：`rea setup` 将 `reverse-engineer-anything`（552 行 SKILL.md + 7 references）装进本仓库物理目录（`~/.zcode/skills/` 为软链）——**gitignore 不入库**（setup 自管、随 npm 上游升级覆盖，提交受管副本必漂移；比照 universal-exam-cram-coach 机器特定外部 skill 先例），fetchflow 侧 rea-toolchain.md 指向该已装副本为工具细节权威源

### 29. writing-humanizer 吸收 lieflat-less-ai-tone 实测层（部分吸收，2026-11-10）

- **形态**：非独立 skill；上游可移植机制并入既有 `writing-humanizer`（合并而非新建，避免去 AI 味出现重复路由）
- **来源**：https://github.com/larashero3-dotcom/lieflat-less-ai-tone ，快照 commit `53160078`（2026-11-05），**CC BY-NC 4.0（© 2026 shiujan）**
- **吸收范围**：
  - 新增 `writing-humanizer/scripts/detect.py`（546 行）+ `scripts/report.py`（490 行）——纯 stdlib，原样 vendor，本地未改逻辑
  - 新增 `references/semantic-criteria.md`（语义层四类封闭判据，原样）
  - 新增 `references/measured-rules.md`（规则 1–13 / F 级指纹 / X 级永不改清单 / 改写原则 / 人审区）
  - 新增 `references/research-basis.md`（两轮实验设计、判定门槛、六次测量失误、局限、参考值出处——压缩转录非原文）
  - `SKILL.md` 重构为双入口：默认一次润色（保留原有行为）+ 报告闸门（脚本检测 → 语义层判读 → 改前报告 → 确认 → 最小改写 → 复测对比）
  - 原有 31 条模式清单（A–F，Humanizer-zh 谱系，见 §15）移入 `references/patterns-31.md`，与实测规则集交叉标注
- **本地改动点**：双入口编排（上游只有报告闸门单一流程）；规则集与 31 条清单的冲突裁决（规则集优先，X 级表是否决权）；31 条中与 X 级冲突的条目加注；不复制上游 `RESEARCH.md` 全文（348 行）与示例目录（5.9MB 含图片）
- **许可边界（重要）**：上游为 **CC BY-NC 4.0 非商用**，本仓库根 `LICENSE` 是 MIT——vendor 的两个脚本与规则文本**不随本仓库 MIT 授权**，商业使用需上游作者书面许可。新增文件均保留上游署名；重新分发前按 CC BY-NC 条款核对。比照 §（拾景纸刊）非商用先例，已在 README「来源与许可」单列
- **证据边界**：上游语料不入库（版权/隐私），研究数字本地不可复算；本地只复用方法、口径与脚本。skill 内已明确「不得据研究语料显著断言单篇或作者/模型」
- **同步方式**：上游新增或改判据时按本文件「同步流程」对账；`detect.py` / `report.py` 的上游改动优先原样合入，本地只允许改文档层（双入口与交叉标注）

---

1. **查本文件**对应条目 → 拿到上游 URL、本地版本、本地改动点
2. **确认上游最新版本**（git clone / gh api / 上游 README）
3. **对账 diff**：`git diff <本仓库导入commit> <上游文件>`，逐项评估
4. **保留本地改动点**（每条目已列；diagram-design 的 4 个修复与 frontmatter/gate、finesse-ui 的 references 尤其注意）。**自研/深度改写类条目（finesse-ui、open-kimi-ppt、neat-freak）默认只允许人工挑选合入，禁止任何形式的覆盖**
5. **同步后更新本文件**：同步日期、上游版本、改动摘要
6. 若同步牵涉 license 变化 → 同步更新对应 LICENSE 与 frontmatter

## 已知缺口（待补）

- [x] mattpocock 批次中「本地有、上游当前 main 无」的目录——**2026-08-29 已核实**（上游 main 快照）：batch-grill-me、design-an-interface、edit-article、find-skills、improve-python-architecture、obsidian-vault、qa、request-refactor-plan、ubiquitous-language、skill-creator、writing-great-skills 均不在上游，属上游删除；本地去留见 §1「最近同步」
- [ ] skill-creator 的 Apache 2.0 LICENSE.txt 与 mattpocock 批次其余 skill 不协调（疑源自 anthropics/skills），重发布时需注意条款差异
- [x] diagram-design 上游 2.3+ 变更内容评估——**2026-09-16 已同步至 2.6.27（40 型）并重放本地定制**
- [x] context-monitor 的来源判定为推断——**2026-09-20 已移除**（与 ZCode/dsh 原生 token 监控重复），条目随库删除
- [ ] agent-reach 上游 Boss直聘 channel 合入（用户 2026-09-16 未选，挂起）
- [ ] universal-exam-cram-coach 来源/许可待补（2026-11-04 补登记时确认无上游信息，见 §27）
