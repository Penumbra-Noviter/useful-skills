# Evaluation Protocol

Use this reference whenever an evaluation reaches E2 or above, when tuning a skill's trigger description, when attributing whether a skill (or a change to one) actually caused a behavior difference, or when testing a wording change before committing it.

E1 structural review does not need this protocol. This protocol is what upgrades a structural estimate into behavioral evidence; without it, do not report behavior-level scores.

## Source Boundary

- Official line: anthropics/skills `skill-creator` (evaluation loop, trigger-set tuning, analyst pass; inspected 2026-11-04); Claude Code skills documentation (description/when_to_use truncation at 1536 chars, ~5000-token body remount budget, fresh-session on/off comparison); agentskills.io open specification.
- Community line: obra/superpowers `writing-skills` (Iron Law, form-to-failure matching with contrast data, micro-test protocol); Matt Pocock `writing-for-agents` (information hierarchy, no-op hunting, negation failure mode).
- Academic line: ACE — Agentic Context Engineering (ICLR 2026; delta updates prevent context collapse and brevity bias); SkillWeaver (practice before a skill enters the library); ASI — Inducing Programmatic Skills (held-out validation of skill gains).
- Not absorbed: any optimization engine or training loop (ADR-001 decision stands); platform-specific hooks that assume Claude Code runtime.
- Integration decision: merge the three evaluation instruments and the failure-type mapping as the E2+ mandatory path; semantic structure checks land in `evaluation-rubric.md` scoring rules; delta evolution rules land in `evolution-protocol.md`. The eight-dimension weights are unchanged.

## 0. When Each Instrument Applies

| Instrument | Use when | Minimum evidence it can produce |
|---|---|---|
| Baseline attribution (§1) | Deciding whether a skill helps at all, or whether a patch improved behavior | E3 for the tested tasks |
| Trigger evaluation set (§2) | Writing or changing `description` / trigger wording | E2 for trigger behavior (rate-based) |
| Wording micro-test (§3) | Changing any instruction whose effect is contested or surprising | E3 for the tested wording |
| Failure-type mapping (§4) | Prescribing how to fix a diagnosed defect | E1 prescribing; the fix itself still needs §1/§3 |

Running one instrument is enough to justify the specific claim it supports. Do not present a trigger-set result as behavior proof, or a micro-test as full-scope effectiveness.

## 1. Baseline Attribution

A skill's value is a difference, not a property. Same round, parallel dispatch:

1. Snapshot the baseline: for a new skill, the no-skill run; for a patch, the old skill copied aside (`cp -r`).
2. Pick 2–3 representative real tasks — including one boundary case the skill's own docs claim it handles.
3. Run with-skill and baseline on the same tasks in the same session round. Never compare across rounds with different models, tools, or context.
4. Draft assertions before looking at outputs: objective, verifiable, descriptively named (`mode:D-then-C`, not `good-output`).
5. Grade and aggregate: pass rate, time, tokens (mean ± stddev; report stddev only with ≥5 reps).

Analyst pass — run it every time, it is where the real findings live:

- **Non-discriminating assertions**: anything that passes with and without the skill measures nothing. Rewrite it to target the skill's claimed delta, or admit the skill has no measurable effect on it.
- **Flaky items**: assertions that flip between reps. High variance is a finding about the skill, not noise to average away.
- **Cost trades**: a skill that raises tokens or time must justify it with a pass-rate delta.

Verdict rule: if no assertion discriminates between baseline and with-skill, the honest report is "no measurable effect at this evidence level" — not a structural score re-badged as behavior proof.

## 2. Trigger Evaluation Set

The description is the only always-on trigger surface; treat it like a tested interface, not prose.

1. Write ~20 queries: 8–10 positive (should trigger) and 8–10 **near-miss negatives** — queries sharing keywords with the skill but needing a different skill or no skill. Near-misses are the only negatives that test anything; obviously unrelated queries do not discriminate.
2. Split 60% train / 40% held-out. Tune wording on train, **select by held-out score** — selecting on train is how description "optimization" overfits to a handful of phrasings.
3. Run each query ≥3 times (fresh context) and record the trigger rate; single-shot triggering is coin-flip evidence.
4. Iterate wording at most 5 rounds; more rounds mean the root problem is the trigger surface, not the wording.
5. Bias note: current models tend to **under-trigger**. When in doubt, write the description pushy — concrete "use when" phrases beat abstract capability summaries.

Platform budget checks while tuning: keep `description` + `when_to_use` within the ~1536-character trigger-surface budget where the platform enforces it; every body line is a recurring token cost (body remount budget ~5000 tokens per skill).

## 3. Wording Micro-Test

For any single instruction change that is contested or surprising:

1. **Always include an unguided control group** — the same task, no instruction. If the control already reproduces the desired behavior, there is nothing to fix; stop.
2. ≥5 fresh-context reps per variant. Fewer than 5 cannot separate signal from session luck.
3. Read every flagged match by hand. Template echo can impersonate a hit; "the output contains the word X" is not "the model followed the rule".
4. **Variance is the metric**: 5 reps giving 5 different readings means the wording constrains nothing. Rewrite or escalate to a structural fix (script, schema, check).

## 4. Failure Type → Remedy Form Mapping (v1)

Before prescribing any wording fix, classify the failure from the baseline evidence. Using the wrong form is measurable harm: forbidding a shaping failure produced **more** unwanted output than no guidance in contrast runs.

| Failure type | Baseline signal | Remedy form | Wrong form (measured backfire) |
|---|---|---|---|
| Discipline violation | Agent knows the rule and bypasses it under pressure | Explicit prohibition + rationalization table (list the excuses it will make, each with a counter) + red-flag checklist | Positive recipe (does not constrain); more explanation of the rule |
| Output shape | Wrong structure, style, or format | Positive recipe / contract: say what the output **is** (fields, order, worked example) | Prohibition ("don't do X") — pulls the banned shape into context |
| Missing element | Required fields or steps silently absent | Structured REQUIRED slots / output schema | Prose reminders ("remember to include...") |
| Conditional behavior | Correct action not taken when its condition holds | Rule keyed to an observable predicate ("when <observable>, do X") | Unconditional global rule (over-fires elsewhere) |
| No-op bloat | Instruction the model already satisfies by default | Delete the sentence | Any rewrite (a no-op stays a no-op in every form) |

Status: the discipline/shaping split rests on obra's contrast runs (E3) plus Pocock's negation failure mode and Anthropic's anti-MUST guidance (E1). Local micro-test 2026-11-04 (n=5 per arm, single structure-output task): a decidable formatting prohibition and a positive recipe were **equivalent** (both 5/5 clean vs 0/5 for unguided control, zero backfire) — the backfire risk concentrates on prohibitions against a model's **default tendency** ("don't think of an elephant" class), not on decidable format rules. Treat this table as **E1 prescribing discipline**: it picks the form to try; the form itself must then pass §3 (micro-test) or §1 (attribution) before being declared fixed. Re-run the mapping after every batch of local micro-tests; upgrade rows to E3 only with local replay data.

Corollaries:

- Negation failure: "don't think of an elephant" — prohibitions place the banned behavior in context. For shaping failures, phrase the positive target; reserve prohibitions for discipline failures.
- Heavy MUSTs are a smell: prefer explaining **why** so the agent can generalize; keep hard prohibitions for the discipline rows above.
- A no-op sentence costs tokens every run and changes nothing; hunt them line by line, and settle disputes by running the doc, not by debate.

## 5. Reporting

```md
## 道.skill 评测协议记录
工具：baseline attribution / trigger set / micro-test
对照：with-skill vs 无 skill / 旧版快照（同轮并行？是/否）
任务集：正例 n、near-miss 负例 n、held-out n、每任务 reps n
结果：pass_rate（mean±stddev）、tokens/time 对比、触发率（按查询）
analyst pass：非区分断言 n 条（处理：）、flaky n 条（处理：）
结论（仅限本协议支持的强度）：
反测与回滚：
```

Do not copy this record into a verdict as if it were E4. Attribution results support exactly the claims they tested, at exactly the evidence level produced (§0 table).
