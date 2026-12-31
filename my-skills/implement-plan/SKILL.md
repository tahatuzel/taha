---
name: implement-plan
description: Use `implement-plan plan.md` with an optional step ID such as `S2` or `all` for a saved plan. Apply only the production steps of a user-selected plan or part. Use for new features, intentional updates, and planned refactoring. Run existing tests to verify the implementation. Leave test authoring to create-test.
---

# Implement Plan

Read and follow the mandatory [execution rules](../execution.md) before editing and use their chat handoff format.

Use English for all user communication.

Implement only the selected part or plan. Leave the final pre-commit assessment to `review`.

## Establish scope

- Work from the target repository root. Read applicable `AGENTS.md` files for project rules and test and build commands.
- Follow the [plan and step selection rules](../plan-scope.md). Read the selected scope and relevant active ADR constraints.
- Use the goal, non-goals, test spec, and acceptance criteria to guide implementation. Report any material conflict as BLOCKED.
- If the selected slice already has production edits or the user is resuming work, follow [interrupted-step recovery](../verification.md#recover-an-interrupted-step) before making any change. Never repeat completed edits or reset the checkout to manufacture Red.

## Implement and verify

Within the planned scope, give independent flows their own focused files under the relevant feature directory. Keep orchestration small and pass inputs and results explicitly so flows can change without reaching into each other's internals or sharing mutable state.

Reuse existing modules first. Extract repeated logic when callers share the same rule and would change together. Keep closely related steps together and avoid pass-through wrappers, speculative interfaces and one file per function.

1. Leave test completeness and quality assessment to `test-review`. Apply the [work-wide test prerequisite](../plan-scope.md#all-tests-before-production) before editing. Check every part for the planned cases, shared helpers and fixtures, including deferred integration tests. Stop before production if any are missing. Leave coverage analysis to test review. Never add or edit tests, test helpers, fixtures, snapshots, plans, or ADRs.
2. Apply the [verification protocol](../verification.md) separately for each selected S in order, including under `all`. Before any production edit for that slice, run the step-level `before --state` gate for all linked automated checks. Require the intended failing assertion for each changed behavior and Green for preserved behavior. Only behavior-preserving work may have no Red. Stop before editing on an unexpected pass, missing test, setup failure or mismatch. Never reuse another phase's baseline.
3. Make only the planned edits for this slice. Run the step-level `after --state` gate with the same baseline. Retry failed Green after permitted corrections. After a successful transition rerun every affected V with `current` after further refactoring. Require the runner's transition confirmation for each step before reporting IMPLEMENTED. Report both observations per V. Apply only the permitted mechanical corrections.
4. Run the remaining V checks due at the selected step or part and mandatory project checks from the CLI. Run integration checks, the relevant regression suite and build at the integration point defined by the plan or at whole-plan completion if unspecified. Do not duplicate identical checks on unchanged inputs within this pass. Computer use for desktop or browser control is disabled in this workflow. Inspect the results against the acceptance criteria. Report failing, unavailable, and blocked checks accurately. Under `all`, start the next S only after every check due for the current S passes. For a single S, stop there.

## Report

Summarize the implemented steps, verification commands, observed results and execution blockers. After successful verification, suggest `$review` for the same plan and scope. Leave invocation to the user.
