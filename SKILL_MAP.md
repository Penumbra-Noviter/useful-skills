# Skill 库功能图谱

> `project-kickoff` 与 `dao-skill` 随 Git 分发。其余外部安装项见 `PROVENANCE.md`。
> 用途：按「要做的事 → 该用哪个 skill」反向检索。每个域一句话说清管什么，每条 skill 一句话说清何时用。
> 记忆线索：每个 skill 的用途里都含触发词（加粗部分），看到对应场景就能想起它。
> 本表用于导航，具体触发条件看目标技能的 `SKILL.md`。
> 文末「相对旧版的变更」列出本次对齐的增删改名，旧版（70 条，含已移除条目）不再维护。

---

## 域 0｜Skill 生态自治 —— 管"技能本身"的事

> 不知道用哪个 / 看上下文 / 补术语 / 造新 skill / 拆书蒸馏 / 逻辑检查。

| Skill | 一句话用途（含触发词） |
|---|---|
| **ask-matt** | **不知道该用哪个 skill** 时先问它，全库动态路由器（`disable-model-invocation`，手动 `/ask-matt`）；本 MAP 是静态速查图，与它互补 |
| **vibehub** | Vibe Coding 时把口语描述**翻译成准确术语**（"鼠标放上去有小提示" → tooltip / hover），任务照做、术语顺带补 |
| **dao-skill** | **设计/审计/优化/进化**一个 skill 的元设计器（道生万，Modes A–F：归根/设计/生成/评估/进化/吸收），找 skill 的根问题 |
| **skill-authoring** | **编写、结构化、打包** skill 与 agent 文档（SKILL.md / AGENTS.md / CLAUDE.md），含 frontmatter 与 agent 导向写作原则 |
| **cangjie-skill** | **拆书/蒸馏**书、长视频、播客、课程、访谈 → 一组可执行 skill（不做单纯摘要与书评） |
| **simple-logic** | 《简单的逻辑学》**9 张能力卡**（谬误识别/论证评定/事实确认/沟通清晰化/条件论证/量词审计/定义术语/根本原因/态度自检）；`code-review` 的 Falsify 轴与对抗性自检都拉它当具名检查表 |

---

## 域 1｜立项与规划 —— 把模糊想法变成可执行计划

> 立项先推导该有哪些面；想法还不清楚 → 先被访谈；想法清楚了 → 转 spec → 拆 tickets；大工程 → 先画地图；立项后 → 搭文档骨架装门禁。

| Skill | 一句话用途（含触发词） |
|---|---|
| **product-facets** | **立项时推导该有哪些正交「面」**（功能/UI/责任/安全/发布/运维/文档…），逐面设计/校验，反「功能能跑、其他面裸奔」，留自用→商用升级窗口 |
| **grilling** | **对计划/想法/决策做压力测试**的访谈原语，追问到你自相矛盾为止 |
| **grill-me** | **无状态访谈包装**：不在工作目录里（打磨计划/设计/一篇文字）时用，不留本地痕迹 |
| **grill-with-docs** | 同一套访谈，但**顺带产出 ADR 和术语表**；在工作目录里优先用它（有纸面痕迹） |
| **loop-me** | **关于工作流 spec** 的访谈，限定本工作区内、不出目录 |
| **to-questionnaire** | 一个**自己答不完的决策** → 转成给别人的问卷（卡点在别人脑子里时） |
| **to-spec** | 整理已有决定，按授权发布规格 |
| **to-tickets** | **把计划/spec 拆成 tracer-bullet 工单**，每个工单声明阻塞边，发布到配置的 tracker |
| **wayfinder** | 规划复杂的未决问题，复用已有决策，按需交接 |
| **project-kickoff** | **一句话工程目标** → 按风险选择共识、spec、实现、评审和收尾；仅用户显式点名 kickoff 时激活 |
| **doc-scaffold** | **按需补全文档骨架**（只补缺失内容，按需要安装已有文档检查） |

---

## 域 2｜编码实施 —— 真正写代码

> 有 spec 就实现；整份 spec 一次跑完就 implement-spec；要验证设计先做原型；测试先行；工程环境配置一次到位；出 PR 写正文。

| Skill | 一句话用途（含触发词） |
|---|---|
| **engineering** | **工程域编排入口**：先判断当前阶段，再读取规划、实现、测试、评审或收尾执行器；不复制执行器手册 |
| **implement** | **按 spec/单张 tickets 实现**：按风险选择测试、类型检查、证伪和自审 |
| **implement-spec** | 实现整份规格，按依赖串行或隔离并行 |
| **pr** | **写 PR 正文**：最小可视摘要 + 前后证据 + 单向/双向门判定 |
| **tdd** | **测试驱动开发**：先写失败测试 → 再实现 → 重构（red-green-refactor） |
| **prototype** | **一次性原型**回答设计问题（LOGIC 逻辑 or UI 分支），答完即弃、答案折回正式代码 |
| **setup-ts-deep-modules** | **给 TS 仓库接线 dependency-cruiser**，让每个包成为深模块（实现藏在子目录，只经入口文件可达） |
| **setup-matt-pocock-skills** | 按需设置追踪器、标签和文档布局 |
| **migrate-to-shoehorn** | 测试文件里**把 `as` 断言迁移到 @total-typescript/shoehorn** |
| **scaffold-exercises** | **生成练习目录结构**（章节/问题/解答/讲解），通过 lint |

---

## 域 3｜架构与质量 —— 让代码变好、别坏

> 设计模块 / 领域建模 / 扫描架构 / 简化 / 评审 / 修疑难 bug / 会话复盘 / 解决冲突 / 收尾清理 / 沉淀与查经验 / 威胁建模。

| Skill | 一句话用途（含触发词） |
|---|---|
| **codebase-design** | **深模块设计**：模块接口怎么切、seam 放哪、怎么让代码可测试可导航（`tdd` 与 `improve-codebase-architecture` 共用这套词汇） |
| **domain-modeling** | **构建/打磨领域模型**：挑战模糊术语、消解一词多义、写 CONTEXT.md 或 ADR |
| **improve-codebase-architecture** | 根据当前维护成本评估架构变化，可选 HTML 报告 |
| **simplify-codebase** | **简化审计**：基于证据删死代码、去重、拆冗余抽象、回收熵（不做通用评审与性能调优） |
| **code-review** | 按风险选择评审轴，支持单轴复核 |
| **diagnosing-bugs** | **疑难 bug / 性能回归**诊断闭环：必须先建「已对这条 bug 变红的反馈环」，再根因、修、加回归测试 |
| **retro** | **会话复盘**：回看这次编码会话， 复盘"AI 的环境"，产出是给 AGENTS.md / 钩子 / 文档结构的改进建议 |
| **resolving-merge-conflicts** | **解决进行中的 git merge/rebase 冲突**：按意图追到双方一手来源，逐 hunk 解，从不 `--abort` |
| **git-guardrails-claude-code** | **给 Claude Code 装 git 安全钩子**，拦 push / reset --hard / clean / branch -D 等危险命令 |
| **triage** | **把 issue/外部 PR 走状态机**：分类、验证、必要时 grill、写 agent-ready 简报（自己产出的工单不 triage） |
| **neat-freak** | **收尾整理**：文档/规则/记忆与代码事实对齐，审计工作区残留，产出待删清单待确认 |
| **distill-lesson** | **把本次经验教训蒸馏成原子笔记**写入 Obsidian 知识库（沉淀/复盘触发），知识闭环的写入半环 |
| **kb-search** | **查程序开发知识库里的既有经验**（报错/调试失败时、写测试前、重构前必查），只读检索、命中 ≤5 条，是知识闭环的读取半环 |
| **threat-model** | **写码前做 STRIDE 威胁建模**：认证/授权/外部输入/密钥/多租户/加解密场景触发，产出可验证的安全需求清单 |

---

## 域 4｜情报与调研 —— 从外部拿信息

> 全网搜 / 高信任一手来源 / 爬取+逆向 / 纯逆向 / 社媒运营。

| Skill | 一句话用途（含触发词） |
|---|---|
| **research-flow** | **调研域编排入口**：按证据目标路由全网搜索、一手来源、采集+逆向、纯逆向或社媒运营 |
| **agent-reach** | **全网调研/搜索**任何话题；用户贴平台名或 URL（如小红书）时**必走入口** |
| **research** | **对高信任一手来源**做调研，交给后台 agent 读、产出带引用的仓库内 markdown |
| **fetchflow** | **采集 + 逆向编排**：按意图路由 crawl / reverse / chain 组合，Step 0 授权预检（ALLOW / CHECKPOINT / BLOCK） |
| **fetchflow-crawl** | fetchflow 的**采集子模块**：委托 crawl4ai 采集网页/接口/SPA/批量页，必要时对抗反爬（不重写 crawl4ai 能力） |
| **fetchflow-reverse** | fetchflow 的**逆向子模块**：委托 reverse-flow 分析二进制/固件/APK/脚本/协议/校验/加密（不重写其阶段与证据协议） |
| **reverse-flow** | **纯逆向工作流**：二进制/固件/移动 app/脚本/文档样本/协议抓包，静态+动态分析、补丁对比、可利用性评估 |
| **reverse-engineer-anything** | **REA 工具链入口**（`rea setup` 自管安装，gitignore 不入库）：原生/托管/Electron/打包应用/固件/浏览器目标的产物级逆向，207 个工具 + 覆盖面路由；决策层机制另见 fetchflow 的 `rea-toolchain.md` |
| **museon-cli** | **社媒研究/运营**：内容、账号、排期、发布、自动化、数据复盘（装并操作 Museon CLI） |

---

## 域 5｜文档与内容生产 —— 输出文档、PPT、文章、图、笔记

> 演示文稿 / Office 文档 / 长篇写作三件套 + 去 AI 味 / 54 图型 / Obsidian 笔记。

| Skill | 一句话用途（含触发词） |
|---|---|
| **to-ppt** | **演示文稿**：创建/编辑/复刻/读取/导出，每次交付 PPTD 工程目录 + 本地 .pptx（内嵌字体、fade 转场） |
| **officecli** | **Office 文档 CLI**：创建/检查排版/校对/加图表/定向编辑/渲染 PNG，无需装 Office；与文档插件族协作（取它们的设计规格，用 officecli 执行与渲染） |
| **writing** | **长篇写作编排入口**：查产物文件判阶段 → 推荐应显式调用的 fragments / shape / beats 或 humanizer 并停下 |
| **writing-fragments** | 写作·**探索**：由 `writing` 推荐或确认后按需读取，访谈式挖原始素材碎片，尚无结构（只 append 不删改） |
| **writing-shape** | 写作·**收束**：由 `writing` 推荐或确认后按需读取，把素材线性排成文章，逐段成文 |
| **writing-beats** | 写作·**叙事**：由 `writing` 推荐或确认后按需读取，把素材排成"节拍"旅程，叙事成文（与 shape 二选一，不接力） |
| **writing-humanizer** | **去掉文本里的 AI 味**（中文 AI 味），由 `writing` 在成文后推荐或确认后按需读取；默认一次改稿，要检测/指标/报告时走脚本检测 + 语义判读 + 前后复测闸门 |
| **diagram-design** | **54 种示意图**，由 `finesse-ui` 推荐或确认后按需读取（架构/架构增量/流程/时序/状态机/ER/步骤/泳道/甘特/象限/雷达/桑基/鱼骨/Wardley/服务蓝图/故事地图/事件建模/需求追溯/进度网络/包结构/程序图…）→ 内联 SVG 的独立 HTML；可导入并重绘 draw.io / Mermaid / Excalidraw / PlantUML |
| **obsidian-vault** | **Obsidian 笔记**：搜索/创建/整理，带 wikilink 和索引笔记 |

---

## 域 6｜UI 设计 —— 页面长什么样

| Skill | 一句话用途（含触发词） |
|---|---|
| **finesse-ui** | **高质量 web 界面**：品牌页/产品页/工作流 UI/AI 助手 UI/电商/纸刊拼贴，按 register 路由，防廉价感；图表类 brief 路由到 diagram-design |
| **zine-ui** | **照片/诗意类 brief**，由 `finesse-ui` 推荐或确认后按需读取；纸面材料语言（拾景纸刊）：实景拼贴/影像蒸馏/抽象记忆面板三路径 |

---

## 域 7｜设备与环境自动化 —— 操作手机、浏览器、桌面、命令行

| Skill | 一句话用途（含触发词） |
|---|---|
| **wizard** | **生成交互式 bash 向导**：把只有人能做的步骤（配凭据/走第三方后台/一次性迁移）交给人类 |
| **vision** | **识别图片内容**：本地/网络图片的分析描述，或 View 不可用时的识图兜底 |
| **quarkclouddrive** | **夸克网盘**：上传/下载（断点续传）、分享/转存、搜索、批量重命名与整批撤销、相册整理、AI 助手 |

---

## 域 8｜交接与辅助 —— 会话之间、人机之间

> 交接文档 / 后台接手 / 重述 / 教学 / 考前速成 / 人生决策。

| Skill | 一句话用途（含触发词） |
|---|---|
| **handoff** | **把当前会话压缩成交接文档**给另一个 agent 接手（跨 harness/目录/同事，要的是可移植性） |
| **claude-handoff** | **立即把整个会话交给全新后台 agent** 继续干活，不写可移植文件 |
| **wait-what** | **上一条没被理解**（用户困惑/反驳/你读错了意图）：停下来重述上下文、用大白话 + 仓库通用词汇重新表达 |
| **teach** | **在本工作区教你一个新技能/概念**，跨会话状态化推进；统一复习工作区 `README.md` + `lesson/` + `reference/` + `test/`，三标签题源 + 间隔复习排程 |
| **universal-exam-cram-coach** | **考前极速复习**：解析大纲 → wiki 知识库 + 题库 → 刷题判分 → 间隔复习复盘（内含 9 个子 skill：exam-ingest / exam-audit / exam-cram / exam-quiz / exam-review / exam-study-guide / exam-cheatsheet / exam-tutor / confusion-tracker；启动走 `cram` / `steady` 命名 profile，复盘顺序由 `scripts/review_schedule.py` 决定） |
| **life-decision-guide** | **具体人生决策**：按《高性价比人生指南》先查条目再答，按成本×收益×证据等级 A/B/C 排序，每条注明出处节条 |

---

## 域 9｜科研与学术 —— 读论文、写论文、投稿与返修

> 先走 `nature` 编排入口推荐应显式调用的 `nature-*` 执行器（确认或点名后再按需读取）。覆盖检索 / 精读 / 翻译 / 写作 / 润色 / 统计 / 绘图 / 投稿 / 返修 / 专利 / 实验日志。nature-skills 批次 25 个 skill + 共享包 `nature-shared`（上游 `Yuan1z0825/nature-skills`，Apache-2.0）。

| Skill | 一句话用途（含触发词） |
|---|---|
| **nature** | **科研域编排入口**：按科研产物和阶段路由文献、论文、统计、图表、投稿、返修与实验记录执行器 |
| **nature-academic-search** | **多源文献检索**、DOI/引用核验、**严格他引审计**、引用指标表、文献管理 |
| **nature-downloader** | **合法获取学术全文/PDF**：图书馆入口、CARSI、开放获取、出版商接口 |
| **nature-literature-pipeline** | **自动化文献发现管线**：每日文献推送、多源检索、六维评分、精读推送、本地归档 |
| **nature-citation** | **Nature/CNS 系支撑文献**：claim 到来源映射，导出 ENW / RIS / Zotero RDF |
| **nature-ref-verifier** | **参考文献多源交叉验证**：卷年冲突、作者编造、页码偏差逐字段标记 |
| **nature-reader** | **中英文对照全文 reader**：来源锚点、图文对应、公式渲染 |
| **nature-paper-card** | **论文精读卡 Paper Card**：01–16 节方法逻辑、证据链、结论边界、批判分析 |
| **nature-paper-xray** | **讲透一篇论文**：还原作者真实出发点、承重设计、公式手算例子、证据边界 |
| **nature-paper-trans** | **论文 PDF 翻译**：指定页/全文逐页生图翻译为中文图片型 PDF，保留版式 |
| **nature-writing** | **Nature 风格论文写作**：摘要/引言/方法/结果/结论起草，论证重构，首次投稿材料 |
| **nature-polishing** | **学术润色/翻译/精简**为 Nature 风格英文，扫描术语、单位、数值精度与声称漂移 |
| **nature-proposal-writer** | **开题报告/研究方案/科研申请书**：proposal-first 写作状态机（目录 slug；frontmatter 名 `researchwrite`，ZCode 调用 `/researchwrite`） |
| **nature-social-science** | **社科选题与论证**：研究问题、文献版图、证据路线、新颖性审计、过度断言自检 |
| **nature-rockmech** | **岩石力学/采矿工程英文期刊**写作纪律覆盖层（IJRMMS / RMRE / TUST / IJMST / JRMGE） |
| **nature-statistics** | **统计报告审查**：实验单位、重复数、p 值、多重比较、效应量、置信区间、图注统计 |
| **nature-data** | **Data/Code Availability 与 FAIR**：数据可用性声明、仓储方案、元数据检查 |
| **nature-figure** | **投稿级科研图**：Python/R 出图、多面板证据架构、子图对齐、PDF 文字/图形碰撞审计 |
| **nature-gds-figure** | **GDSII 版图转三维**：可编辑 Blender 器件模型、分步工艺图、爆炸图 |
| **nature-reviewer** | **模拟审稿**：互盲 reviewer reports、Major/Minor 意见、手稿内部一致性检查 |
| **nature-response** | **审稿意见回复**：逐点回复、cover letter、标红稿、LaTeX 返修包一致性检查 |
| **nature-paper2ppt** | **论文做 PPT**：中文 PPTX 文献汇报 / journal club，来源图 + 演讲者备注 |
| **nature-image2ppt** | **图片/扫描 PDF/图片型 PPTX 转可编辑 PowerPoint**，对象级重建 + 渲染 QA |
| **nature-paper2word** | **学术 Markdown 转 Word**：期刊/学校规范、OMML 公式、三线表、交叉引用、CSL、拼音排序 |
| **nature-paper-to-patent** | **论文转专利**：中国发明专利草稿、权利要求书、技术交底书、专利点挖掘、查新 |
| **nature-experiment-log** | **实验日志**：图片/语音/文字 → 带 YAML frontmatter 的 Obsidian 日志 + 原始材料归档 |
| **nature-shared** | **共享引用支持包**（`core/`、`journal-formats/`）：被 `nature` 的子 skill 按需读取，不单独调用 |

---

## 域 10｜插件族 —— 仓库外提供，按 `family:skill` 调用

> 不在此仓库，随宿主环境安装。9 个条目 / 6 个家族。

| 条目 | 一句话用途 |
|---|---|
| **documents:docx** | **Word 文档**：创建/编辑/修订/批注/格式保留/提取文本（原 `document-skills:docx`） |
| **pdf:pdf** | **PDF 专业工具箱**：报告/创意视觉/学术 LaTeX/既有 PDF 处理（原 `document-skills:pdf`） |
| **presentations:pptx** | **PPT 文件**：pptxgenjs / python-pptx 创建编辑（原 `document-skills:pptx`） |
| **spreadsheets:xlsx** | **表格文件**：读写 xlsx/xlsm/csv/tsv（原 `document-skills:xlsx`） |
| **browser-use:control-browser** | **主代理亲自操作浏览器**：导航/点击/输入/截图/验证（禁止下派子代理） |
| **browser-use:web-gui-tester** | **黑盒前端测试**：纯 GUI 模拟真实用户，截图验证 |
| **android-emulator:android-dev** | **Android app**：构建/运行/安装/截图/UI 自动化（截图、UI 树、日志、点击滑动输入） |
| **computer-use:computer-use** | **整机桌面控制**：浏览器/设备自动化都不合适时直接操作 GUI |
| **plugin-creator:plugin-creator** | **脚手架并打包新插件**（一族 skill） |

---

## 记忆口诀（速记版）

```
生态自洽问 ask-matt（全库动态路由），术语找 vibehub，造/审/进化 skill 走 dao-skill，
逻辑检查 simple-logic，拆书蒸馏 cangjie-skill；
方向不明用 product-facets、grilling 或 wayfinder。明确点名才启用 project-kickoff。
按需整理规格 to-spec、拆票 to-tickets、补文档 doc-scaffold。
工程开发先走 engineering，再由它路由到 implement 或 implement-spec；测试先行用 tdd，验证想法用 prototype。
结构设计用 codebase-design 或 domain-modeling，简化用 simplify-codebase。
复核用 code-review，威胁建模用 threat-model，故障诊断用 diagnosing-bugs。
按需复盘 retro、同步 neat-freak、沉淀 distill-lesson、查经验 kb-search。
查资料 agent-reach / research，爬+逆 fetchflow（crawl / reverse 子模块），纯逆向 reverse-flow，社媒 museon-cli；
文档 to-ppt + officecli（插件族 docx / pdf / pptx / xlsx），长文 writing（fragments→shape/beats，完稿 humanizer 去 AI 味），
图示 diagram-design（54 型），笔记 obsidian-vault；
学术论文先走 nature 推荐执行器（确认或点名后读取 academic-search / downloader / literature-pipeline / citation / ref-verifier，
读 paper-card / paper-xray / reader / paper-trans，写 writing / polishing / proposal-writer / social-science / rockmech，
统计 statistics / data，图 figure / gds-figure，审 reviewer / response，导出 paper2ppt / image2ppt / paper2word / paper-to-patent，日志 experiment-log（共享包 nature-shared）；
界面 finesse-ui / zine-ui；
手机 android-dev，浏览器 control-browser / web-gui-tester，桌面 computer-use，向导 wizard，看图 vision，网盘 quarkclouddrive；
交接 handoff / claude-handoff，没说清 wait-what，教学 teach，考前 cram-coach，人生决策 life-decision-guide。
```

---

## 相对旧版的变更（对齐 2026-10-23 库状态）

以下对照保留当时记录。当前调用条件见上方各技能入口。

| 变更 | 说明 |
|---|---|
| 移除 **context-monitor** | 目录已不在库中（`Test-Path` 为假），上下文占用问题改由会话侧 `/compact` 处理 |
| 改名 **open-kimi-ppt → to-ppt** | 现覆盖 PPTD 工程 + 本地 .pptx，含读取与复刻 |
| 拆名 **document-skills:\* → documents:docx / pdf:pdf / presentations:pptx / spreadsheets:xlsx** | 原单插件在宿主侧拆成 4 个家族 |
| 新增 **simple-logic** | 《简单的逻辑学》9 张能力卡，Falsify 轴与对抗性自检的执行层 |
| 新增 **implement-spec** | 任务图 + implementer 子智能体并行 + 单集成分支 |
| 新增 **pr / retro** | PR 正文模板；会话复盘改环境而非改代码 |
| 新增 **life-decision-guide** | 《高性价比人生指南》决策咨询 |
| 新增 **fetchflow-crawl / fetchflow-reverse** | 原只列 fetchflow 一个名字，其子模块也是可调用 skill |
| 补全 **universal-exam-cram-coach** 子 skill | 9 个子 skill 名列出 |
| 图型 **27 → 52** | diagram-design 扩到 52 型（2026-11-24 同步 2.6.174），新增步骤/Git 分支图/单位格/箱线/SBGN/需求追溯/事件建模/进度网络/PlantUML 导入等 |
| 图型 **52 → 54** | diagram-design 扩到 54 型（2026-12-14 同步 2.6.246），新增 packet structure / procedure chart + blueprint/graphite/mono-print 预设 + 交互探索模板 |
| 评审轴表述更新 | code-review 现为 Standards + Spec 并行、Falsify 按编排方请求、Architecture 入 kickoff 期末审核 |
| 新增 **插件族表**（当时域 9，现顺延为域 10） | computer-use / plugin-creator 等 9 条目单列，不混进仓库内统计 |
| 新增 **域 9 科研与学术** | 2026-12-30 全量引入 nature-skills 批次 25 个 skill + 共享包 `nature-shared`（Apache-2.0）；插件族顺延为域 10 |
