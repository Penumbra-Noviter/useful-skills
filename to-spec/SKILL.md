---
name: to-spec
description: "Turn the current conversation into a concise specification when requested. Publish only with explicit authorization."
disable-model-invocation: false
---

Use the current request and codebase. Reuse existing decisions, glossary and ADRs. Resolve facts directly. Ask only about material gaps.

1. State the problem, intended behavior and observable acceptance criteria.
2. Include relevant constraints, agreed tradeoffs, tests and exclusions. Use existing public seams. Add user stories only where they clarify distinct behavior.
3. Use the project's existing destination. When no destination is specified, provide the spec in the conversation. Publish to a tracker only with explicit authorization. Stop at the requested deliverable.
