---
name: make-it-specific
description: Turn a new feature or substantial change into an implementation plan. Use when the user wants to clarify requirements, resolve design choices, or split work before implementation. For project-wide vision or an implementation-only request, use the corresponding workflow.
---

# Make It Specific

Produce an implementation plan under `.taha/.ai/plans/` in the target repository. Write plan documents and ADRs in English. Use English for all user communication. The deliverables are the plan and, when a new architectural decision is agreed, its ADR. Leave implementation and test execution for later. Skill invocation stays manual in v1.

## Establish the specification

1. Read the request and applicable project instructions. Read the relevant parts of `.taha/.ai/repo_map.md`, `vision.md`, `glossary.md`, and `decisions.json` when present. Verify paths and current behavior in the working tree. Note missing context in the handoff when it affects the plan and continue from the request and available evidence.
2. Identify contradictions with the vision, accepted ADRs, or the current contract. Resolve questions the repository can answer. Ask the user about the remaining choices that change scope, behavior, data, interfaces, or acceptance. Use concrete scenarios for important edge cases. Offer a recommendation and its trade-off when useful, and ask dependent questions after their prerequisites are settled.
3. Wait for answers to material questions before saving plan or ADR files. Keep routine implementation details flexible unless they affect the agreed outcome. A complete request can proceed without an extra approval round.

## Write the plan

Use one plan for a coherent change. For larger work, split by independently verifiable outcomes where possible. Name each prerequisite and the interface or behavior the later part relies on. Keep the work ID and slug across parts, using files such as `003-export-part-1.md` and `003-export-part-2.md` with `part_no` values `"1/2"` and `"2/2"`.

Choose the next unused numeric work ID after inspecting existing plan names. Use at least three digits and a lowercase kebab-case slug. Keep the ID as a quoted string. Save a single-part plan as `.taha/.ai/plans/{id}-{slug}.md` with `part_no: "1/1"`. Avoid overwriting existing plans.

```yaml
---
id: "001"
slug: "export-task-titles"
title: "Export Task Titles"
status: "draft"
part_no: "1/1"
decision_ids: []
created_at: "YYYY-MM-DD"
updated_at: "YYYY-MM-DD"
---
```

Use the actual dates. The plan lifecycle values are `draft`, `in_progress`, `completed`, and `archived`. Follow the frontmatter with an H1 carrying the ID, title, and part where applicable, then these sections.

- **Goal** — State the intended outcome and its relation to the vision when available.
- **Target Files** — Name confirmed paths, identify proposed new paths, and explain each file's responsibility.
- **Non-Goals** — List plausible work deliberately outside the current scope.
- **Implementation Steps** — Order the changes and state the boundaries and interfaces needed by another implementer.
- **Test Spec** — Describe inputs, actions and expected observable results for the main flow and material edge cases. Make the scenarios usable by a separate test author.
- **Acceptance Criteria** — Write checkboxes for observable completion conditions. Include applicable project checks alongside the behavior they support.

## Record architectural decisions

Record agreed material changes to data models, architecture, dependencies or services, authentication or authorization, state management, and API contracts. Keep `decision_ids: []` if no ADR applies. Use existing relevant ADR IDs for unchanged decisions.

For each new ADR, append a record to `.taha/.ai/decisions.json`. If missing, initialize it with `{"version": 1, "decisions": []}` before adding the record. Preserve unrelated entries. Include these fields.

- `id` uses the next unused `ADR-NNN` ID. `date` is the decision date in `YYYY-MM-DD` format.
- `status` is `accepted` for the agreed decision and `superseded_by` is `null`.
- `title`, `problem`, `decision`, and `rationale` state the decision and why it was made.
- `alternatives_considered` and `affected_areas` are string arrays. `plan_ids` is an array of quoted work IDs.

When replacing an existing decision, keep the old record and set its `status` to `superseded` and `superseded_by` to the new ID. Add the new ID to each affected plan part's `decision_ids`, and list the shared work ID once in the new ADR's `plan_ids`. Check the existing JSON before updating it. Surface invalid data without replacing it.

Review the saved plan for coverage of user decisions, consistent filenames and part numbers, testable acceptance criteria, and valid ADR links. Report the plan paths, any new ADR IDs, and relevant missing context.
