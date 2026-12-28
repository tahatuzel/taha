---
id: "001"
slug: "export-task-titles"
title: "Export Task Titles"
status: "draft" # draft | in_progress | completed | archived
part_no: "1/1"
decision_ids: []
depends_on: []
created_at: "2026-12-04"
updated_at: "2026-12-04"
---

# 001 — Export Task Titles

<!-- Replace the example values with the agreed specification and save the file as .taha/.ai/plans/{id}-{slug}.md. For a new multi-part plan, use a suffix such as 003-export-part-1.md. If an existing single-file plan gains a second part, keep its original filename and add the -part-2.md file. Set part_no in every part to its number and the current total. -->

## Goal

Save the original request in `001-request.txt` beside this plan.

User requirement: Export task titles as UTF-8 CSV on stdout with a title header, LF endings and one field per task in list order.

Baseline: The existing export-titles CLI writes raw comma-joined fields without a header. No prerequisite plans.

Invariants: Preserve list order, storage contents and existing error propagation.

## Target Files

- Production: update `src/cli.ts`, function `exportTitles(): Promise<void>`.
- Tests: update `tests/cli.test.ts`, Vitest suite `export-titles`.

## Non-Goals

No changes to command registration, storage, task filtering, stderr or exit codes. No new dependencies.

## Test Spec

Use the existing isolated in-memory fixture from `tests/helpers/cli.ts`. In each case import and call `await runCli(["export-titles"], titles)` with the string array below. The helper seeds a fresh store and returns captured stdout as a string, then restores streams and clears the store. Assign the result to `stdout`. Run V1 and V2 before production edits.

### T1 - Quote and preserve order

Add test `quotes special titles` for AC1. Use `["Write notes", 'Plan, then "review"', "A\nB"]`. Assert `expect(stdout).toBe('title\nWrite notes\n"Plan, then ""review"""\n"A\nB"\n')`. Expect Red because the raw output lacks the header and escaping.

### T2 - Empty list

Add test `writes header only` for AC2. Use `[]`. Assert `expect(stdout).toBe("title\n")`. Expect Red because the current output is empty.

## Implementation Steps

### S1 - Update exportTitles in src/cli.ts

Keep the existing signature and `await listTasks()` from `src/tasks.ts`, including error propagation. Replace only the raw join and stdout write. Initialize rows with `["title"]`. For each task in result order, append its title unchanged unless `/[",\r\n]/` matches. In that case replace each `"` with `""`, then wrap the field in double quotes. Write `rows.join("\n") + "\n"` once via the existing `process.stdout.write`. Stop for a missing helper or changed task shape. Rerun V1 and V2 expecting T1 and T2 Green, then run the full suite and build.

## Verification

Run from the repository root with Node 22 and installed locked dependencies. This example assumes an existing `tests/run-case.mjs` Vitest adapter. Confirm its path and output against the target checkout. It must run exactly one matching case, reject skipped or missing cases, and report the case name with the observed assertion outcome. Setup and discovery errors must produce distinct failures. Stop and report any mismatch.

### V1 - Special characters and order

```json
{
  "step": "S1",
  "test": "T1",
  "transition": "red_to_green",
  "test_files": ["tests/cli.test.ts", "tests/helpers/cli.ts", "tests/run-case.mjs"],
  "command": ["node", "tests/run-case.mjs", "tests/cli.test.ts", "export-titles", "quotes special titles"],
  "red": {"exit": 1, "stdout": "quotes special titles FAIL expected CSV but received raw joined titles"},
  "green": {"exit": 0, "stdout": "quotes special titles PASS"}
}
```

### V2 - Empty input

```json
{
  "step": "S1",
  "test": "T2",
  "transition": "red_to_green",
  "test_files": ["tests/cli.test.ts", "tests/helpers/cli.ts", "tests/run-case.mjs"],
  "command": ["node", "tests/run-case.mjs", "tests/cli.test.ts", "export-titles", "writes header only"],
  "red": {"exit": 1, "stdout": "writes header only FAIL expected header but received empty output"},
  "green": {"exit": 0, "stdout": "writes header only PASS"}
}
```

After both checks pass for S1, run `npm test -- --run`. Expect exit 0 with all existing tests and both new cases passing without skips. Run `npm run build`. Expect exit 0 and generated `dist/cli.js`.

## Acceptance Criteria

- [ ] AC1 - Exported titles retain order and special characters in valid one-column CSV (T1, S1, V1).
- [ ] AC2 - Empty input produces only the header and LF (T2, S1, V2).

<!--
Architecture decision record (ADR) guidance for .taha/.ai/decisions.json

Consider reversal cost, missing context and real trade-offs before recording decisions about data models, dependencies, service or framework
selection, authentication, authorization, state management, API contracts, or
existing architecture. For routine UI changes and small refactors with no
related decision, keep decision_ids empty.

Append an accepted decision to the decisions array using this record shape.
Use a unique ADR id. Reference it in decision_ids and include the matching plan
id in plan_ids. Keep prior records. When an accepted decision is replaced, set
its status to "superseded" and its superseded_by to the replacement ADR id.

{
  "id": "ADR-001",
  "date": "YYYY-MM-DD",
  "status": "accepted",
  "superseded_by": null,
  "title": "<short decision title>",
  "problem": "<what needs a decision>",
  "decision": "<chosen approach>",
  "rationale": "<why this approach fits>",
  "alternatives_considered": ["<alternative and reason for rejecting it>"],
  "affected_areas": ["<path or component>"],
  "plan_ids": ["001"]
}
-->
