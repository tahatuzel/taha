# Execution rules for create-test and implement-plan

The user selects the plan, part and phase in each session and manages reviews and retries. Start from the current checkout and the user's request. Never require earlier chat, review receipts, plan revisions or execution logs. Invocation authorizes only the requested phase. Respect all project and user approval boundaries.

On a repair read [open findings](review-cycle.md) before the scope snapshot. Address all applicable findings together within the selected phase and ownership. Report each finding ID, changed paths and evidence. Leave cache updates to reviewers. Check prerequisites before editing. For graph tasks follow the [task cycle](plan-scope.md#task-cycle) before any edits. Legacy test creation requires only test prerequisites. For production verify the required upstream behavior exists before proceeding. Use isolated checkouts for concurrent edits so scope snapshots do not include another mission's writes. Stop for a changed contract, missing required helper, unexpected scope, unresolved decision or regression requiring diagnosis. Report the mismatch and leave the next invocation to the user.

Follow planned paths, boundaries, public and shared contracts, required algorithms and observable outcomes. Within authorized files choose local names, imports, private helpers and equivalent control flow when left open. Never invent behavior, change contracts, add dependencies, edit project memory or weaken tests to pass checks. Preserve unrelated work. Correct only your own mechanical errors such as syntax or incorrect imports, at most twice per unexpected failure. Rerun the same check after each correction. Stop immediately if a material decision is needed.

## Scope check

From the target Git root use `.taha/scripts/validate_scope.py`. Use a fresh private temporary file outside the worktree for each pass. Capture before edits and check after verification, including on early exit.

```text
python -B .taha/scripts/validate_scope.py snapshot "<baseline>"
python -B .taha/scripts/validate_scope.py check "<baseline>" --allow "<path>" --allow "<another-path>"
```

Restrict graph edits to the selected task's writes intersected with the phase's permitted files. Shared read-only test_files do not grant write access. Repeat --allow only for exact repository-relative paths authorized for this phase. The snapshot includes ignored `.taha/` and `.agents/skills/` files. Neither may be allowlisted. Inspect the actual diff and new files too, including changes within previously dirty files. Check ignored outputs separately. Report unexpected changes without reverting them or assuming authorship. If the tool is unavailable, record the limitation and compare before/after contents manually. Stop if scope cannot be established.

## Failure routing

Stop at the affected step and leave the next invocation to the user. Keep the original request and expected behavior fixed during diagnosis.

| Evidence | Next action |
| --- | --- |
| Ambiguous intent or conflicting requirements | Resolve with the user before a planning amendment and plan review. |
| Missing prerequisite due now or incorrect plan assumption | Verify the prerequisite or amend via `$make-it-specific`, then repeat `$plan-review`. |
| PLAN_DEFECT | Amend via `$make-it-specific`. Revalidate the graph and repeat `$plan-review` for affected tasks and consumers. Reconcile and review only affected tests. Revisit the entire plan if the goal or shared scope changed. |
| TEST_DEFECT | Repair all related cases together via `$create-test` and repeat `$test-review` for the same S. Preserve independent tasks and the plan. |
| Wrong assertion, missing coverage or unexpected pass | Request independent `$test-review`. Correct defective tests via `$create-test` and repeat test review. For an interrupted edit follow [recovery](verification.md#recover-an-interrupted-step) first. |
| Production defect with sound tests | Retry the affected `$implement-plan` step using recovery if edits remain. For an independent bug outside this plan use `$bug-fix`. |
| Missing tool, service or fixture setup | Restore the documented environment and rerun the affected phase. |
| Scope violation, ambiguous ownership or exhausted retries | Preserve the checkout. Escalate for independent diagnosis before any more edits. |

## Chat handoff

Start with `STATUS: <value>`. Use the first applicable outcome.

- `BLOCKED` for a decision, missing prerequisite due now, ambiguous target or scope issue.
- `VERIFICATION_FAILED` for an unexpected failure or unavailable required check.
- `PARTIAL` for interrupted work or pending parts in the requested scope.
- `TESTS_CREATED` when all selected tests are written or covered and all ready checks match. Documented [deferred checks](plan-scope.md#deferred-checks) alone do not make test creation partial or blocked.
- `IMPLEMENTED` for completed production work with all required checks passing.

Reserve final acceptance for review. Keep the report concise.

- Identify the plan, part and phase. List completed and pending IDs, changed files, scope result and deviations.
- For each check give V ID, command, expected and observed result, exit code, passed/failed/skipped counts where applicable, artifacts and relevant sanitized diagnostics. Explicitly identify checks not run and why.
- For a blocker give expected vs observed behavior, location, attempts, required decision and restart point. Leave the next invocation to the user.
