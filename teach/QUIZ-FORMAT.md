<!-- 本地扩展（非上游）：teach 上游没有题源契约。上游同步时保留本文件，或按 PROVENANCE 回放。 -->
# QUIZ-FORMAT.md — `reference/_assets/quiz-bank.json`

`reference/_assets/quiz-bank.json` is the single question source for this teaching workspace. Lessons and
review sessions read from it; they never invent a checkpoint inline. Create it lazily — only when the first quiz item is authored.

Why a bank and not inline quiz markup: a lesson is a document you keep, a quiz is a claim about
what the learner can do. Inline quizzes vanish into the lesson's prose, cannot be re-asked later,
and silently drift from what was actually taught.

## Structure

```json
[
  {
    "id": "q0001",
    "topic": "hypertrophy",
    "prompt": "Which variable most directly drives hypertrophy over a mesocycle?",
    "answers": [
      "Progressive overload of volume",
      "Session duration",
      "Number of exercises"
    ],
    "correct": 0,
    "explanation": "Mechanical tension from rising volume, not time in the gym, is the driver.",
    "provenance": "material",
    "source": "https://example.com/zatsiorsky-ch3",
    "lesson": "lesson/01-progressive-overload.md",
    "next_review": null
  }
]
```

## Fields

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | Stable, unique, `q` + zero-padded ordinal. Re-runs reuse the ID; never renumber. |
| `topic` | yes | The concept this checks. Should match a glossary term when one exists. |
| `prompt` | yes | The question as the learner sees it. |
| `answers` | yes | 2–6 options, all the **same word and character count** where the language allows. |
| `correct` | yes | 0-based index into `answers`. Vary it across items; never always 0. |
| `explanation` | yes | Why the right answer is right, in one or two sentences. |
| `provenance` | yes | `material` (🟢), `ai_supplement` (🟡), or `ai_generated` (⚠️). |
| `source` | when 🟢 | The home source link this item is traceable to. Required for `material`. |
| `lesson` | no | The lesson file that taught it, for "where did this come from" follow-ups. |
| `next_review` | no | `YYYY-MM-DD` for spaced re-asking; `null` means unscheduled. |

## Rules

- **Index by ID.** Update the matching topic in the test index, link only the prompt and keep the bank private. Resolve lesson paths from the course root.

- **Bank only.** Never ask a quiz item that is not in the bank. If a lesson needs a new check,
  add the item first, then use it.
- **Provenance is not optional.** An item with `provenance: "material"` and no `source` is invalid;
  drop it or reclassify it as ⚠️.
- **Answers are uniform in length.** Pad wording rather than padding with filler; if you cannot
  make them uniform, shorten the question instead of hinting at the answer.
- **Vary the correct position.** Scan the bank before adding an item; three correct-at-0 in a row
  is a clue.
- **Prune stale items.** An item whose topic was superseded in glossary should be deleted, not
  left as a trap.
- **No bank is not a failure.** A workspace with no `reference/_assets/quiz-bank.json` simply has no quiz surface
  yet; say that instead of improvising questions.
