# Codex runtime contract for pstack skills

Every pstack skill in this plugin targets Codex. This file is the single source for how a Cursor-era instruction maps onto a Codex tool. Read it before editing a skill. When a skill body and this file disagree, this file wins and the skill gets fixed.

## Subagents

| Cursor construct | Codex construct |
|---|---|
| `Task` tool | `Agent` tool |
| `subagent_type: generalPurpose` | `subagent_type: general-purpose` |
| `subagent_type: poteto-agent` | custom agent type installed by `/setup-pstack` from `agents/poteto-agent.md`; fall back to `general-purpose` with the agent file path in the prompt |
| `subagent_type: comment-sicko` | custom agent type installed by `/setup-pstack` from `agents/comment-sicko.md`; fall back to `general-purpose` with the agent file path |
| `readonly: true` | `subagent_type: Explore` when the work is search and reading only; `general-purpose` with an explicit read-only brief when the work must run commands |
| `run_in_background: true` | the default. `Agent` always runs in the background |
| one message, many `Task` calls | one message, many `Agent` calls |
| `model: <slug>` | no equivalent. `Agent` takes no model argument. Never write a model slug |
| `environment: "cloud"` | no equivalent. Every subagent runs on this machine |
| resume a subagent | `SendMessage` with the agent id returned by `Agent` |
| `reasoning level` | set when the agent type is defined, not per call |

Available agent types in a default Codex install include `general-purpose`, `Explore`, `code-review`, `Prototype`, `Research`, `Implement`, `Grilling`, `plan-tickets`, `Neat`, `View`, and `wayfinder`. Use `general-purpose` for work that needs every tool, `Explore` for read-only fan-out, `code-review` for review passes, and `Research` for external facts. `/setup-pstack` installs `poteto-agent` and `comment-sicko` so pstack can use them.

Required `Agent` arguments are `description` (three to five words) and `prompt`. Put the full brief in `prompt`: goal, scope, output path, verification, and what to report. File pointers, not inlined context.

## Questions, todos, sessions

| Cursor construct | Codex construct |
|---|---|
| `AskQuestion` | `AskUserQuestion` |
| `todolist` tool | `TodoWrite` |
| `~/.cursor/projects/<slug>/agent-transcripts/**` | `ListSessions` then `ReadSession` |
| a specific chat's transcript | `ReadSession` with `view: "messages"`; newest first is `view: "activity"` |

`ListSessions` matches a title substring, not full message text. Search by topic words, read candidate sessions, and never read another project's sessions unless the user asks. There is no filesystem transcript directory to glob.

## Skills, rules, paths

| Cursor construct | Codex construct |
|---|---|
| `.cursor/skills/<name>/` | `.agents/skills/<name>/` for a new project skill; `.codex/skills/<name>/` to override |
| `~/.cursor/skills/<name>/` | `~/.agents/skills/<name>/`; `~/.codex/skills/<name>/` also loads |
| `~/.cursor/rules/pstack-models.mdc` | a `pstack profile` block in the project `AGENTS.md`, or `~/.codex/AGENTS.md` for a global profile |
| `plugins/cache/` | `~/.codex/cli/plugins/cache/`; never edit an installed skill there |
| `/create-skill` | the `skill-creator` skill |
| `cursor-team-kit` (`/deslop`, `control-ui`, `control-cli`) | `unslop` and `no-comments`; `create-verification-skill` for a scripted app driver |

A skill may reference a sibling skill by relative path, `../<name>/SKILL.md`, because every skill in this plugin installs under the same directory. Prefer the `Skill` tool by name when the skill is installed.

## Modes, loops, automations

Codex has no custom modes and no `/loop`. A skill attached to one message fades; start the next task with the skill again. For long work use the `autonomous-run` playbook. For scheduled work use `CronCreate`; for deferrable work use `OffPeakCreate`. Neither replaces Cursor Automations or a Slack surface.

## Shell and scripts

The shell is the host's shell, Git Bash on Windows here. Do not assume `bun`. The `poteto-mode/scripts/watch-pr` watcher and `bootstrap.ts` require bun; when bun is missing, poll with `gh` directly and say the watcher was skipped. `worktree-audit.sh` is plain bash and runs anywhere `git` does.

## Writing rules

- No model name, slug, vendor, or reasoning token in a skill body.
- No `Task`, `run_in_background`, `environment: "cloud"`, `readonly`, `AskQuestion`, `generalPurpose`, `agent-transcripts`, or `.cursor` path.
- Role selection is agent type plus verification depth, nothing else.
- Every delegate reads the applicable `AGENTS.md` first; the user's rules override pstack where they conflict.
- When a Cursor feature has no Codex equivalent, say so in one line and continue with the closest Codex mechanism. Do not invent a tool.
