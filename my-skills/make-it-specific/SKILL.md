---
name: make-it-specific
description: Turn a new feature or substantial change into an implementation plan. Use when the user wants to clarify requirements, resolve design choices, or split work before implementation. For project-wide vision or an implementation-only request, use the corresponding workflow.
---

# Make It Specific

Produce an implementation plan under `.taha/.ai/plans/` in the target repository. Write plan documents and ADRs in English. Use English for all user communication. The deliverables are the plan and, when a new architectural decision is agreed, its ADR. Plan the work to follow test-driven development (TDD): tests are written from this plan's Test Spec before implementation begins. The `create-test` skill owns the test-writing and test-validation workflow. Leave implementation and test execution for later. Skill invocation stays manual in v1.

## Establish the specification

1. Read the request and applicable project instructions. Read the relevant parts of `.taha/.ai/repo_map.md`, `vision.md`, `glossary.md`, and `decisions.json` when present. Verify paths and current behavior in the working tree. Note missing context in the handoff when it affects the plan and continue from the request and available evidence.
2. Identify contradictions with the vision, accepted ADRs, or the current contract. Resolve questions the repository can answer. Ask the user about every unresolved choice that could change what is built or how its correctness is judged, including scope, behavior, data, interfaces, errors, compatibility, and acceptance. Use concrete scenarios for edge cases. Offer a recommendation and its trade-off when useful, and ask dependent questions after their prerequisites are settled.
3. Do not leave implementation or test decisions to the implementer or test author. Before saving, close all material questions and make the plan precise enough that an agent can implement it by following the written steps and write tests by following the Test Spec, without choosing product behavior, architecture, APIs, data shapes, error handling, or expected outcomes. If a decision depends on facts in the repository, inspect and record those facts. If a required decision cannot be established from the request or repository, ask the user and wait for the answer. A complete request can proceed without an extra approval round.

## Write the plan

Use one plan for a coherent change. Split larger work only when each part can be implemented concurrently by a separate agent, without waiting for another part or making conflicting edits. Define shared interfaces, data contracts, decisions, and integration behavior in the plan before splitting; part agents must not need to negotiate these with each other. Assign clear, non-overlapping responsibilities and file ownership to each part. If parts must change the same file, specify disjoint edit boundaries and how to integrate them without conflict. Name any dependency on existing, unchanged behavior and verify it is available before planning. Do not split work with unresolved prerequisites between parts; if it cannot be made parallel, keep it in one part or make the prerequisite a completed, separate phase before starting parallel parts. Keep the work ID and slug across parts, using files such as `003-export-part-1.md` and `003-export-part-2.md` with `part_no` values `"1/2"` and `"2/2"`.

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
- **Target Files** — Name confirmed paths, identify proposed new paths, and explain each file's responsibility. For existing files, inspect the relevant code and describe the exact area or contract to change. Do not present guessed paths or unverified current behavior as facts.
- **Non-Goals** — List plausible work deliberately outside the current scope.
- **Implementation Steps** — Give the ordered changes with concrete boundaries: named entry points, data and state changes, interfaces and payloads, validation and error behavior, side effects, and compatibility requirements where applicable. State which existing patterns or decisions must be followed. Make each step actionable without asking the implementer to choose among materially different approaches. State that tests based on this plan's Test Spec are written before implementation. Do not prescribe incidental code mechanics that do not affect behavior or integration.
- **Test Spec** — Specify each scenario as exact preconditions/fixtures, input, action, and expected observable result, including relevant error cases and state or side-effect changes. Name the interface to exercise and deterministic setup where known. Map scenarios to the requirements and acceptance criteria they verify. Tests must be derived from this plan, not inferred from the eventual implementation. Give a separate test author enough information to write assertions without inferring expected behavior from the implementation.
- **Acceptance Criteria** — Write checkboxes for observable completion conditions with unambiguous pass/fail outcomes. Include applicable project checks, their exact commands when known, and the behavior or artifact each check validates. Ensure every in-scope requirement has a corresponding criterion and Test Spec coverage, or state why it cannot be automated.

## Record architectural decisions

Record agreed material changes to data models, architecture, dependencies or services, authentication or authorization, state management, and API contracts. Keep `decision_ids: []` if no ADR applies. Use existing relevant ADR IDs for unchanged decisions.

For each new ADR, append a record to `.taha/.ai/decisions.json`. If missing, initialize it with `{"version": 1, "decisions": []}` before adding the record. Preserve unrelated entries. Include these fields.

- `id` uses the next unused `ADR-NNN` ID. `date` is the decision date in `YYYY-MM-DD` format.
- `status` is `accepted` for the agreed decision and `superseded_by` is `null`.
- `title`, `problem`, `decision`, and `rationale` state the decision and why it was made.
- `alternatives_considered` and `affected_areas` are string arrays. `plan_ids` is an array of quoted work IDs.

When replacing an existing decision, keep the old record and set its `status` to `superseded` and `superseded_by` to the new ID. Add the new ID to each affected plan part's `decision_ids`, and list the shared work ID once in the new ADR's `plan_ids`. Check the existing JSON before updating it. Surface invalid data without replacing it.

Before saving, check that no material product, design, implementation, or test decision remains implicit; each requirement maps to implementation steps, test scenarios, and pass/fail acceptance criteria; and a future agent can follow the plan without making its own decisions. For split plans, also verify that parts use the same agreed contracts and terminology, do not contradict or duplicate scope, have clear file ownership, and can start concurrently without waiting on another part. Include cross-part integration criteria and checks. If any check fails, resolve the gap before writing the plan or keep the work together in one part. Review the saved plan for consistent filenames and part numbers, testable acceptance criteria, and valid ADR links. Report the plan paths, any new ADR IDs, and relevant missing context.
