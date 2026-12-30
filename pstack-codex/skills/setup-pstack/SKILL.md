---
name: setup-pstack
description: Configure pstack for Codex. Installs the pstack subagent types, asks for a verification profile, maps each role to an agent type, and writes a pstack profile block into AGENTS.md. Use for /setup-pstack, "configure pstack", "pstack budget", or changing pstack's defaults.
---

# Setup pstack

Codex has no per-call model selection, so pstack configures two other things: which agent type fills each role, and how much verification a run gets. The result is a managed `pstack profile` block in the project `AGENTS.md`, or in `~/.codex/AGENTS.md` when the user wants it global.

## 1. Detect the environment

Enumerate the agent types available in this session. The system prompt lists them. Also check `~/.codex/agents/` and the project's `.codex/agents/` for custom definitions. Do not name an agent type you have not seen. `general-purpose` and `Explore` exist in a default install.

Check whether `poteto-agent` and `comment-sicko` are already installed.

## 2. Install the pstack subagents

Ask once whether to install the pstack agent definitions.

- **Install** (recommended): copy `../../agents/poteto-agent.md` and `../../agents/comment-sicko.md` from this plugin into `~/.codex/agents/`. Create the directory when it is missing. Do not overwrite a different file with the same name without showing the diff and asking.
- **Skip**: every skill falls back to `general-purpose` with the agent file path in the prompt.

New agent types are picked up in a new session. Say that.

## 3. Choose the verification profile

Ask with `AskUserQuestion`, offering these three labels:

- `large — adversarial review and a cross-check of every code-ready head`
- `medium — code review on risky changes, self-check elsewhere`
- `small — self-check only; review when the user asks`

Keep the chosen label in the profile.

## 4. Map roles to agent types

Build the table from these defaults and let the user change any line. A panel role is a list, and each entry gets one subagent.

| role | default |
|---|---|
| code, prose, judgment | `poteto-agent` when installed, else `general-purpose` |
| bug-fix, perf, hillclimb, feature, refactoring | same as code |
| read-only judge, source sweep | `Explore` |
| adversarial review | `code-review` when available, else `general-purpose` |
| research | `Research` when available, else `general-purpose` |
| prototype | `Prototype` when available, else `general-purpose` |
| verification that drives the real artifact | `general-purpose` |
| arena runners | `poteto-agent`, `general-purpose` |
| arena cross-judge pool | `code-review`, `Explore` |
| swarm workers | `general-purpose` |
| interrogate reviewers | `code-review`, `general-purpose` |

Diversity comes from agent type and brief, not model vendor. Codex's `Agent` takes no model argument, so never write a model name.

## 5. Write the profile

Write to the project `AGENTS.md` by default. Ask once whether the user prefers `~/.codex/AGENTS.md`.

Keep the block idempotent with these markers. Replace an existing block in place, preserve everything outside it, and create `AGENTS.md` only when it does not exist.

```markdown
<!-- pstack:profile -->
## pstack profile
<!-- budget: large -->
Role-to-agent-type choices for pstack runs. Delete a line to use the skill default.
code, prose, judgment: poteto-agent
bug-fix: poteto-agent
perf-issue: poteto-agent
hillclimb: poteto-agent
feature, refactoring: poteto-agent
read-only judge, source sweep: Explore
adversarial review: code-review
research: Research
prototype: Prototype
verification: general-purpose
arena runners: poteto-agent, general-purpose
arena cross-judge pool: code-review, Explore
swarm workers: general-purpose
interrogate reviewers: code-review, general-purpose
<!-- /pstack:profile -->
```

When the agents were not installed, write `general-purpose` in every line that names `poteto-agent`.

## 6. Validate

Every agent type named in the block exists in the detected set. The block has both markers and one `budget` line. No model name, slug, or vendor appears in the block. If a chosen type is missing, stop and ask again.

## 7. Report

Tell the user where the profile was written and that it applies to new sessions. Re-running this skill updates the block in place.

## 8. Offer a verification skill (optional)

Check whether the project has a way to drive the real app for proof (a `verify-*` skill, or an existing harness). If not, offer once: "want a project-local verification skill, so agents can drive the app the way a user does and prove changes work? I can generate one with /create-verification-skill." On yes, invoke the `create-verification-skill` skill. On no, move on without pushing.

## 9. Offer a formal verification skill (optional)

Check whether the project already has a formal verification skill (a project skill that runs a model checker, a proof, or another verifier against the code). If not, offer once: "want a formal verification skill, so agents can prove a key property of your code holds in every case in scope, not only the cases tests reach? I can generate one with /create-formal-verification-skill." On yes, invoke the `create-formal-verification-skill` skill. On no, move on without pushing.
