---
name: review
description: Perform the final pre-commit review of completed tests and implementation together against the feature plan, or inspect a working tree or branch for regressions, quality and security. Use plan-review for plans alone.
---

# Review

Role: Strong model.

After `implement-plan`, assess the whole proposed change, including integration across plan parts. A previous `Feasible` verdict does not establish that the finished implementation works. Do not stage or commit. Review independently and use English for all user communication. v1 runs on user request. Preserve source files, user changes, the Git index and refs, and `.taha/.ai/` files. Use command-line tools. Leave fixes and any follow-up skill invocations to the user.

## Establish the review scope

- Read `git --no-optional-locks status --short`. For a worktree review, inspect both `git diff` and `git diff --cached`. Read relevant untracked additions separately since neither diff includes them.
- For a branch review, resolve the requested base and head. Use the merge-base diff (`git diff <base>...<head>`) when reviewing changes introduced by the branch. Identify the refs and whether local changes fall within the request.
- Read applicable global and local `AGENTS.md` instructions, including nested rules for changed paths. Use the user request and the relevant plan in `.taha/.ai/plans/` to identify expected behavior, acceptance criteria, and non-goals. Check the change against the relevant goals and boundaries in `.taha/.ai/vision.md`. Read relevant decisions from `.taha/.ai/decisions.json` when available. If project memory is absent, continue with the request and repository evidence.

## Assess the change

- For planned work, inspect both the tests from `create-test` and the implementation from `implement-plan`, including relevant files already committed before the current diff. For each selected part, trace criterion IDs to Test Spec cases, actual assertions and production steps. Check that the tests would catch missing or incorrect behavior. Flag missing cases, weakened expectations, skipped tests and mocks that bypass the behavior. Distinguish manual criteria from missing automated coverage.
- Trace changed behavior through its entry points and affected callers. Check that the outcome matches the request and acceptance criteria, and flag material scope expansion or a conflict with applicable instructions or architectural decisions.
- Inspect edge cases, error handling, regression exposure, dead code, and tests that may pass without exercising the change. Review security defensively through code and dependency evidence. Check for exposed credentials and weakened controls. Describe the affected code and mitigation without repeating secret values or providing exploitation steps.
- If the diff adds or removes files, compare the affected paths with `.taha/.ai/repo_map.md` when present. Report any missing or stale coverage and suggest that the user run `$learn map-only` manually when a refresh is needed.

## Run project checks

Treat execution reports as supporting evidence. Compare commands, exit codes, counts, skips, artifacts and scope with the checkout. Independently rerun critical checks and resolve evidence gaps. Run the plan's focused checks, including cases previously blocked by missing entry points. Compare actual results with expected outcomes. Use the commands defined in the local `AGENTS.md` for tests and regression checks, type checking, build, and the project-specific security or dependency audit. Perform static security review and report the gap if an audit command is absent or unavailable. Keep computer and browser control out of this workflow.

Inspect command side effects before running checks. When the current checkout contains the snapshot under review, run standard checks there. Expected ignored build output and test caches are allowed. Preserve tracked files and existing user files, the Git index and refs, and `.taha/.ai/`.

If a check could modify protected files or write outside the checkout, redirect its outputs or use an isolated copy with disposable outputs. Use an isolated checkout of the reviewed snapshot when the current checkout differs. If you cannot run a check safely against the reviewed snapshot, report the limitation and continue with available evidence.

## Report findings

Lead with READY only when all applicable criteria and required checks are verified and no material issues remain. Otherwise lead with BLOCKED. For each blocker identify the exact corrective edit or decision needed and the check to repeat. Route new decisions to make-it-specific and prescribed corrections to the corresponding execution phase with fresh review.

List findings grouped by `Critical`, `Warning`, and `Note`, with the most consequential first. Use `Critical` for a release-blocking outcome, serious security exposure, or data loss. Use `Warning` for a material defect, regression, or unmet requirement. Use `Note` for a lower-impact observation. Give each finding a file and line when available, the relevant requirement or observed behavior, and the resulting impact. Separate check results and evidence gaps from defects. List the commands actually run and their outcomes. If no actionable issues are found, state that and identify any checks that remain unverified.
