---
name: bug-fix
description: Use when existing application behavior contradicts an established expectation, producing incorrect results, failures, or regressions.
---

# Bug Fix

Use this coordinator-led flow for behavior defects. The regression test must demonstrate the defect against the unchanged application before implementation begins; the fix addresses the evidenced root cause with the smallest complete change.

## Route and ground the report

- Route a low-impact visible-text or local-style edit with no behavior, data, or access change to `small-change`. Route requested new behavior to `new-feature`.
- Before every bug-fix implementation, the coordinator uses `make-it-spesifik` to ground the report in source and produce the task scope, observable acceptance criteria, dependencies, relevant map entries and active decision IDs. A clear bug is a valid zero-question handoff; unresolved behavior choices wait at the decision gate.
- The coordinator records the original report, target repo/worktree, task scope and the starting Git status/diff. Read project guidance and the relevant task record, map, glossary, and active decisions when available. If `repo_map.md` is missing or stale, run `learn` first; if it cannot complete or leaves a relevant gap, inspect callers, tests, and data flow directly and record the gap. Verify map pointers in source.
- Reproduce the report or collect concrete evidence from errors, logs, recent changes, and source. Trace the incorrect value or behavior to its origin, compare a working path where useful, and record a specific root-cause hypothesis. Do not patch a symptom by guesswork. If the report conflicts with an active decision, pause implementation for the coordinator's decision gate.
- Preserve pre-existing work. Keep the task diff separate from unrelated staged, unstaged, and new files. Subagents may read `decisions.jsonl` but must never edit it; only the coordinator may update it under project rules.

## Prove the defect before implementation

1. Dispatch a distinct, fresh test agent with the original request, task record, acceptance criterion, relevant source/test pointers, and existing test boundary. The agent adds only the narrowest behavior-level regression test and returns its diff, focused command, and predicted failing assertion. It does not edit application code or claim to have observed RED.
2. Review the test diff against the acceptance criterion and task baseline. Confirm the application remains unchanged for this task, then run the focused command yourself. Approve RED only when the intended assertion fails for the reported behavior—not because of a typo, setup error, or unrelated failure—and record the exact command and result.
3. If the test passes or fails for the wrong reason, return it to the test agent or resolve the test/setup issue. If verification is blocked, record what could not be verified and stop before implementation. A prediction is never an observed RED.

## Fix, review, and close

4. Only after coordinator-confirmed RED, dispatch a fresh implementation agent with the task record, approved test diff, root-cause evidence, relevant decisions, and focused command. Require it to verify the cause in source, fix that cause once with the smallest complete change, preserve the approved test, run the focused command and report observed GREEN, and avoid unrelated cleanup. Test changes return to the test agent and require coordinator RED re-approval. If two fixes based on the same hypothesis fail the same check, test that hypothesis directly before another attempt.
5. Dispatch a fresh reviewer who did not write the test or implementation. The reviewer compares the original request and task criteria with the approved test and complete task diff, checks active decisions and relevant code, and runs only authorized relevant tests. Do not start a full build, E2E, or UI automation without explicit authorization. The reviewer reports `ONAY`, `DÜZELTME İSTENDİ`, or `DOĞRULANAMADI`; unavailable verification must be explicit, never reported as passing.
6. Route a test finding to the test agent and repeat the RED gate; route an implementation finding to a fresh code agent; route a changed or conflicting acceptance criterion to the coordinator's decision gate. After each correction, use a fresh reviewer. The reviewer reports evidence and does not edit files.
7. Close only when review is approved and every original acceptance criterion is covered. Record commands and outcomes, preserve unrelated changes, and run `learn` to update map entries for changed files. If `learn` cannot complete, report the map as stale. Only the coordinator handles any eligible durable-decision update.
