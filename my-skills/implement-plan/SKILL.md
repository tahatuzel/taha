---
name: implement-plan
description: Use `implement-plan <filename>.md` for a saved plan. Apply only the production steps of a user-selected plan or part. Use for new features, intentional updates, and planned refactoring. Run existing tests to verify the implementation. Leave test authoring to create-test.
---

# Implement Plan

Read and follow the mandatory [execution rules](../execution.md) before editing and use their chat handoff format.

Use English for all user communication.

Implement only the selected part or plan. Leave the final pre-commit assessment to `review`.

## Establish scope

- Work from the target repository root. Read applicable `AGENTS.md` files for project rules and test and build commands.
- Follow the [plan and step selection rules](../plan-scope.md). Read the selected scope and relevant active ADR constraints.
- Use the goal, non-goals, test spec, and acceptance criteria to guide implementation. Report any material conflict as BLOCKED.

## Implement and verify

1. Leave test completeness and quality assessment to `test-review`. Do not search for missing tests or audit coverage. Never add or edit tests, test helpers, fixtures, snapshots, plans, or ADRs.
2. Follow the production steps in order. Change only what the plan requires, preserving unrelated work. After each step run its focused command, including cases unblocked by new entry points. Compare results with the expected transitions and preserve existing green behavior. Apply only the permitted mechanical corrections.
3. Run the V checks due at the selected step or part and mandatory project checks from the CLI. Run integration checks, the relevant regression suite and build at the integration point defined by the plan or at whole-plan completion if unspecified. Do not duplicate identical checks on unchanged inputs within this pass. Computer use for desktop or browser control is disabled in this workflow. Inspect the results against the acceptance criteria. Report failing, unavailable, and blocked checks accurately.

## Report

Summarize the implemented steps, verification commands, observed results and execution blockers. If the change affected paths, symbols or imports, recommend running `$learn map-only` manually to refresh `.taha/.ai/repo_map.md`. Keep all related skills user-invoked in v1.
