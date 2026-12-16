---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save to `D:\Desktop\Craft\handoff` (create the directory first if it does not exist) - not the temporary directory, not the current workspace. This keeps every handoff in one place for unified management and reading. Filename should include the project/topic name plus a date or timestamp so files do not collide.

Start the document with the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

Use this skill when the handoff should be **saved as a file** for later pickup. If the user wants the next agent to start working **immediately** (a fresh background agent seeded with the summary), use the `claude-handoff` skill instead.
