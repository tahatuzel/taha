---
name: add-feature
description: Implement only the production changes in a specified make-it-specific feature plan or part. Run existing tests to verify the implementation. Leave test authoring to create-test.
---

# Add Feature

Use English for all user communication.

Implement the same plan and scope assessed by `test-review` after a `Feasible` verdict. Leave the final pre-commit assessment to `review`.

## Establish scope

- Work from the target repository root. Read applicable `AGENTS.md` files for project rules and test and build commands.
- Resolve the specified plan from supplied text, path, or an unambiguous ID or slug under `.taha/.ai/plans/`. For a whole work ID include all parts, respecting file ownership. For a named part stay within its scope. If the plan is missing or ambiguous, ask for the target before editing. Leave plan creation to `make-it-specific`. Read relevant decisions in `.taha/.ai/decisions.json`, including linked `decision_ids`.
- Use the goal, non-goals, test spec, and acceptance criteria to guide implementation. Resolve any material conflict between the request, plan, and ADRs with the user before making the affected change.

## Implement and verify

1. Leave test completeness and quality assessment to `test-review`. Do not search for missing tests or audit coverage. Never add or edit tests, test helpers, fixtures, snapshots, plans, or ADRs.
2. Follow the production steps in order. Change only what the plan requires, preserving unrelated work. After each step run its focused command, including cases unblocked by new entry points. Compare results with the expected transitions and preserve existing green behavior. Fix production defects without weakening checks.
3. Run all relevant tests and the project build from the CLI. Use the commands in `AGENTS.md` or project tooling. Computer use for desktop or browser control is disabled in this workflow. Inspect the results against the acceptance criteria. Report failing, unavailable, and blocked checks accurately.

## Report

Summarize the implemented steps, verification commands, observed results and execution blockers. If the change added or removed files, recommend running `learn` manually to refresh `.taha/.ai/repo_map.md`. Keep all related skills user-invoked in v1.
