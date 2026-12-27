---
name: setup-matt-pocock-skills
description: "Configure requested issue tracking, triage labels or domain documentation for this repository. Run only on explicit setup requests."
disable-model-invocation: true
---

# Setup Matt Pocock's Skills

## Configure the requested integration

1. Inspect existing project instructions, tracker configuration, remotes and relevant documentation. Reuse functioning settings. Ordinary development requires no setup.
2. Resolve only choices that affect the requested integration. For a local tracker keep existing conventions. For GitHub or GitLab verify the intended repository and access without printing credentials. Keep external PR intake off unless requested.
3. Preview the proposed settings and confirm material choices. Creating labels, changing remotes or publishing externally requires explicit authorization. Do not migrate or overwrite existing rule files as part of setup.
4. Update only the requested sections in place. If a project guide is needed, keep a single `AGENTS.md` with pointers to the adopted settings. Preserve other content. Reuse the project's terminology. Include triage labels only when requested. Use the seed matching the selected integration:

- [issue-tracker-github.md](./issue-tracker-github.md): GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md): GitLab issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md): local-markdown issue tracker
- [triage-labels.md](./triage-labels.md): label mapping (only if `triage` is installed)
- [domain.md](./domain.md): domain doc consumer rules + layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

## Verify

Check that the requested settings resolve to the right files and account. Verify external changes only when authorized. Distinguish proposed settings from applied changes. Report any missing access.
