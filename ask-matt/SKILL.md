---
name: ask-matt
description: Ask which skill or flow fits your situation. A router over the skills in this repo.
disable-model-invocation: true
---

# Ask Matt

You don't remember every skill, so ask.

Before stating what a skill does or recommending a step be skipped, read that skill's SKILL.md: the summaries here are for orientation only.

A **flow** is a path through the skills. Most paths run along one **main flow**, and three **on-ramps** merge onto it. Everything else is standalone, or a vocabulary layer that runs underneath.

## The main flow: idea → ship

The route most work travels. You have an idea and want it built.

1. **`/grill-with-docs`** sharpens the idea by interview. Start here whenever you are **working in a working directory**: it's stateful, retaining what it learns in `CONTEXT.md` and ADRs. (No working directory? Use `/grill-me` instead, covered under Standalone. Both run the same `/grilling` primitive; `grill-with-docs` is the one that leaves a paper trail, which makes it the better of the two whenever a repo is there to leave it in.)
2. **Branch: can you settle every question in conversation?** If a question needs a runnable answer (state, business logic, a UI you have to see), detour through a prototype, bridged by **`/handoff`** in both directions (a prototype lives in its own directory, which is exactly what `/handoff` is for; see Phase boundaries):
   - **`/handoff`** out, then open a fresh session against that file,
   - **`/prototype`** to answer the question with throwaway code,
   - **`/handoff`** back what you learned, and reference it from the original idea thread.
3. **Branch: is this a multi-session build?**
   - **Yes** → **`/to-spec`** (turn the thread into a spec), then **`/to-tickets`** to split it into tracer-bullet tickets, each declaring its **blocking edges**. A ticket is a vertical slice carrying its own tests, default target ~500 changed lines (hard caps: 1000 / single-digit source files / ≤8 acceptance criteria / ≤3 new seams); a **wide refactor** — one mechanical change whose blast radius fans across the repo, where no vertical slice can land green — is the exception, sequenced **expand–contract** (add the new form beside the old, migrate call sites in batches, delete the old form last) rather than sliced. On a local tracker that's one file per ticket under `.scratch/<feature>/issues/`, worked blockers-first by hand; on a real tracker the edges become native blocking links, so any ticket whose blockers are done can be grabbed: kick off **`/implement`** per ticket, **`/clear`ing context between each one**. Each run needs only its ticket and the spec, so the last one's context is disposable. For the whole spec in one run, **`/implement-spec`** reads the tickets as a **task graph**, runs implementer subagents across the ready **frontier** in parallel, and lands everything on one **integration branch** — reach for it when you'd rather orchestrate the build than drive each ticket yourself.
   - **No** → **`/implement`** right here, in the same context window.

   Either way, **`/implement`** builds each issue by driving **`/tdd`** internally (one red-green slice at a time), then commits its work, then closes out by running **`/code-review`** on the diff — a multi-axis review (Standards + Spec in parallel, **Falsify** when the orchestrator requests it; Architecture when a kickoff's final audit asks for module-structure assessment) — and commits any fixes on top. Its delivery bar is a **test-honesty protocol** (every PASS carries command + exit code + Expected/Actual, freshly generated this session — confidence is not evidence, exit code 0 is; weakening an assertion to get green counts as laundering, fix the code instead) plus a **four-state report** replacing pass/fail: `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT` (context exhausted → hand off, don't push on degraded), `BLOCKED` (no same-model retry — escalate the model or swap the implementer). When the stack involves FastAPI / SQLAlchemy / Pydantic v2 / PySide6, it also reads its own `references/stack-pitfalls.md` rather than re-deriving known traps from memory. When the work goes up as a pull request, **`/pr`** shapes the body: the smallest visual that shows the change, before/after evidence that it works, and a one-way or two-way door call. Reach for **`/tdd`** on its own when you just want to build a concrete behaviour test-first without a full spec, and **`/code-review`** on its own whenever you want to review a branch or PR against a fixed point. **`/retro`** closes the loop: after a build — especially one that went sideways — it looks back over the session and suggests changes to the agent's **environment** (navigation pointers, automated checks, coding standards, steering files), not the code. When review or self-check needs a named falsification checklist, the Falsify axis pulls in **`/simple-logic`**'s capability cards (fallacy-detector, argument-evaluator, root-cause; see Reasoning underneath).

### Context hygiene

Keep steps 1–3 in **one unbroken context window** (don't compact or clear until after `/to-tickets`) so the grilling, spec, and tickets all build on the same thinking. Each `/implement` then starts fresh, working from the ticket and its spec. Run `/retro` in the session it's looking back on, before you clear; after clearing, point it at that session's log instead.

The limit on this is the **[smart zone](https://www.aihero.dev/ai-coding-dictionary/smart-zone)**: the window (~150k tokens on state-of-the-art models) within which the model still reasons sharply. If a session approaches it before `/to-tickets`, don't push on degraded; `/compact` at the nearest phase boundary and carry on (see Phase boundaries).

## On-ramps

A starting situation that generates work, then merges onto the main flow.

- **A new project — or auditing an existing one** → **`/product-facets`**. It derives which orthogonal facets (功能/UI/责任/安全/发布/运维/文档…) the project needs from its **基调** (交付意图 × 业务性质 × 质量强度), each designed and verified separately, so "功能能跑、其他面裸奔" doesn't happen. Carry the facet map into the main flow.

- **Bugs and requests piling up** → **`/triage`**. It moves issues through triage roles and produces agent-ready issues, which **`/implement`** later picks up.

  Triage is only for issues **you didn't create**: bug reports, incoming feature requests, anything that arrives raw. Tickets that `/to-tickets` produced are already agent-ready, so **don't triage them**.

- **Something's broken** → **`/diagnosing-bugs`**. For the hard ones: the bug that resists a first glance, the intermittent flake, the regression that crept in between two known-good states. It refuses to theorise until it has a **tight feedback loop** (one command that already goes red on *this* bug), then fixes with a regression test. Every command, output and artifact it shows you is **redacted first** (secrets become `<REDACTED>`, loops are built against env vars so the credential never reaches the transcript) — if redaction leaves too little to diagnose, it says so and asks instead of pasting the raw. Once the fix is in, its post-mortem runs **`/retro`** in the same session to ask what would have prevented the bug; where the real finding is that there's no good seam to lock it down, that's a job for **`/improve-codebase-architecture`**.

- **A huge, foggy effort: a greenfield project or a huge feature build, too big for one session** → **`/wayfinder`**, the most cognitively demanding flow here. When the way from here to the destination isn't visible yet, it charts a **shared map** of **decision tickets** on the issue tracker and resolves them one at a time, producing **decisions, not deliverables**, until the fog is pushed back and the way is clear. The map is a single `wayfinder:map`-labelled issue acting as an index, its tickets are child issues, and with no tracker configured it defaults to the local-markdown one; everything the human reads names a ticket by **title**, never by bare `#id`. Where **`/grill-with-docs`** sharpens an idea you can hold in one session, wayfinder is for the idea you can't, and it's slower and denser, so save it for exactly that, never a well-scoped feature.

  When the map clears, **it hands off, it doesn't build**: merge onto the main flow at **`/to-spec`**, which collapses the map's linked decisions into a buildable plan, then `/to-tickets` and `/implement` as usual. Looping the map straight into `/implement` skips that collapse and throws the linked detail away, so go straight to `/implement` only when the effort turned out genuinely small.

## Codebase health

Not feature work, just upkeep.

- **`/improve-codebase-architecture`** runs whenever you have a spare moment to keep the codebase good for agents to operate in. It surfaces **deepening opportunities**; picking one _generates an idea_ you can take into the main flow at `/grill-with-docs`. It's the survey that finds the candidates; **`/codebase-design`** (below) is the bench you design the chosen one on.
- **`/improve-python-architecture`** is the same deepening scan scoped to a Python codebase: structural report first, then grill the candidate you pick. Python repo → this one; anything else → `/improve-codebase-architecture`.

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
- **`/research`**: delegate reading legwork to a **background agent**: it investigates a question against **primary sources**, then leaves a cited Markdown file in the repo. Keep working while it reads. The file it produces is something to take *into* the main flow at `/grill-with-docs`, since research feeds the thinking rather than replacing it.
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

- **`/writing`**: the orchestration entry for long-form writing. It checks which piece already exists and routes to the right stage: `/writing-fragments` (explore, mine raw material), `/writing-shape` (exploit, linear paragraphs), `/writing-beats` (exploit, narrative beats). Long article/essay/story → start here.
- **`/writing-humanizer`**: the polish stage after the writing three-piece — strip the AI fingerprint from finished prose (去 AI 味): rewrite stiff passages to read human. Two entries: default one-pass rewrite; when the user asks for detection/metrics/a report it runs the gated flow (script detection → semantic judgment → before-report → confirmed minimal edits → retest diff). It only does post-draft humanizing; explore/exploit stay with the three-piece.
- **`/finesse-ui`**: high-craft web interfaces — brand surfaces, product UI, workflow UI, AI-assistant UI. Anti-slop; routes diagram requests to `/diagram-design`.
- **`/zine-ui`**: paper-zine visual language for photo/poetic briefs (拾景纸刊): photo collage, image distillation, abstract memory panels. "把这张照片做成页面" → here.
- **`/diagram-design`**: 52 diagram types (architecture, flow, sequence, ER, steps, timeline, git graph, swimlane, quadrant, radial, sankey, fishbone, Wardley, service blueprint, architecture delta, exploded, axonometric plan, event modeling, requirement traceability, schedule network…) rendered as inline-SVG HTML, importable from draw.io/Mermaid/Excalidraw/PlantUML.
- **`/to-ppt`**: presentations — create/edit/replicate/read/export, delivering a PPTD project folder plus a local .pptx (embedded fonts, fade transitions). 做 PPT / 演示文稿 / 汇报 / 课件 / 海报 / infographic → here.
- **`/officecli`**: CLI for Office documents (.docx/.xlsx/.pptx) — create, inspect, proofread, add charts, render to PNG for visual check, no Office install. Collaborates with the document plugins (below): loads their design specs, then executes and renders.
- **`/obsidian-vault`**: search, create, and organize notes in the Obsidian vault with wikilinks and index notes.
- **`/cangjie-skill`**: distill a book/video/podcast/course into an executable skill set (拆书/蒸馏).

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
- **`/kb-search`**: read the dev knowledge base (demo vault) for hard-won lessons at the moments they matter — before writing tests, refactoring, or on a debugging failure. Retrieve ≤5 hits from 经验/ notes (read-only). The read half of the knowledge loop; `/distill-lesson` is the write half.
- **`/neat-freak`**: knowledge & governance closeout — reconcile docs/rules/memory with code reality, audit workspace residue, produce a pending-deletion list for confirmation.
- **`/simplify-codebase`**: evidence-backed code simplification audit — dead code, duplicate state, redundant abstractions.
- **`/git-guardrails-claude-code`**: install Claude Code hooks that block destructive git commands (push, reset --hard, clean, branch -D).

### One-shot tooling (engineering ecosystem)

- **`/setup-matt-pocock-skills`** is the Precondition above — one-time repo bootstrap.
- **`/project-kickoff`** is the full engineering pipeline from one goal sentence: Grilling consensus → spec/tickets → parallel Implement agents → code-review → Neat cleanup. It activates **only when the user explicitly names it** (kickoff / 用 kick / 接续 kick / 继续 kick 流) — it never self-triggers, so do not reach for it just because someone says "启动项目 / 布置任务 / 开始这个工程": that phrasing without a kickoff call means the main flow's manual steps 1–3, with kickoff offered as the one-sentence alternative rather than taken unilaterally. Once activated it profiles existing artifacts to resume mid-flight (a declared resume point, or inference from consensus / spec / ticket list / orchestration files), reads its `QUICKREF.md` first, and runs under two independent dials: a **confirmation tier** (谨慎 = every gate waits on you / 快速 = preflight+tickets+dispatch merged into one go-ahead / 全自动 = only consensus, deletion list and final acceptance) and a **project mode** (完整 vs 轻量, where 轻量 collapses the four-axis review to tests+smoke+main-session self-audit and skips packaging and lesson distillation).
- **`/setup-pre-commit`**: Husky + lint-staged (Prettier), typecheck, and tests on commit.
- **`/doc-scaffold`**: stand up a project's documentation structure and its mechanical gates — the standard four (AGENTS/PROJECT_REFERENCE/TO-TICKETS/DEV_LOG) plus optional CODE_WIKI, a DOCUMENTATION_STANDARDS table, and pre-commit checks, all mechanically verified.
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

## Precondition

**`/setup-matt-pocock-skills`**: run before your first engineering flow to configure the issue tracker, triage labels, and doc layout the other skills assume. Custom issue trackers also work.
