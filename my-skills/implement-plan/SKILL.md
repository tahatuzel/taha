---
name: implement-plan
description: Apply only the production steps of a reviewed plan or part after a Feasible test-review verdict. Use for new features, intentional updates, and planned refactoring. Run existing tests to verify the implementation. Leave test authoring to create-test.
---

# Implement Plan

Role: Low-cost model. Read and follow the mandatory [execution rules](../execution.md) before editing and use their chat handoff format.

Use English for all user communication.

Implement the same plan and scope assessed by `test-review` after a `Feasible` verdict. Leave the final pre-commit assessment to `review`.

## Establish scope

- Work from the target repository root. Read applicable `AGENTS.md` files for project rules and test and build commands.
- Resolve the specified plan from supplied text, path, or an unambiguous ID or slug under `.taha/.ai/plans/`. For a whole work ID include only parts ready for this phase and report pending dependencies. For a named part stay within its scope. If the plan is missing or ambiguous, ask for the target before editing. Leave plan creation to `make-it-specific`. Read relevant decisions in `.taha/.ai/decisions.json`, including linked `decision_ids`.
- Use the goal, non-goals, test spec, and acceptance criteria to guide implementation. Report any material conflict as BLOCKED.

## Implement and verify

1. Leave test completeness and quality assessment to `test-review`. Do not search for missing tests or audit coverage. Never add or edit tests, test helpers, fixtures, snapshots, plans, or ADRs.
2. Follow the production steps in order. Change only what the plan requires, preserving unrelated work. After each step run its focused command, including cases unblocked by new entry points. Compare results with the expected transitions and preserve existing green behavior. Apply only the permitted mechanical corrections.
3. Run all relevant tests and the project build from the CLI. Run the planned V checks and required project commands. Computer use for desktop or browser control is disabled in this workflow. Inspect the results against the acceptance criteria. Report failing, unavailable, and blocked checks accurately.

## Report

Summarize the implemented steps, verification commands, observed results and execution blockers. If the change added or removed files, recommend running `$learn map-only` manually to refresh `.taha/.ai/repo_map.md`. Keep all related skills user-invoked in v1.
