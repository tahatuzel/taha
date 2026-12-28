---
name: small-change
description: Make a simple edit in up to three files without a plan when no test changes are needed. Use for copy, translations, styling, simple configuration or local refactoring that preserves business behavior and public contracts.
---

# Small Change

Read private project guidance in `.taha/.ai/AGENTS.md` when present alongside applicable repository instructions.

Use English for all user communication.

## Check the scope

Proceed only when the edit is fully determined. Never choose a design, add dependencies or change project memory. Stop and report a blocker if a decision is needed. Limit corrections to your own mechanical mistakes, with at most two attempts per failure.

Work directly from the request, applicable project instructions, the target and its immediate references. No plan or planning step is required. Existing tests may cover the area as long as the edit needs no new or modified tests.

Use this workflow for an obvious typo or label correction, a copy or translation update, a small CSS adjustment, a straightforward local configuration edit, or a small behavior-preserving rename or refactor confined to one file.

Stop if the change needs more than three files, requires new or modified tests, touches business logic, a data model, or an API, adds behavior, or requires root-cause analysis. Check this boundary before editing and again if the work expands. Explain the scope issue and suggest one skill for the user to invoke manually.

- `make-it-specific` to plan a new capability, revise intended behavior or amend a blocked plan.
- `implement-plan` for production edits for the selected plan.
- `bug-fix` for a defect that needs diagnosis.

## Edit and verify

Make the smallest complete edit. Leave plans and ADRs alone. Inspect the diff to confirm the requested change and preserve unrelated work.

Use a targeted syntax check, lint, typecheck, or build when it provides useful evidence. Do not write or change tests, fixtures or snapshots. Skip the full test suite and interactive computer or browser control.

Report what changed and which checks ran. If the review was limited to the diff, say so. After a successful change, suggest `$review` for the same working tree changes. Leave invocation to the user.
