---
name: review
description: Use `review plan.md` with an optional step ID such as `S2` or `all` for a saved plan. Perform the final pre-commit review of completed tests and implementation together against the feature plan, or inspect a working tree or branch for regressions, quality and security. Use plan-review for plans alone.
---

# Review

Assess the requested change independently, including integration across plan parts. Use English and command-line tools. Preserve source files, user changes, the Git index and refs, and `.taha/.ai/` files. Do not stage or commit. Leave fixes and follow-up invocations to the user.

## Establish the review scope

Follow the [plan and step selection rules](../plan-scope.md). For a named plan determine [review mode](../review-cycle.md) before the checklist. Limit analysis to that scope. Only the private review cache may be written as review metadata. For a named plan, inspect the associated tests and production changes. Separate unrelated work. For step reviews label the verdict with the step, limit checks to its obligations and mandatory project gates, and list pending integration checks. Apply [test adequacy and repair](../plan-scope.md#test-adequacy-and-repair) to the selected scope. Without a plan target retain worktree and branch review modes.

- Read `git --no-optional-locks status --short`. For a worktree review, inspect both `git diff` and `git diff --cached`. Read relevant untracked additions separately since neither diff includes them.
- For a branch review, resolve the requested base and head. Use the merge-base diff (`git diff <base>...<head>`) when reviewing changes introduced by the branch. Identify the refs and whether local changes fall within the request.
- Read applicable global and local `AGENTS.md` instructions, including nested rules for changed paths. Use the user request and the relevant plan in `.taha/.ai/plans/` to identify expected behavior, acceptance criteria, and non-goals. Check the change against the relevant goals and boundaries in `.taha/.ai/vision.md`. Read relevant decisions from `.taha/.ai/decisions.json` when available. If project memory is absent, continue with the request and repository evidence.

## Assess the change

- For planned work, trace each original outcome through the plan, actual test assertions or manual evidence, and production behavior. Flag omissions even if the three agree. Inspect both the tests from `create-test` and the implementation from `implement-plan`, including relevant files already committed before the current diff. For each selected part, trace criterion IDs to Test Spec cases, actual assertions and production steps. Check that the tests would catch missing or incorrect behavior. Flag missing cases, weakened expectations, skipped tests and mocks that bypass the behavior. Distinguish manual criteria from missing automated coverage.
- Trace changed behavior through its entry points and affected callers. Check that the outcome matches the request and acceptance criteria, and flag material scope expansion or a conflict with applicable instructions or architectural decisions.
- Inspect edge cases, error handling, regression exposure, dead code, and tests that may pass without exercising the change. Review security defensively through code and dependency evidence. Check for exposed credentials and weakened controls. Describe the affected code and mitigation without repeating secret values or providing exploitation steps.
- Verify changed paths, symbols and imports against source. Expected map drift from pending changes is handled by `$commit` and does not affect the verdict.

## Run project checks

Use the current checkout as evidence. Prior reports are optional. Independently run critical and planned focused checks, using the [verification protocol](../verification.md) in `current` mode for automated V checks. Confirm selected cases, counts, skips, exit codes and artifacts. On every whole-plan acceptance pass, including repair, verify all task results coexist in this checkout. Run every automated V in current mode, all manual and integration checks, full suites, regression, type, build and security checks required by the project or plan. Confirm wiring across task boundaries and compare combined behavior with the original request. A task verdict cannot certify integration. Within this review run identical checks once per unchanged snapshot. Perform static security review and report gaps if no audit is available. Keep computer and browser control out of this workflow.

Inspect command side effects before running checks. When the current checkout contains the snapshot under review, run standard checks there. Expected ignored build output and test caches are allowed. Preserve tracked files and existing user files, the Git index and refs, and `.taha/.ai/`.

If a check could modify protected files or write outside the checkout, redirect its outputs or use an isolated copy with disposable outputs. Use an isolated checkout of the reviewed snapshot when the current checkout differs. If you cannot run a check safely against the reviewed snapshot, report the limitation and continue with available evidence.

## Report findings

Apply the [review consistency rules](../plan-scope.md#review-consistency) before assigning severity and status.

Start with `STATUS: BLOCKED` for material defects, `STATUS: UNVERIFIED` for missing required evidence without a confirmed defect, or `STATUS: READY` only when all applicable criteria and required checks are verified. Report requirement coverage, correctness, quality and verification gaps separately. For each blocker identify the corrective edit or decision and check to repeat.

List findings grouped by `Critical`, `Warning`, and `Note`, with the most consequential first. Use `Critical` for a release-blocking outcome, serious security exposure, or data loss. Use `Warning` for a material defect, regression, or unmet requirement. Use `Note` for a lower-impact observation. Give each finding a file and line when available, the relevant requirement or observed behavior, and the resulting impact. Separate check results and evidence gaps from defects. List the commands actually run and their outcomes. If no actionable issues are found, state that and identify any checks that remain unverified. For READY task reviews identify newly eligible successors subject to integration, or suggest whole-plan review once combined. Suggest `$commit` only for a READY complete change without invoking it.
