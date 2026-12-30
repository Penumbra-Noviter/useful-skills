---
name: implement-spec
description: "Implement an entire approved spec across interdependent tickets in dependency order and verify integration."
disable-model-invocation: true
---

Implement the approved specification. Reuse its existing plan and tracker. For a single coherent change, use `implement` directly.

1. Identify deliverables, dependencies and acceptance checks. Work in dependency order. Reuse the current integration branch when appropriate.
2. Delegate only when authorized and useful. Parallel writers need separate branches and worktrees based on the integration tip, with disjoint write scopes. Preserve local work. Serialize conflicting changes.
3. Test each change, then verify combined behavior and shared files after integration. Respect required checks and use independent review for high-risk changes. Recheck fixes against the affected paths.
4. Report completion and unresolved risks. Changes to external tickets, PR creation or publication require authorization. Preserve unrelated work and obtain confirmation of cleanup targets before removing worktrees.
