---
name: code-review
description: "Review a branch, PR, work in progress or changes since a fixed point. Select review axes by risk. Support focused and independent reviews."
disable-model-invocation: true
---

## Axis selection (单轴)

Choose the smallest review that covers the request. For a local change, review the diff directly and stop after checking requirements, affected behavior and plausible failures. Report supported findings and any skipped scope. No separate agents, evidence files or per-axis tables are needed for that path.

- **Standards** checks applicable project constraints and safety.
- **Spec** compares the change to the requested behavior and flags scope expansion.
- **Falsify** exercises failure paths, including silent failure, rollback and concurrency risks.
- **Architecture** examines changed module boundaries when relevant.

Use independent review for high-risk changes or when requested. A requested single axis limits the review to that axis. Delegate only as permitted, using the relevant briefs below.

## Resource Guide

Running the Falsify axis, or consuming audit findings, read `references/falsify-pitfalls.md` first — knowledge-base-distilled review pitfalls (pin the defect's layer, red-before-green regression tests, cover the defense mechanism's own state machine, coverage figures need a `--cov` scope, audit output is a stale snapshot). Pass this reference into the Falsify sub-agent brief.

For language-specific do-not-report guidance, Standards and Falsify sub-agents read `references/negative-checklists.md`, taking the section matching the diff's languages (Python / TS·JS / Go / Rust today). It layers on top of the skip list in the credibility gate below. Languages without a checklist section get **only** the generic skip list — a deliberate degradation, not an omission; do not pretend unlisted languages have specialized protection.

## Reviewer posture

The reviewer is an **auditor, not a collaborator**. 
- Do not propose fix suggestions or alternative implementations — report what's wrong, not how to fix it.
- Blocking issues are returned to the implementer for repair; the reviewer's job is to find them, not fix them.
- Distinguish hard violations (documented standard breaches) from judgement calls (smell heuristics).

Use the supplied task, local spec or configured tracker. A review never requires installing a tracker.

## Single source

This skill defines the review contract. The local `~/.zcode/agents/code-review.md` delegates to it. `project-kickoff/validate_skills.py` checks the shared terminology.

## Report credibility gate

The reviewer is only as useful as its findings are trustworthy. An LLM reviewer's primary failure mode is manufactured findings, filler nits, and severity inflation — not missed ones. Enforce these rules on every axis:

- **Confidence filter.** Report a finding only if you are >80% sure it is a real problem for this codebase. Skip stylistic preferences unless they violate project conventions.
- **Pre-Report Gate (four questions).** Before writing any finding, all four must be answerable; if any is "no" or "unsure", downgrade severity or drop the finding:
  1. Can I cite the exact file and line?
  2. Can I name the concrete failure mode — input, state, and bad outcome? If you can't name the trigger, you are pattern-matching, not reviewing.
  3. Have I read the surrounding context (callers, imports, tests)? Many apparent issues are already handled one frame up or guarded by a type.
  4. Is the severity defensible? A missing docstring is never HIGH; a single bad `any` in a test fixture is never CRITICAL. Severity inflation erodes trust faster than missed findings.
- **HIGH/CRITICAL require proof** — exact snippet + line, the specific input→state→outcome scenario, and why existing guards (types, validation, framework defaults) don't catch it. Missing any of the three: demote to MEDIUM or drop.
- **Zero findings is a valid outcome.** A clean review is a clean review; do not manufacture findings to justify the invocation.
- **Skip the known false positives** unless this codebase gives you specific evidence to the contrary: "consider adding error handling" on calls whose error path is handled upstream (framework middleware, error boundaries, top-level try/catch); "missing input validation" on internal functions whose callers already validate; well-known constants (HTTP status codes, common timeouts, array index 0); exhaustive switches or generated code flagged as "too long"; N+1 queries on fixed-cardinality loops or batched paths; fire-and-forget calls (logging, metrics, queue pushes) flagged as "missing await"; `Math.random()` in non-cryptographic contexts; `eval`/`Function` in an explicitly code-loading plugin surface.
- **Negative checklists layer on top of the skip list.** The skip list above is language-agnostic and heuristic. Sub-agents reviewing a language that has a section in `references/negative-checklists.md` (currently Python, TS/JS, Go, Rust) must additionally read the matching section and honor its concrete "do not report" exclusions (e.g. mutable-default-argument patterns in a function that never mutates the argument; `.pyi` stub unused imports; Go timer `.Stop()` missing on Go 1.23+ where it is not a leak; Rust `clone()` required by ownership or test-only `unwrap`). A finding that trips an exclusion must carry diff evidence that proves the exclusion doesn't apply. The repo's own documented standards still override the checklists; anything tooling enforces is skipped regardless. For languages without a checklist section (Java, shell, C#, ...), run on the generic skip list alone and say so in the coverage notes — falling back to the generic gate is the designed behavior, never an excuse to invent language-specific exclusions on the fly.

When tempted to flag one of the above, ask: "would a senior engineer on this team actually change this in review?" If no, skip it.

Apply this gate to direct and delegated reviews.

## The remove pass

Drafting findings and vouching for them are different jobs. After a sub-agent drafts its findings and before it reports them, it runs one remove pass:

1. Switch from reviewer to fact-checker. Your only job now is to remove comments the evidence **proves** wrong — not comments that are weak, low-value, or unprioritized.
2. The two mistakes are not equally bad: keeping an incorrect comment costs a reviewer a few seconds of attention; removing a correct comment silently destroys a real finding. It never reaches anyone, and nobody learns that it was dropped.
3. So when your evidence falls short of proof, **approve** (keep). "Suspicious", "I cannot verify this", "low value", "the flagged code looks fine to me", and "I would not have raised this" all mean keep. If the credibility gate says it's below reportable threshold, downgrade or drop it there — not here.
4. Report discarded findings only when audit evidence is requested.

The remove pass is deliberately asymmetric: it protects real findings from the reviewer's own later doubt. The credibility gate stops noise at the front door; the remove pass stops the reviewer from second-guessing correct findings at the back.

## Coverage discipline

Account for all entries in the scoped manifest. Explicitly identify excluded, oversized or unreviewed files and why. For delegated reviews, reconcile each agent's reviewed paths and skips. Keep full tables for audits that request them.

## Line anchoring

Position drift is the second most common failure mode after skipped files: findings that are real but land on the wrong line or file cost the implementer a hunt and erode trust in every later finding. Anchor discipline:

- Every finding quotes the **exact snippet** (the verbatim lines from the diff, not a paraphrase) and cites the **new-file** line number, `file:line`.
- No snippet, no finding: if you cannot quote the code you mean, you do not yet have a finding. Paraphrase is the leading cause of drift — the same bug at line 82 reported "around line 70" because the reviewer summarized.
- For diff-only hunks, quote the `+` lines exactly. For findings in unchanged context, quote the unchanged lines.
- When you must locate a finding whose snippet spans deleted lines, anchor to the nearest surviving new-file line and say so.
- Unanchored by necessity → downgrade one severity. The orchestrator verifies every 🔴 against the working tree in step 5.

## Severity markers

Every finding opens with one marker, mapped to the severity language above:

- 🔴 blocker — must fix before merge: a documented-standard breach, exploitable flaw, data-loss/corruption risk, or broken contract.
- 🟡 suggestion — a real problem worth fixing, not merge-blocking: missing validation, unclear logic, duplication to extract.
- 💭 nit — include optional polish only when explicitly requested.

## Process

### 1. Pin the fixed point and build the review-file manifest

Use the requested fixed point or unambiguous task baseline. Ask only if the choice would materially change what is reviewed.

Capture both diff commands once, because they must be identical across every sub-agent: the tracked changes are `git diff --merge-base <fixed-point>` (compares against the merge-base, so an unmerged branch doesn't drag in unrelated history), and the untracked files are `git ls-files --others --exclude-standard` (they exist on disk but in no commit, so a work-in-progress review that skipped them would silently miss the newest work). List the commits with `git log <fixed-point>..HEAD --oneline`.

Verify the baseline and scope, including untracked files. Report an empty change set without starting reviewers.

Then build the **review-file manifest** every sub-agent must cover — `git diff --merge-base <fixed-point> --name-status` plus `git ls-files --others --exclude-standard` (untracked files enter the manifest as additions), plus `--numstat` where you need size or binary detection. Apply a deterministic filter before listing files. The filter is a hard constraint, not a suggestion; the manifest the sub-agents receive reflects only this filter, not the reviewer's judgement:

1. **Binary files** — `git` reports `-`/`-` for their numstat; drop.
2. **Test files** — `**/*_test.go`, `**/*.test.{js,jsx,ts,tsx}`, `**/*.spec.{js,jsx,ts,tsx}`, `**/__tests__/**`, `**/*_test.py`, `**/test_*.py`, `**/*_spec.rb`, `**/*Test.java`, `**/*Tests.java`, `**/src/test/**`, `**/spec/**`. These stay readable as *context* by sub-agents (a test can prove a contract), but they are not comment targets.
3. **Generated / dependency trees** — `**/generated/**`, `**/vendor/**`, `**/node_modules/**`, `**/dist/**`, `**/build/**`, `**/target/**`.
4. **Lock and manifest lockfiles** — `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `poetry.lock`, `Cargo.lock`, `go.sum`.
5. **Oversized** — review in sections or report uncovered files and limitations explicitly.

Include explicitly requested files. For changes spanning roughly 12 files or 400 lines, mark `LARGE_CHANGESET` and plan the riskiest checks first.

### 2. Identify the spec source

Use the request, supplied specification or linked issue. Without a reliable requirement, note the limitation and review the verifiable behavior. Do not invent missing requirements.

### 3. Identify the standards sources

Anything in the repo that documents how code should be written, such as `CODING_STANDARDS.md` or `CONTRIBUTING.md`.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 4. Review the selected axes

For a `LARGE_CHANGESET`, prioritize high-impact paths before reviewing the rest. Give delegated reviewers a fixed point, scope, requirement sources and a pointer to this skill. Apply the same credibility gate, remove pass, negative checklist and line anchoring in each review.

- Check documented standards, secrets and trust boundaries. Treat smells as prompts for investigation. Only flag abstractions or duplication with a concrete cost or defect.
- Trace changed requirements to reachable behavior and tests. For Falsify, try a specific boundary or error state and explain why caller checks cannot prevent the failure.
- Assess architecture only where the diff changes ownership or coupling. Respect prior decisions and cite actual affected callers.

### 5. Aggregate

Reconcile coverage, verify blocker anchors in the working tree and merge duplicate findings. Report impact, location and reproducer in severity order. State material limits and unreviewed scope. Zero findings is valid. Recheck fixes and affected callers without starting another full review by default.
