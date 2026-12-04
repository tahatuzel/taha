---
name: update-feature
description: Implement and verify a change to an existing feature, updating its plan and architectural decisions where applicable. Use when the user wants to extend a feature or change its intended behavior. Excludes standalone new features, defects against the intended behavior, and test-only requests.
---

# Update Feature

Change the existing feature through its normal entry points. Preserve behavior and compatibility outside the requested change. Write plan and architectural decision record (ADR) updates in English and use English for all user communication. Skill invocation is manual in v1.

## Establish the behavior change

- Read the user request and applicable `AGENTS.md`. Search `.taha/.ai/plans/` by ID, title, slug, and affected paths. Read the matching plan or part and the relevant records in `.taha/.ai/decisions.json`, including decisions linked through `decision_ids` or `plan_ids`. Follow replacement links to the current decision.
- Inspect the current implementation, its entry points, and affected tests. Identify the intended behavior change and the existing behavior that must remain compatible, including relevant callers and previously created data. If the request conflicts with a current decision, resolve whether it is intended to replace that decision before recording a replacement.
- Continue from the request and repository evidence when a plan, vision, or decision record is absent.

## Update project records

- If the change replaces a material architectural decision, append the replacement to `.taha/.ai/decisions.json` and update the old record in the same edit. Keep the old record and set its `status` to `"superseded"` and `superseded_by` to the replacement ID. Record a new material decision when the change introduces one, such as a data model or API contract decision. Routine behavior edits need no new ADR.
- Use a unique `ADR-NNN` ID and include `date` (YYYY-MM-DD), `status` (`"accepted"`), `superseded_by` (`null`), `title`, `problem`, `decision`, `rationale`, and the arrays `alternatives_considered`, `affected_areas`, and `plan_ids`. If a new ADR is needed and the file is absent, start with `{"version": 1, "decisions": []}`. Preserve unrelated records. Link a new decision to each applicable plan or part via `decision_ids`, and use quoted work IDs in `plan_ids`. Leave `plan_ids` empty if no plan exists.
- Update the matching plan or part to reflect the requested behavior, affected files, test scenarios, and acceptance criteria. Preserve the established frontmatter fields and refresh `updated_at` in each edited file. If no plan matches, proceed with the request.
- For a substantial revision with an independently verifiable outcome, append the next numbered part as `{id}-{slug}-part-{n}.md`. Keep existing filenames and the shared `id` and `slug`. When splitting a single-file plan, keep `{id}-{slug}.md` as part 1 and add `{id}-{slug}-part-2.md`. Update `part_no` in every file to its part number and the current total, such as `"1/2"` and `"2/2"`.

## Implement and verify

1. Update affected tests for the intentional behavior change and add cases for new behavior. Keep checks for unchanged cases. Run focused tests before implementation when practical to distinguish the expected failures from setup or existing failures.
2. Implement the requested change and run the applicable test suites and build using the project's command-line workflow. Use interactive computer or browser control only for a UI change with high visual regression risk and when the user requests it.
3. Check the final diff against the requested behavior and any updated plan. Confirm plan and ADR links resolve. Mark the work or revised part `completed` only when its acceptance criteria are verified.

Report the behavior change, affected plan and ADR records, test and build results, and any blocked checks. If project files were added, moved, or removed, identify the structure changes so the user can decide whether to refresh `.taha/.ai/repo_map.md` manually.
