# Execution rules for create-test and implement-plan

The user selects the plan, part and phase in each session and manages reviews and retries. Start from the current checkout and the user's request. Never require earlier chat, review receipts, plan revisions or execution logs. Invocation authorizes only the requested phase. Respect all project and user approval boundaries.

Check prerequisites before editing. For dependent parts, verify the required behavior exists before proceeding. Stop for a changed contract, missing required helper, unexpected scope, unresolved decision or regression requiring diagnosis. Report the mismatch and leave the next invocation to the user.

Use the named files, symbols, helpers and prescribed operations. Follow local conventions for variable names, import order and formatting within authorized edits. Never design helpers, substitute algorithms, change contracts, add dependencies, edit project memory or reinterpret behavior to pass checks. Preserve unrelated work. Correct only your own mechanical errors such as syntax or incorrect imports, at most twice per unexpected failure. Rerun the same check after each correction. Stop immediately if a decision is needed.

## Scope check

From the target Git root, resolve scripts/validate_scope.py relative to this document. Use a fresh private temporary file outside the worktree for each pass. Capture before edits and check after verification, including on early exit.

```text
python "<script>" snapshot "<baseline>"
python "<script>" check "<baseline>" --allow "<path>" --allow "<another-path>"
```

Repeat --allow only for exact repository-relative paths authorized for this phase. Inspect the actual diff and new files too, including changes within previously dirty files. Check ignored outputs separately. Report unexpected changes without reverting them or assuming authorship. If the tool is unavailable, record the limitation and compare before/after contents manually. Stop if scope cannot be established.

## Chat handoff

Start with `STATUS: <value>`. Use the first applicable outcome.

- `BLOCKED` for a decision, missing prerequisite, ambiguous target or scope issue.
- `VERIFICATION_FAILED` for an unexpected failure or unavailable required check.
- `PARTIAL` for interrupted work or pending parts in the requested scope.
- `TESTS_CREATED` for completed test work, including verified existing coverage, expected Red and explicit planned deferrals.
- `IMPLEMENTED` for completed production work with all required checks passing.

Reserve final acceptance for review. Keep the report concise.

- Identify the plan, part and phase. List completed and pending IDs, changed files, scope result and deviations.
- For each check give V ID, command, expected and observed result, exit code, passed/failed/skipped counts where applicable, artifacts and relevant sanitized diagnostics. Explicitly identify checks not run and why.
- For a blocker give expected vs observed behavior, location, attempts, required decision and restart point. Leave the next invocation to the user.
