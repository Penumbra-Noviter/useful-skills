# Routing Contract: dao-skill → skill-authoring（本地硬化）

This reference is a local hardening patch (not present upstream at gnipbao/dao-skill commit `1cae835`). It makes the previously soft routing between dao-skill's file-producing modes and the creation-layer skill `skill-authoring` a mandatory rule. Keep it in sync with the `## Creation Routing Contract` section in `SKILL.md`; on `git pull` conflict prefer upstream and replay both.

## Why this exists

Soft routing failed in practice: dao-skill is self-contained (own template + production patterns), its official examples produce files without calling any other skill, and no check enforced the handoff — so the ADR-001 collaboration contract (dao decides root/mode, `skill-authoring` executes writing) was model-discretion only. This contract hardens it.

## Trigger conditions

- Mode C · 生成: creating, editing, installing, or publishing a Skill — mandatory before writing files.
- Mode D · 评估 → fixes, Mode E · 返观进化 → patch: mandatory before the file-patching steps that change future behavior.
- Mode A / B (analysis only) and Mode F where no file is produced: contract does not apply.

## Responsibility boundary

| Owned by dao-skill | Owned by `skill-authoring` |
|---|---|
| root problem, tension, 三才 | anatomy: file layout (`SKILL.md`, `scripts/`, `references/`, `assets/`) |
| production pattern selection | principles: predictability, information hierarchy, pruning, leading words |
| repository shape (from `skill-generation-template.md`) | process: init/package/validate scripts |
| `SKILL.md` skeleton | invocation decision (model-invoked vs user-invoked) |
| validation plan (evidence level, Trust) | packaging checks and failure-mode walk |

The two assets are complements, not alternatives: dao-skill's template decides *what* the artifact contains; `skill-authoring` decides *how it is written and packaged*.

## Execution sequence (file-producing modes)

1. Run dao-skill's root/tension/三才/pattern analysis (Mode B/C steps 1-4).
2. Load `skill-authoring` via the platform skill mechanism (ZCode: Skill tool; Codex: skills discovery directory) before writing files.
3. Apply `skill-authoring`'s `references/anatomy.md` + `references/principles.md` (+ `references/invocation.md` for frontmatter choice; `references/process.md` for scripts/packaging) together with this skill's `skill-generation-template.md` and `production-skill-patterns.md`.
4. Write the smallest complete artifact set; add a realistic example or retest prompt.
5. Validate: run this repo's `scripts/quality_check.py <target>` (or full `run_checks.py`) and, when `skill-authoring` provides one, its packaging/validation command.
6. In the Completion Contract, record under 验证及证据级别 that `skill-authoring` was loaded and applied, and name any degradation.

## Degradation

If `skill-authoring` is not discoverable in the environment (e.g. a subagent without the skills list), say so explicitly, fall back to the self-contained flow, and cap evidence claims at E1. Do not silently skip the contract.

## Rollback

Local patches only: `git checkout -- SKILL.md` and `git rm references/routing-authoring-contract.md` restores the pristine upstream checkout (`git status` clean) in `C:\Users\Administrator\.zcode\skills\dao-skill`. Companion assets: the `skill-authoring` collaboration section and `ADR-002` are independent of this file.
