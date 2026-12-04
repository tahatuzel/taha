---
id: "001"
slug: "export-task-titles"
title: "Export Task Titles"
status: "draft" # draft | in_progress | completed | archived
part_no: "1/1"
decision_ids: []
created_at: "2026-12-04"
updated_at: "2026-12-04"
---

# 001 — Export Task Titles

<!-- Replace the example values with the agreed specification and save the file as .taha/.ai/plans/{id}-{slug}.md. For a new multi-part plan, use a suffix such as 003-export-part-1.md. If an existing single-file plan gains a second part, keep its original filename and add the -part-2.md file. Set part_no in every part to its number and the current total. -->

## Goal

Let users export task titles to a CSV file they can open in a spreadsheet. This supports the portability goal in the example project's vision.

## Target Files

- `src/cli.ts` (update) handles the `export-titles` command.
- `tests/cli.test.ts` (update) covers the command's output.

## Non-Goals

- Importing CSV files.
- Exporting task descriptions, owners, or due dates.

## Implementation Steps

1. Add an `export-titles` command that reads tasks through the existing list function.
2. Write a UTF-8 CSV with a `title` header and one row per task in the order returned by the list function. Escape CSV field values.

## Test Spec

- Given tasks titled `Write notes` and `Plan, then "review"`, assert that parsing the exported CSV returns both titles unchanged in order as single fields.
- Given no tasks, assert that the export succeeds and the CSV contains only the header.

## Acceptance Criteria

- [ ] The command exports one title per row. A title containing both a comma and quotes round-trips unchanged through a CSV reader.
- [ ] An empty task list produces a valid header-only CSV.
- [ ] The new and existing tests pass and the build succeeds.

<!--
Architecture decision record (ADR) guidance for .taha/.ai/decisions.json

Record material decisions about data models, dependencies, service or framework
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
