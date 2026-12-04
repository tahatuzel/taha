---
name: add-feature
description: Implement and verify a new feature from a user request or a feature plan. Existing feature revisions, bug fixes, and requests for planning or tests alone have separate workflows.
---

# Add Feature

Use English for all user communication.

## Establish scope

- Work from the target repository root. Read applicable `AGENTS.md` files for project rules and test and build commands.
- Read the requested or clearly matching `.taha/.ai/plans/{id}-{slug}.md` and identify the part in scope when plans are split. Read applicable ADRs in `.taha/.ai/decisions.json`, including those linked by `decision_ids`. Use the vision and repository map when available and relevant. If context files are absent, use the user request and repository evidence.
- Use the goal, non-goals, test spec, and acceptance criteria to guide implementation. Resolve any material conflict between the request, plan, and ADRs with the user before making the affected change.

## Implement and verify

1. Find feature tests already present in the working tree, including tests the user prepared with `create-test`. Preserve their intended assertions and use them to guide implementation. Cover any missing plan scenarios or, without a plan, add basic coverage for the requested behavior using the project's test conventions.
2. Implement the feature through its normal entry points. Reuse project patterns and keep unrelated behavior and edits intact.
3. Run all relevant tests and the project build from the CLI. Use the commands in `AGENTS.md` or project tooling. Computer use for desktop or browser control is disabled in this workflow. Inspect the results against the acceptance criteria. Report failing, unavailable, and blocked checks accurately.
4. When the scoped work meets its acceptance criteria and verification succeeds, set the existing plan's `status` to `completed`. For a split plan, update only the completed part file. Update that file's `updated_at` when present. Keep incomplete or unverified work open. Without an existing plan, proceed without creating one.

## Report

Summarize the feature, verification commands and results, plan status when applicable, and unresolved gaps. If the change added or removed files, recommend running `learn` manually to refresh `.taha/.ai/repo_map.md`. Keep all related skills user-invoked in v1.
