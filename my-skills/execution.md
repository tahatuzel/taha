# Execution rules for create-test and implement-plan

Require Feasible from the preceding review for the same plan revision and part. Check declared prerequisites and the current checkout before editing. For sequential parts finish the full cycle for each before starting its dependent. Stop for missing approval, stale evidence, changed signatures, missing helpers, contractual conflicts, an unplanned file, a regression requiring diagnosis or any new decision. Send the evidence to the strong planner for make-it-specific amendment. Resume only from a confirmed restart point after affected reviews.

Use only named files, symbols, helpers and prescribed operations. Allow scoped project formatting and planned verification. Never design a helper, substitute an algorithm, add dependencies, change contracts independently, edit project memory, expand scope, invent requirements or reinterpret behavior to pass checks. Preserve all unrelated work. Correct only your own mechanical errors such as syntax or incorrect imports, at most twice per unexpected failure. Rerun the same check after each correction. Stop immediately if a decision is needed.

## Scope check

From the target Git root, resolve scripts/validate_scope.py relative to this document. Use a fresh private temporary file outside the worktree for each pass. Capture before edits and check after verification, including on early exit.

```text
python "<script>" snapshot "<baseline>"
python "<script>" check "<baseline>" --allow "<path>" --allow "<another-path>"
```

Repeat --allow only for exact repository-relative paths authorized for this phase. Inspect the actual diff and new files too, including changes within previously dirty files. Check ignored outputs separately. Report unexpected changes without reverting them or assuming authorship. If the tool is unavailable, record the limitation and compare before/after contents manually. Stop if scope cannot be established.

## Chat handoff

Return one status for this pass. BLOCKED takes priority for a decision or scope issue. VERIFICATION_FAILED means a required check failed unexpectedly or could not run. PARTIAL means interrupted with work remaining. IMPLEMENTED means all assigned edits and expected observations for this phase are accounted for, including planned Red or deferred cases. Reserve final acceptance for review.

- Identify plan path, revision, part, phase and current step. List completed, unfinished and untouched work by ID, changed files, scope result and deviations.
- For each check give V ID, command, expected and observed result, exit code, passed/failed/skipped counts where applicable, artifacts and relevant sanitized diagnostics. Explicitly identify checks not run and why.
- For a blocker give expected vs observed behavior, location, attempts, required decision and restart point. Leave the next invocation to the user.
