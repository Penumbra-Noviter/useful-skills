---
name: to-ppt
description: 'Create, edit, replicate, read, and export presentations. Every PPT task delivers a PPTD project folder (.pptd + pages/media) AND a local .pptx (embedded fonts, fade transitions). Triggers: presentation, PowerPoint, PPT/PPTX, slide deck, PPTD, 演示文稿, 做 PPT, PPT 模板, 汇报 PPT, 路演, 课件, 海报, infographic.'
when_to_use: >
  Use for any presentation, PowerPoint, PPT/PPTX, slide deck, PPTD, infographic, or poster task — 中文触发：做 PPT、做演示文稿、汇报 PPT、路演 PPT、课件、海报、信息图、PPT 模板复刻 — unless the user explicitly requests another format. Default deliverables for every PPT task: (1) a self-contained PPTD project folder containing the .pptd manifest plus pages/media dependencies; (2) a locally generated .pptx with embedded fonts and fade slide transitions. Deliver with normal local file/folder links using absolute paths.
---

# Definition
to-ppt is a presentation creation and export skill built around Moonshot AI's PPTD format and browser-side PPTX writer. It defines a YAML-format intermediate DSL (`.pptd`) that abstracts OOXML and keeps each page self-contained. Planning discipline（沟通契约 / 阅读模式 / 论证先行 / 原生深度）吸收自 PPT Master（hugohe3/ppt-master，MIT）的规划机制——先塑形论证，再设计页面。

**The default output is not PPTD-only.** Unless the user explicitly opts out, always produce both:

1. the complete editable PPTD project directory (`.pptd` + `pages/` + `media/` and other referenced dependencies);
2. the matching locally generated `.pptx`, with font embedding enabled and fade slide transitions applied by default.

Existing PPTX files may also be converted into PPTD for editing, after which both outputs are delivered again.

## 读取协议
本文件只放**流程与交付契约**；细则在 `reference/` 里，按下表**到达即读**，未读不得执行该节点动作：

| 节点 | 必读文件 |
|---|---|
| step0 环境自检 | `reference/prerequisites.md` |
| step3 按设计方向制作 | `reference/production-recipes.md`（四类配方、能力开关、图片与语言规则） |
| Blank-PPTX 深度重做 | `reference/blank-pptx-rebuild.md` |
| step4 结构校验 + 图像 QA | `reference/export-and-qa.md` §1 |
| step5 导出 / 交付结构 / 核验 | `reference/export-and-qa.md` §2–§6 |
| 格式定义（任何生成之前） | `reference/pptd.md` |

## 路径约定（`<skill-root>` 解析约定）
`<skill-root>` 是本 skill 的安装目录（`scripts/` 的父目录）——按当前 agent 环境的 skill 目录解析，不要硬编码本机绝对路径；`export_images.py` / `export_pptx.py` 都位于 `<skill-root>/scripts/` 下。正文其余处写 `scripts/…` 的即为相对本目录的同一脚本。

## The pptd format
The .pptd format is a simplified abstraction layer over OOXML that follows basic YAML syntax. This abstraction preserves the core content of OOXML (theme, page layout, element positions and definitions, etc.) while removing complex nesting logic such as Masters; every page is self-contained — what you see is what you get. Read reference/pptd.md for the complete definition of this DSL.

## PPT production workflow

### step0. Check local prerequisites
Default delivery includes PPTX export (and optional `npx open-kimi-ppt-skill serve`), which need a local toolchain. **Before generating**, run the five checks in `reference/prerequisites.md`（Node.js 18+ / npm / python3 / Chromium / 软依赖）。**Node.js 18+ 缺失即停**，让用户装好再继续；用户明确只要 PPTD 时才可跳过 PPTX 环节。

### step1. Read the context thoroughly
Read **all files uploaded by the user**, the provided URLs, and the pptd format guide `reference/pptd.md` to fully understand the user's requirements.

### step2. Understand the user's requirements
Understand the user's requirements based on the context:
1. First determine the purpose of the request
   - Create a PPT: create a new presentation (from scratch, or from an existing pptx template)
   - Edit a PPT: edit the user's uploaded PPT (local modifications, single-page beautification, etc.)
   - Replicate a PPT: replicate a presentation from a non-pptx format (images, PDF, etc.) into pptd format

2. Then determine the design direction
   - Self-directed design: no preference, or only simple style constraints given; you need to fill in or create the design
   - Design system: a preset design system from the skill (`reference/design_system/`) is specified, or the user provides a complete and detailed design scheme covering all color, font, layout, and component specifications
   - Use a template: a template is provided and must be used
   - Style transfer: a style reference source is provided (images, web pages, etc.)

3. Then determine the input type
   - Topic only: only a PPT topic direction or content requirements for the presentation are given, with no concrete content
   - Full document: the user provides a complete document (paper, research report, press release, etc.)
   - Outline: the user provides a page-by-page outline, speech script, or similar content
   * When the "user input type" is [Full document] or [Outline] and it is not specified whether expansion is allowed: since a page-by-page outline, speech script, or user document can hardly support the full content of a presentation, prefer using search to expand with more relevant material, cases, etc., unless the user explicitly says not to expand（扩展规则）

4. Finally determine the exact page count
   - If the user requests a specific page count, the user's requirement takes priority
   - Page-by-page outline/script provided: match the number of pages in the outline/script
   - When a complete and relatively structured document is provided: ask the user how much document content one page should cover, and give an estimated total page count; when only a topic is provided: suggest a recommended page count and confirm with the user

#### Clarification and follow-up questions
When any of the following situations arise, resolve them by asking the user (use the agent's ask/clarification tool when available)
1. Requirements are ambiguous
- The user's intent is unclear or hard to understand
- The files/URLs provided by the user are inaccessible
2. Conflicting intents
- The user's intents contradict each other. For example:
  * A design system is selected while also requesting a style that is completely inconsistent with that design system (e.g., using a McKinsey style while requiring large areas of whitespace on pages) / using a template / referencing an image style
  * Requesting both "make 10 pages" and "deliver 30+ pages of output"
3. Unable to determine the user's requirements on your own
- When the purpose, design direction, input type, page count, etc. are hard to determine by yourself

#### Communication contract (planning gate)
Before generating, answer the six communication-contract questions and pick the reading mode and material divergence — `audience` / `communication_intent` / `audience_outcome` / `core_message` / `delivery_context` / `artifact_afterlife`; `text` / `balanced` / `presentation`; `stay close` / `balanced` / `free` (see `reference/planning-communication-contract.md`). The outline shaped by these answers is the **invariant baseline**: after the user confirms it, do not silently add, drop, merge, split, or reorder pages. Facts and figures stay sourced; invented demo numbers are marked `Data class: scenario`.

### step3. Generate the presentation based on the user's requirements

Before generating, first read `reference/pptd.md` to understand the pptd format definition and constraints.

#### Native depth (editable-first)
Deliver presentations that stay editable in PowerPoint/WPS: real charts (PPTD `Chart`), real tables (`Table`), semantic shapes and connectors — not flat text blocks, not template fill-ins. Run the checklist in `reference/native-depth-checklist.md` before generating and before delivery; argument first, then design.

#### 按设计方向选配方
读完 `reference/production-recipes.md` 再动手；四条主线的关键约束：

- **Self-directed design**：读 `reference/slides_categories.md` 及对应场景文档后自行设计；**不要自动套用** `reference/design_system/` 预设。
- **Design system**：用户指定方案或匹配预设（优先其 `design.md`）；**严禁混入其它设计风格**。
- **Using a template**：先转 pptd，再读封面/摘要/章节页等特殊页，提取布局、组件与元素风格后复用。
- **Style transfer**：分析参考件视觉风格（色彩/字体/元素/布局/密度）；给了 URL 时看视觉而不只读文字。
- **复制（Replicating）**：1:1 复刻；难辨认处用网格线/放大图辅助；照片类素材裁剪原图后再入页面。
- **编辑（Editing）**：转 pptd → 复核页面 → 只改目标页，不动范围外内容；转换非无损，报错时对照原 pptx 修。
- 信息图/海报等单页强视觉需求读 `reference/general-poster.md`；普通 PPT 请求不要加载它。
- 页面旁白 `audio`、布尔构造形状（`scripts/boolean_path.py`）、图片素材优先级、内容语言红线：见 `reference/production-recipes.md`。

### Blank-PPTX rebuild safeguard

When deeply redesigning an existing PPTX while preserving its content, **do not use a copy-and-overlay workflow** — copying the original and deleting/covering its shapes can retain stale `timing`/`custDataLst`/`extLst`/group/relationship nodes and make PowerPoint prompt for repair. 安全路线（原 PPTX 只读 → 建空白件从零重建 → 逐 run 比对文本 → 只搬媒体字节 → 单一 design token → 交付前渲染逐页检查 → OOXML 部件增删改必须同步 `[Content_Types].xml` 与全部 rels）与 officecli 路线细节见 `reference/blank-pptx-rebuild.md`。

### step4. PPT validation
1. 按 `reference/pptd.md` 的格式定义校验生成的 pptd（必填字段、类型、边界、主题 token、资源路径），多轮修复。
2. **导出 PPTX 之前必须做视觉复核**（模型支持读图时）：跑 `scripts/export_images.py` 生成拼接总览图，逐页核 7 项（清晰度/文字压画面/越界/对比度/排版统一/文本溢出/遮挡），可疑页读全分辨率图确认后改页重跑，**全部通过才允许导出 PPTX**。命令、清单、多轮修复流程见 `reference/export-and-qa.md` §1。
3. 模型不能读图时退化为结构复核（边界、易溢出长文本、对比、层级、密度），并**显式声明跳过图像 QA**。

### step5. PPT output and delivery

交付契约（细节与导出命令见 `reference/export-and-qa.md` §2–§6）：

1. **默认双产物**：可自包含的 PPTD 项目目录（`.pptd` + `pages/` + `media/`，缺一不可单独交付 manifest）**加上**本地生成的 `.pptx`。仅当用户明确要 PPTD-only 或环境跑不了导出器才跳过（后者须报出具体阻塞项，仍交付完整 PPTD 项目）。
2. **目录结构**：`deck/` 下放 `deck.pptd`、`pages/*.page`、`media/*`（有本地媒体时）、`deck.pptx`（默认生成）。
3. **交付链接**：用绝对路径给可点击的本地链接——项目目录、`.pptd` 清单、`pages/` 与 `media/` 目录（存在时）、生成的 `.pptx`。
4. **导出默认值**：导出器为 `scripts/export_pptx.py`，默认走本地 patched WASM（`scripts/local-export/export-pptd.mjs --no-sign`，离线、无 cookie/签名）；`--browser` 走本地 neo-ppt 镜像（同样离线）。默认给每页写 `fade` 页面切换；可用 `--transition none` 关掉。已存在输出文件不加 `--force` 不覆盖。
5. **导出后核验**：确认产物存在并报路径；每页恰有一个根级 fade transition（合法 CT_Slide 顺序），ZIP 完整性通过（字节搜 `<p:fade>` 不足以证明，Office 会忽略 `cSld` 内嵌套的 transition）；有 `audio` 的页还要对 `audioSlides`/`audioParts` 与 `p:timing` 条数。
6. **Element animations** (`page.animations` in PPTD — entrance / emphasis / exit / motion-path; see `reference/pptd.md` §6): use them only when the user explicitly requests animations, or when the deck is clearly intended for live presentation / slideshow playback and animation provides a clear benefit for staged disclosure, process demonstration, causal explanation, pacing, visual impact, or brand storytelling. By default, do not add element animations to reading-oriented, self-study, print, or primarily send-and-browse decks. Prefer 1–3 animation groups per page and simple effects such as fade, fly, and zoom. This is separate from the default PPTX slide-level fade page transition written by `export_pptx.py`. **Speaker notes** (`notes` on each `.page`): use them only when the user explicitly requests them; otherwise, do not add them.
7. **手工编辑入口**：When the user wants to open, edit, save, or export a PPTD project manually, start the local browser editor with `npx open-kimi-ppt-skill serve`. Ask the user to open `http://127.0.0.1:55173/` and authorize the complete PPTD project directory. Use a Chromium-based browser for writable access; folder-upload fallback is read-only. After completing and delivering any presentation, always end the final response with a concise optional next step telling the user that they can run `npx open-kimi-ppt-skill serve` to view or edit the PPTD project, configure slide transition animations, and export PPTX manually. Keep this reminder in addition to, not instead of, the required project and file links.
8. **Parallel tool calls**: during PPT production, make tool calls in parallel whenever possible; in each round, write multiple page files in parallel to reduce the number of steps.
