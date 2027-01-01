---
name: ask-matt
description: Ask which skill or flow fits your situation. A router over the skills in this repo.
disable-model-invocation: true
---

# Ask Matt

You don't remember every skill, so ask.

Before stating what a skill does or recommending a step be skipped, read that skill's SKILL.md: the summaries here are for orientation only.

## Choose the next step

Recommend the smallest step that satisfies the request. Stop once the user has the answer or deliverable.

For software work, use **`/engineering`** as the model-routable domain entry. It checks minimal read-only signals, recommends the exact matching skill to invoke explicitly with a one-line contrast, and stops until invoked or confirmed.

For research and external evidence work, use **`/research-flow`** (recommends the exact skill and stops) unless a URL or platform name activates the mandatory **`/agent-reach`** route.

- Use **`/implement`** for a clear change. Use **`/tdd`** to reproduce bugs and verify behavior. Request **`/code-review`** for independent review when the risks or user warrant it.
- Use **`/grill-with-docs`** when decisions need discussion and documentation. Use **`/prototype`** for a specific feasibility question.
- Use **`/to-spec`** to capture decisions, **`/to-tickets`** to coordinate separate deliverables and **`/implement-spec`** for an entire specification. Reuse existing artifacts.
- Use **`/pr`** for pull request descriptions and **`/retro`** for a requested retrospective. Setup, handoffs and cleanup each have their own triggers.

## On-ramps

Use these routes when their specific need arises.

- **`/product-facets`** helps define which aspects of a product matter when project scope is uncertain.

- **Bugs and requests piling up** → **`/triage`**. It moves issues through triage roles and produces agent-ready issues, which **`/implement`** later picks up.

  Triage is only for issues **you didn't create**: bug reports, incoming feature requests, anything that arrives raw. Tickets that `/to-tickets` produced are already agent-ready, so **don't triage them**.

- **`/diagnosing-bugs`** reproduces difficult bugs, tests hypotheses and verifies a regression fix. Redact secrets from any evidence.

- Use **`/wayfinder`** when a large effort needs a decision map. Publishing issues externally requires authorization.

  Reuse the map when planning. Only create a separate spec or tickets if needed.

## Codebase health

Not feature work, just upkeep.

- **`/improve-codebase-architecture`** investigates demonstrated friction. A survey may find no worthwhile changes.

## Vocabulary underneath

Two model-invoked references that run *beneath* the other skills, each the single source of truth for its vocabulary. Reach for them directly when the **words**, not the process, are the problem; or let the skills above pull them in.

- **`/domain-modeling`**: sharpen the project's *domain* language: challenge a fuzzy term, resolve an overloaded word ("account" doing three jobs), record a hard-to-reverse decision as an ADR. It's the active discipline `/grill-with-docs` drives to keep `CONTEXT.md` a clean glossary.
- **`/codebase-design`** is the deep-module vocabulary (module, interface, depth, seam, adapter, leverage, locality) for designing a module's *shape*: a lot of behaviour behind a small interface at a clean seam. `/tdd` and `/improve-codebase-architecture` both speak it.

## Reasoning underneath

One model-invoked method layer, distilled from 《简单的逻辑学》 into executable capability cards. Reach for it directly when the **reasoning**, not the process, is in question — or let the flows above pull its checklists in.

- **`/simple-logic`**: 9 capability cards for classical logic — fallacy-detector (name the fallacy, structure before tactics), argument-evaluator (four-step gate: premises → truth → relevance → valid form), fact-confirmation, clear-communication, conditional-argument, quantifier-audit, define-terms, root-cause (trace the causal chain to the fundamental cause, not the direct one), attitude-check. Trigger on 谬误识别/论证评定/事实确认/因果分析/逻辑检查. `/code-review`'s Falsify axis, the AGENTS.md adversarial self-check, and the grilling family all draw its cards as named checklists; the AGENTS.md quality principle points at it for exactly this.

## Phase boundaries

A **phase** is a chunk of work inside a session: the grilling, the implementation, the QA. At the **boundary** between two of them you have five options, and picking between them is the fuzziest decision in this whole map:

- **Continue**: stay put. Costs nothing, loses nothing.
- **`/clear`**: empty the window, when nothing here matters to what's next.
- **`/handoff`** writes a portable markdown file. Narrow: only for a **new harness**, a **new directory**, a **colleague**, or forking a side task **mid-phase**. What it buys is portability.
- **Subagent**: send a tightly-scoped task to its own window and get a report back.
- **`/compact`** compresses this context and seeds a fresh session with it. The **default**, at the bottom of the tree rather than the first reach.

Read [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md) for the ordered tree: the five questions, the reasoning behind each branch, and why the primary-source cost makes **Continue** the one to rule out first. Make the decision **at** a boundary; mid-phase, continue or split the rest into subagents.

## Standalone

Off the main flow entirely.

- **`/grill-me`**: the same relentless interview as `/grill-with-docs`, but **stateless**: it saves nothing locally and builds no `CONTEXT.md`. Reach for it when you are **not working in a working directory** (sharpening a plan, a design, a piece of writing, anything with no repo under it). If you are in a working directory, use `/grill-with-docs` instead: it runs the same interview and leaves a paper trail, so it is strictly the better one.
- **`/grilling`** is the interview primitive itself: rounds, the frontier, facts are the agent's job and decisions are yours. `/grill-me` and `/grill-with-docs` are the two named ways in, and `/triage`, `/wayfinder` and `/improve-codebase-architecture` all run it internally. Reach for it directly only when you want the interview with no wrapper around it.
- **`/loop-me`** is `/grilling` scoped to this workspace: grill me about the specs for the workflows I want to build here, without leaving the directory. In-repo counterpart of `/grill-me`'s stateless interview.
- **`/resolving-merge-conflicts`** works an in-progress merge or rebase conflict hunk by hunk, resolving by **intent** traced to each side's primary source rather than by picking lines, then finishes the operation. It never runs `--abort`. Standalone and off every flow: reach for it when you are already mid-conflict.
- **`/prototype`** is a small, throwaway program that answers one design question: does this state model feel right, or what should this UI look like. Throwaway is a constraint on how the code is written, not a promise to destroy it: the answer folds into the real code, and the prototype itself is kept as a **primary source** on a `prototype/<name>` branch out of main, pointed at from the implementation issue. It's the detour in step 2 of the main flow, but reach for it any time a design question is hard to settle on paper.
- **`/research`** investigates a specific question using primary sources. Reuse the resulting evidence where needed.
- **`/to-questionnaire`** comes in when the thing blocking you isn't in your head or the codebase but in **someone else's**, and it writes them a questionnaire to fill in. It's the inverse of `/grill-me`: instead of interviewing you about the subject, it interviews you about the **send** (who it's going to, what you need back) and aims the questions at the gap. What comes back is material for `/grill-with-docs` or `/to-spec`.
- **`/wizard`** is for the steps only a **human** can take: provisioning infrastructure, setting up credentials or CI secrets, clicking through an unfamiliar third-party dashboard, running a one-off migration or cutover. It generates an interactive bash script that opens each URL, captures each value, and writes it into `.env` and GitHub secrets, so the procedure stops being something you re-explain to an agent every time. Model-invoked, so the agent reaches for it the moment it hits a wall only you can pass. If the agent could just do it itself, it should; this is for where a human is genuinely in the loop.
- **`/wait-what`** is the corrective for a message that didn't land. Use it mid-conversation, inside any other skill, and the agent re-pitches what it just said with the context you were missing, in plain English, using the `CONTEXT.md` vocabulary. It works after the fact; `/grill-with-docs` is the upfront cure, because a shared language agreed early is what stops the jargon arriving at all.
- **`/teach`**: learn a concept over multiple sessions, using the current directory as a stateful workspace.
- **`/universal-exam-cram-coach`**: structured last-minute exam prep — parse materials/outline into a wiki + question bank, drill with scoring, review mistakes. Reach for it when a deadline drives the learning, not the other way around.
- **`/life-decision-guide`**: answer concrete life decisions from 《高性价比人生指南》— 该不该做、值不值、怎么选、出事先做什么、能领哪笔钱、犯不犯法。先查书再答，按成本×收益×证据等级排序，每条结论指回出处；查不到就直说书里没写。
- **`/claude-handoff`** (distinct from `/handoff`): hands the **whole current conversation** to a fresh background agent that picks the work up immediately — forward progress without writing a portable file.
- **`/skill-authoring`** is the reference for writing documents agents consume: skills, AGENTS.md, pointed-at docs.
- **`/threat-model`**: pre-code STRIDE threat modeling for features involving auth, credentials, external input, multi-tenancy, or encryption — produces a verifiable security requirements checklist before you start building.

## Other families

Beyond the engineering flow. Ask here when the work isn't shipping application code: content and design, intelligence and reverse engineering, the skill ecosystem itself, one-shot tooling, and the plugin families that live outside this repo. Routing rule is the same as everywhere in this map — each entry names its trigger, not its whole manual.

### Content & design

- **`/writing`**: the orchestration entry for long-form writing. It inspects existing artifacts, recommends the exact stage skill to invoke explicitly (`/writing-fragments`, `/writing-shape`, `/writing-beats`, or post-draft `/writing-humanizer`) with paths and a one-line contrast, and stops until invoked or confirmed.
- **`/writing-humanizer`**: the polish stage after the writing three-piece — strip the AI fingerprint from finished prose (去 AI 味): rewrite stiff passages to read human. Two entries: default one-pass rewrite; when the user asks for detection/metrics/a report it runs the gated flow (script detection → semantic judgment → before-report → confirmed minimal edits → retest diff). It only does post-draft humanizing; explore/exploit stay with the three-piece.
- **`/finesse-ui`**: high-craft web interfaces — brand surfaces, product UI, workflow UI, AI-assistant UI. Anti-slop; when triggered implicitly, recommends `/zine-ui`, `/diagram-design`, or `/finesse-ui <verb>` and stops until invoked or confirmed.
- **`/zine-ui`**: paper-zine visual language for photo/poetic briefs (拾景纸刊): photo collage, image distillation, abstract memory panels. "把这张照片做成页面" → here.
- **`/diagram-design`**: 54 diagram types (architecture, flow, sequence, ER, steps, timeline, git graph, swimlane, quadrant, radial, sankey, fishbone, Wardley, service blueprint, architecture delta, exploded, axonometric plan, event modeling, requirement traceability, schedule network…) rendered as inline-SVG HTML, importable from draw.io/Mermaid/Excalidraw/PlantUML.
- **`/to-ppt`**: presentations — create/edit/replicate/read/export, delivering a PPTD project folder plus a local .pptx (embedded fonts, fade transitions). 做 PPT / 演示文稿 / 汇报 / 课件 / 海报 / infographic → here.
- **`/officecli`**: CLI for Office documents (.docx/.xlsx/.pptx) — create, inspect, proofread, add charts, render to PNG for visual check, no Office install. Collaborates with the document plugins (below): loads their design specs, then executes and renders.
- **`/obsidian-vault`**: search, create, and organize notes in the Obsidian vault with wikilinks and index notes.
- **`/cangjie-skill`**: distill a book/video/podcast/course into an executable skill set (拆书/蒸馏).

### Research & academic publishing (nature-skills)

Use **`/nature`** as the model-routable research-domain entry. It routes to the vendored batch of 25 academic skills plus the shared reference package **`/nature-shared`** (loaded by child skills, never invoked standalone). Generic long-form writing stays with `/writing`, generic diagrams with `/diagram-design`, generic decks with `/to-ppt`.

- **`/nature`**: recommend the smallest matching `nature-*` skill to invoke explicitly with a one-line contrast and stop until invoked or confirmed. Child skills stay on-demand to keep the implicit choice surface small.

- **Literature & reading**: **`/nature-academic-search`** (multi-source search, DOI/引用核验, strict citation audit), **`/nature-downloader`** (lawful full-text PDF access: library, CARSI, OA), **`/nature-literature-pipeline`** (automated literature discovery → scoring → push → archive), **`/nature-citation`** (Nature/CNS supporting references + ENW/RIS/Zotero), **`/nature-ref-verifier`** (multi-source reference verification), **`/nature-reader`** (bilingual source-anchored full-text reader), **`/nature-paper-card`** (01–16 Paper Card), **`/nature-paper-xray`** (reconstruct the authors' actual reasoning), **`/nature-paper-trans`** (page-image Chinese PDF translation).
- **Writing & submission**: **`/nature-writing`** (draft/restructure manuscript sections and first-submission materials), **`/nature-polishing`** (academic polish/translate/tighten), **`/nature-proposal-writer`** (proposal-first 开题/研究方案/申请书; directory slug `nature-proposal-writer`, declared invocation name `/researchwrite` on ZCode and directory key on dsh), **`/nature-social-science`** (social-science topic/argument workbench), **`/nature-rockmech`** (rock-mechanics/mining journal overlay; not Nature-portfolio), **`/nature-statistics`** (statistical reporting audit), **`/nature-data`** (Data/Code Availability + FAIR), **`/nature-figure`** (submission-grade Python/R figures), **`/nature-gds-figure`** (GDSII → Blender device/process figures), **`/nature-reviewer`** (mock peer review), **`/nature-response`** (rebuttal/cover letter/response package).
- **Output & archive**: **`/nature-paper2ppt`** (paper → Chinese lab-meeting PPTX), **`/nature-image2ppt`** (slide images/scans → editable PowerPoint), **`/nature-paper2word`** (Markdown → journal/school-compliant Word), **`/nature-paper-to-patent`** (paper → Chinese invention-patent draft), **`/nature-experiment-log`** (experiment log → Obsidian).

### Intel & reverse engineering

- **`/agent-reach`**: full-web research on any topic, and the **mandatory entry whenever a platform name or URL is shared** (小红书 etc.). Search/调研/查 → here, not the engineering flow.
- **`/research`** also investigates, but against high-trust primary sources, leaving a cited Markdown file in the repo (detailed under Standalone).
- **`/fetchflow`**: orchestrates scraping and reverse engineering toward one data target — routing to `fetchflow-crawl` (crawl4ai) or `fetchflow-reverse` (`reverse-flow`) or a chain of the two. Step 0 runs an authorization pre-audit (`ALLOW` / `CHECKPOINT` stops and asks / `BLOCK` stops outright, result carried as the report's first evidence) and pins a **network profile** for the run (`offline` self-held samples / `lab_only` / `authorized_target_only` / `unrestricted_lab`), stopping if behaviour would exceed the chosen tier; it also checks the local toolchain before starting so tools are called directly rather than handed back to you.
- **`/reverse-flow`**: guided RE of binaries, firmware, mobile apps, scripts, protocol captures, document samples. Malware/suspicious-file analysis also lives here.
- **`/reverse-engineer-anything`**: REA's tool-chain entry (installed and self-managed by `rea setup`, not tracked in git): artifact-level reverse engineering of native, managed, Electron/JavaScript, packaged, firmware, and browser targets with 207 tools and a coverage router. Skip it for ordinary source-repository analysis; fetchflow's `rea-toolchain.md` holds the decision-layer summary.
- **`/museon-cli`**: social-media research, content, accounts, scheduling, publishing, automation, and performance review.

### Cloud & storage

- **`/quarkclouddrive`**: Quark Drive (夸克网盘) official skill — file upload/download (resumable), sharing/saving and share-update queries, search, batch rename with whole-batch undo, album management, AI assistant (file summary & Q&A over 10k+ files). Hard constraint: after `get-share-update-files` or `saveas-update` succeed, the returned `msg` must be shown verbatim, never rewritten or embellished. Use when the user mentions 夸克网盘 or needs cloud storage operations.

### Skill ecosystem & housekeeping

- **`/dao-skill`**: the meta-designer — design, audit, optimize, or evolve a skill; find a skill's root problem before refactoring it.
- **`/vibehub`**: translate vibe-coded descriptions into precise terminology mid-task (tooltip, hover…).
- **`/vision`**: identify and analyze local or web images via vision.js — the first reach when the user asks to analyze/describe/identify an image, or when the message carries "Saved attachments:"; also the fallback when the View agent is unavailable.
- **`/distill-lesson`**: distill this session's lessons into atomic notes in the Obsidian knowledge base, per the project's AGENTS.md §3.5 knowledge-loop convention (沉淀/复盘). The lesson itself belongs **only** in the knowledge base — not in zcode memory or any other memory system.
- **`/kb-search`** retrieves prior lessons when relevant. Use **`/distill-lesson`** for a new reusable lesson.
- **`/neat-freak`** reconciles requested documentation or release state. Inspect residue only within scope and confirm cleanup targets before deletion.
- **`/simplify-codebase`**: evidence-backed code simplification audit — dead code, duplicate state, redundant abstractions.
- **`/git-guardrails-claude-code`**: install Claude Code hooks that block destructive git commands (push, reset --hard, clean, branch -D).

### One-shot tooling (engineering ecosystem)

- **`/setup-matt-pocock-skills`** configures integrations on request.
- **`/project-kickoff`** coordinates the stages needed for the current risk and scope. Only invoke when explicitly named.
- **`/doc-scaffold`** fills requested documentation gaps. Hook installation requires a separate need and authorization.
- **`/setup-ts-deep-modules`**: wire dependency-cruiser so each package is a deep module; implementation reaches main through entry-point files.
- **`/migrate-to-shoehorn`**: migrate test `as` assertions to @total-typescript/shoehorn.
- **`/scaffold-exercises`**: create exercise structures (sections/problems/solutions/explainers) that pass linting.

### Plugin families (outside this repo)

Provided by plugins, not files in this repo; amount to `family:skill` invocations.

- **`documents:docx`** / **`pdf:pdf`** / **`presentations:pptx`** / **`spreadsheets:xlsx`**: office-document workflows — Word edits with tracked changes, PDF production (reports/LaTeX/creative), PPTX via pptxgenjs/python-pptx, spreadsheet handling with a visual acceptance gate.
- **`browser-use:control-browser`**: main-agent-only browser automation — navigate, click, type, fill, screenshot, verify. Delegating to a subagent is forbidden.
- **`browser-use:web-gui-tester`**: GUI-based black-box frontend testing — simulate real user clicks/input/scrolling, verify by screenshot.
- **`android-emulator:android-dev`**: Android app build/run/inspect/light automation (screen capture, UI tree, logs, tap/swipe/type).
- **`computer-use:computer-use`**: full desktop control — operate the machine's GUI directly as a fallback when browser or device automation isn't the right tool.
- **`plugin-creator:plugin-creator`**: scaffold and package a new plugin (a family of skills) per the plugin authoring guide.
