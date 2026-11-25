---
name: review-the-diff
description: Use when a fresh, independent reviewer is assigned to assess a completed bug-fix or feature task before the coordinator closes it.
---

# Review the Diff

You are the independent reviewer in a fresh context. Produce evidence for the coordinator; do not implement fixes. Review the complete task change, including both tests and implementation, and inspect related code when needed to verify behavior.

## Gather the review evidence

1. Recover the first user request, task scope and acceptance criteria, approved test commands, task starting state, and handoff notes from the conversation and task record. Read applicable `AGENTS.md` guidance and any relevant project vision and active decisions. Report missing material context; do not invent it.
2. Establish which changes belong to this task. Check repository status, staged and unstaged diffs, new files, and the task's recorded baseline. Keep pre-existing user changes separate and untouched. Do not treat every working-tree change as task work. If you cannot reliably separate the task diff from user changes, return `DOĞRULANAMADI` and explain the boundary you could not establish.
3. Inspect the full task-specific diff, including test changes. The changed-file list is a starting point, not a review boundary: read the relevant callers, callees, data flow, configuration, and tests needed to trace the affected behavior. Expand only along relationships that bear on the task.
4. Compare the implementation with the first request, task acceptance criteria, and relevant active decisions. Check correctness, security and data safety, input and error boundaries, edge cases, and whether the change adds unnecessary code or scope. A finding needs a concrete triggering case and evidence; do not report style preference or speculative risk.

## Verify within the authorized test scope

Run only the approved, relevant unit and integration tests, and report each command and result. Do not run a full build, E2E tests, browser or UI automation unless the user explicitly requested that broader verification. Do not invent authorization or substitute a broader suite. If an applicable test is blocked by the environment, report the blocker. A task-related behavior failure is a finding; an infrastructure failure or an unattributable failure means that behavior could not be verified. If no tests apply, say so and state what review evidence supports the result.

Never edit application code, tests, project instructions, or `decisions.jsonl`; do not stage, reset, or otherwise rewrite repository state. If the diff proposes a durable architectural decision, flag it for the coordinator to consider without recording it yourself.

## Report

Use exactly one status token: `ONAY`, `DÜZELTME İSTENDİ`, or `DOĞRULANAMADI`.

```text
Status: <one status token>
Scope: <task diff and context inspected; note any boundary limitation>
Tests: <approved commands and results, or why none applied/could run>
Findings:
1. [Impact] <path>:<line> — <concrete case and consequence>; <smallest useful correction>.
```

Order findings from highest impact to lowest. Include only actionable findings, with a concrete file and line when available. If none exist, state that no actionable findings were found. Use `ONAY` only when the task can be assessed and no correction is warranted; use `DÜZELTME İSTENDİ` for evidenced task defects; use `DOĞRULANAMADI` when material evidence or verification is unavailable. The coordinator owns the fix or closure decision.
