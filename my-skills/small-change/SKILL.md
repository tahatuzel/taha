---
name: small-change
description: Make a bounded edit to copy, translations, styles, simple config, or a single-file internal name or refactor. Use for obvious corrections that fit within three files and preserve business behavior, data models, and public contracts.
---

# Small Change

Use English for all user communication.

## Check the scope

Inspect the target and its immediate references. If available, skim the relevant plan in `.taha/.ai/plans/` or the relevant section of `.taha/.ai/repo_map.md`. Continue with the request and current source when those files are absent.

Use this workflow for an obvious typo or label correction, a copy or translation update, a small CSS adjustment, a straightforward local configuration edit, or a small behavior-preserving rename or refactor confined to one file.

Stop if the change needs more than three files, touches business logic, a data model, or an API, adds behavior, or requires root-cause analysis. Check this boundary before editing and again if the work expands. Explain the scope issue and suggest one skill for the user to invoke manually.

- `add-feature` for a new capability.
- `update-feature` for a change to intended existing behavior or a broader revision.
- `bug-fix` for a defect that needs diagnosis.

## Edit and verify

Make the smallest complete edit. Leave plans and ADRs alone. Inspect the diff to confirm the requested change and preserve unrelated work.

Use a targeted syntax check, lint, typecheck, or build when it provides useful evidence. Skip new tests, the full test suite, and interactive computer or browser control.

Report what changed and which checks ran. If the review was limited to the diff, say so.
