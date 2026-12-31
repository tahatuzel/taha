---
name: plan-review
description: Review one saved app-part plan with `plan-review plan.md`. Use step IDs for focused checks. Assess readiness for test creation and implementation.
---

# Plan Review

Use English for all user communication. Review silently. The only permitted write is the private [review cache](../review-cycle.md). Do not edit the plan, implement changes, execute plan commands or run scripts other than the structural validator and review_state.py, or update project memory. Return only the verdict below.

Assess execution readiness for both `create-test` and `implement-plan` in separate sessions. The user manages phase transitions.

## Establish the evidence

1. Follow the [plan and step selection rules](../plan-scope.md). Determine [review mode](../review-cycle.md) first. Limit the following checklist to that scope.
2. Read applicable `AGENTS.md` files, `.taha/.ai/vision.md`, and `.taha/.ai/decisions.json` when present. Compare the plan with explicit project goals, exclusions, and constraints. Check both linked ADRs and other accepted decisions affecting the same areas. Follow `superseded_by` to the current rule. A historical choice alone cannot block a plan.
3. Inspect the current checkout, including relevant staged, unstaged, and untracked work. Use `git --no-optional-locks status --short` where available. Read the actual source, callers, contracts, schemas, configuration, dependencies, tests, fixtures, and runner commands needed to verify the plan's assumptions. Treat the repository map as a navigation aid.

## Review execution readiness

Read [verification specifications](../verification.md). Run `python .taha/scripts/validate_plan.py --require-tasks <plan>` for new plans (omit the flag for legacy files). For pasted text inspect the same constraints and report the missing saved file as unverified. Validate structure, T/S/V/AC links and safe commands. Check planned test_files against the proposed cases and assertion helpers. Require an assertion-specific Red prediction for changes and justified Green for preservation. Judge proposed checks by their design and available tooling. Test creation supplies actual files and results for ready cases.

- Simulate each task after just its prerequisites. Verify shared helpers, imports, callers and test selectors. Check that unordered tasks cannot interfere through file reads, writes, shared resources or implicit startup dependencies. Verify wiring ownership and final combined checks. Apply [test adequacy and repair](../plan-scope.md#test-adequacy-and-repair). Do not block on test refinements that fit a declared case.
- Trace each in-scope original outcome to criteria, planned tests or manual checks, implementation steps and verification. Check the reverse mapping for unauthorized scope. Flag contradictions and missing outcomes. Distinguish user requirements from technical choices. Never assume access to the planning conversation.

- For each outcome trace a concrete input through the proposed entry point to its result, error and side effects. Verify changed interfaces, callers and protected behavior against the checkout. Distinguish a missing behavioral decision from equivalent internal implementations.
- Walk the ordered edits and declared dependencies only. Check readiness, cycles, integration ownership and [deferred checks](../plan-scope.md#deferred-checks). Each step needs a runnable baseline after its prerequisites and before its edits. Multiple tests and edits may prove one outcome. Preserve sequential execution for legacy steps.
- Check that `create-test` can write the Test Spec before production changes and `implement-plan` can implement the steps without editing tests. Distinguish expected assertion failures from setup errors. For missing entry points accept a deliberate presence assertion at the owning step only if the test also checks the required behavior once available.
- Trace each acceptance criterion from concrete setup and action through the planned branches to expected assertions, errors, state changes, and side effects. Apply the [Test Spec design rules](../make-it-specific/SKILL.md#test-spec-detail) to the combined cases. Verify the stated violations would fail and a correct implementation would pass. Accept equivalent coverage. Allow existing green coverage and explicit manual checks where appropriate.
- Verify authorized paths, existing symbols, binding signatures and verification commands against project tooling. Each AC must name a V that proves it. Do not require exact imports, private helpers, matcher syntax or branch order unless a contract or check depends on them.
- Reject phrases like "handle appropriately", "use a suitable library", "add necessary validation" or "refactor if necessary" only when they leave behavior or a required interface unresolved. Identify the specific missing decision in the verdict.
- Reject only for a material blocker. Examples include a conflict with a binding decision or vision constraint, a stale assumption that breaks a step, contradictory assertions, or a missing choice that forces the implementer to invent behavior or redesign the solution. If essential evidence is unavailable, identify exactly what cannot be verified.
- Missing optional context, formatting issues, incidental coding choices, and preferred alternatives alone do not block execution. If every required outcome can be implemented and verified as written, accept.

## Verdict

Apply the [review consistency rules](../plan-scope.md#review-consistency). On failure summarize assessed and unverified IDs. A confirmed defect takes precedence over missing evidence elsewhere.

Start with exactly one status line. Use `STATUS: NOT_FEASIBLE` for confirmed material defects, `STATUS: BLOCKED` if missing evidence or an ambiguous target prevents a decision, or `STATUS: FEASIBLE` when the saved plan passes all required checks.

For a successful initial full graph review list dependency-free IDs and remaining edges after SCOPE. These describe scheduling, not observed completion.

After the status give `SCOPE: <filename> <selector>` for a selected task, or `SCOPE: <filename>` for the selected plan. On failure list each independent blocker once, with the affected plan, ID or path and consequence. Identify any unverified scope. Omit stylistic suggestions.

```text
STATUS: NOT_FEASIBLE
SCOPE: 001-export.md
- [S2/ADR-004] S2 adds a required parameter, breaking existing callers. Preserve the public signature.
```
