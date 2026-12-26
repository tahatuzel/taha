---
name: plan-review
description: Evaluate a make-it-specific plan against the project vision, architectural decisions and checkout before test writing and implementation. Use review for completed changes.
---

# Plan Review

Role: Strong model.

Use English for all user communication. Review silently and read-only. Do not edit the plan, implement changes, run project scripts, or update project memory. Return only the verdict below.

Assess the output of `make-it-specific` for readiness to start `create-test`. A negative verdict leaves the plan with `make-it-specific` for revision and another review.

## Establish the evidence

1. Use the supplied plan text, path, or unambiguous match under `.taha/.ai/plans/` by ID or slug. For a whole work ID, inspect all parts. For a requested part, check sibling contracts and prerequisites that affect it. If the target is missing or ambiguous, report that specific obstacle without guessing.
2. Read applicable `AGENTS.md` files, `.taha/.ai/vision.md`, and `.taha/.ai/decisions.json` when present. Compare the plan with explicit project goals, exclusions, and constraints. Check both linked ADRs and other accepted decisions affecting the same areas. Follow `superseded_by` to the current rule. A historical choice alone cannot block a plan.
3. Inspect the current checkout, including relevant staged, unstaged, and untracked work. Use `git --no-optional-locks status --short` where available. Read the actual source, callers, contracts, schemas, configuration, dependencies, tests, fixtures, and runner commands needed to verify the plan's assumptions. Treat the repository map as a navigation aid.

## Decide whether the plan can be followed

- Walk through each part using only its text and the checkout. Could a new agent implement and test it without the planning conversation or additional design decisions? Check that the plan spells out the binding contracts, data shapes, error behavior, and expected outcomes. Use the vision and ADRs to detect conflicts, never to silently fill gaps.
- Walk through the edits in order. Distinguish existing prerequisites from artifacts the plan creates. Check that each step has the inputs it needs, reaches the intended entry points, and preserves required compatibility. Verify declared dependencies are acyclic, complete and available before dependent work starts. Check that parallel parts can start concurrently, agree on interfaces and file ownership, and cover integration.
- Check that `create-test` can write the Test Spec before production changes and `implement-plan` can implement the steps without editing tests. Distinguish expected assertion failures from setup errors. For missing entry points verify the plan identifies the step and command to rerun blocked cases.
- Trace each acceptance criterion from concrete setup and action through the planned branches to expected assertions, errors, state changes, and side effects. Check that the proposed tests can detect the missing behavior and pass after the edits. Allow existing green coverage and explicit manual checks where appropriate.
- Simulate execution by a low-cost model with limited project knowledge. Verify exact paths and allowed edits, insertion points, helper signatures including return types, imports, installed tools, reuse boundaries, branch order, failure actions and exact assertions. Check every verification command, working directory, expected exit, Red/Green transitions, skips and artifacts against project tooling.
- Reject phrases like "handle appropriately", "use a suitable library", "add necessary validation" or "refactor if necessary" when they delegate a real choice. Identify the specific missing decision in the verdict.
- Reject only for a material blocker. Examples include a conflict with a binding decision or vision constraint, a stale assumption that breaks a step, contradictory assertions, or a missing choice that forces the implementer to invent behavior or redesign the solution. If essential evidence is unavailable, identify exactly what cannot be verified.
- Missing optional context, formatting issues, incidental coding choices, and preferred alternatives alone do not block execution. If every required outcome can be implemented and verified as written, accept.

## Return exactly one line

On success, return exactly `Feasible`.

Otherwise return `Not feasible because "<specific blocker>"`. Replace the placeholder with a concise English explanation of the decisive blocker and its consequence. Name the conflicting step, symbol, file, or ADR ID when available. For example:

Not feasible because "S2 permanently deletes the record, but ADR-004 requires it to remain recoverable."

Do not add headings, Markdown, progress messages, suggestions, questions, or a separate report.
