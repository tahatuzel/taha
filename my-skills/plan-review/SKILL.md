---
name: plan-review
description: Review all parts of a saved plan together with `plan-review plan.md` or `plan-review plan.md work`. Reserve step IDs and `all` for focused repair checks. Assess readiness for test creation and implementation.
---

# Plan Review

Use English for all user communication. Review silently and read-only. Do not edit the plan, implement changes, run project scripts, or update project memory. Return only the verdict below.

Assess execution readiness for both `create-test` and `implement-plan` in separate sessions. The user manages phase transitions.

## Establish the evidence

1. Follow the [plan and step selection rules](../plan-scope.md).
2. Read applicable `AGENTS.md` files, `.taha/.ai/vision.md`, and `.taha/.ai/decisions.json` when present. Compare the plan with explicit project goals, exclusions, and constraints. Check both linked ADRs and other accepted decisions affecting the same areas. Follow `superseded_by` to the current rule. A historical choice alone cannot block a plan.
3. Inspect the current checkout, including relevant staged, unstaged, and untracked work. Use `git --no-optional-locks status --short` where available. Read the actual source, callers, contracts, schemas, configuration, dependencies, tests, fixtures, and runner commands needed to verify the plan's assumptions. Treat the repository map as a navigation aid.

## Review execution readiness

Read [verification specifications](../verification.md). Run `python .taha/scripts/validate_plan.py --single-mission <plan>` (omit the flag for established multi-step plans) from the target Git root for each saved part without executing plan commands. For pasted text inspect the same constraints. Check every slice independently exercises observable behavior, every changed case has assertion-specific Red, and every preserved case has a justified Green baseline. Verify test_files covers the actual test and its assertion helpers, and the declared transition matches the original requirement. Reject unsafe commands, uncontrolled fixtures, false positives and mismatched S/T/V/AC links.

- Simulate one initial test batch across the complete work. Verify shared test helpers can be written first and every planned test including integration can be authored before production. Check for conflicting fixture definitions, incompatible signatures and pending imports that break ready cases. Only execution may wait for declared production prerequisites.
- Trace each original outcome to criteria, planned tests or manual checks, implementation steps and verification. Check the reverse mapping for unauthorized scope. Flag contradictions and missing outcomes. Distinguish user requirements from technical choices. Never assume access to the planning conversation.

- Walk through each part using only its text and the checkout. Could a new agent implement and test it without the planning conversation or additional design decisions? Check that the plan spells out the binding contracts, data shapes, error behavior, and expected outcomes. Use the vision and ADRs to detect conflicts, never to silently fill gaps.
- Walk through the edits in order. Distinguish existing prerequisites from artifacts the plan creates. Check that each step has the inputs it needs, reaches the intended entry points, and preserves required compatibility. Verify declared dependencies are acyclic, complete and available before dependent work starts. Check that parallel parts have compatible contracts, disjoint writes and isolated test state. Require an owner for integration after prerequisites pass. Verify all tests can be written and reviewed up front. Apply the [deferred check rules](../plan-scope.md#deferred-checks). Require a runnable baseline after prerequisites and before each owning step. Reject new files that bundle separately deliverable outcomes under S1. Multiple tests and edits may prove one outcome. Check sibling prerequisites by filename for cycles and missing readiness checks. For legacy plans require sequential steps. Reject focused checks that depend on future edits.
- Check that `create-test` can write the Test Spec before production changes and `implement-plan` can implement the steps without editing tests. Distinguish expected assertion failures from setup errors. For missing entry points accept a deliberate presence assertion at the owning step only if the test also checks the required behavior once available.
- Trace each acceptance criterion from concrete setup and action through the planned branches to expected assertions, errors, state changes, and side effects. Apply the [Test Spec design rules](../make-it-specific/SKILL.md#test-spec-detail) to the combined cases. Verify the stated violations would fail and a correct implementation would pass. Accept equivalent coverage. Allow existing green coverage and explicit manual checks where appropriate.
- Simulate each phase from a clean conversation. Verify paths, edit boundaries, insertion points, helper signatures, imports, tools, branch order, failure actions and assertions. Check each verification command, working directory, expected exit, Red/Green transitions, skips and artifacts against project tooling. Ensure each AC names a V check that actually proves its outcome. Allow routine local choices such as variable names and formatting.
- Reject phrases like "handle appropriately", "use a suitable library", "add necessary validation" or "refactor if necessary" when they delegate a real choice. Identify the specific missing decision in the verdict.
- Reject only for a material blocker. Examples include a conflict with a binding decision or vision constraint, a stale assumption that breaks a step, contradictory assertions, or a missing choice that forces the implementer to invent behavior or redesign the solution. If essential evidence is unavailable, identify exactly what cannot be verified.
- Missing optional context, formatting issues, incidental coding choices, and preferred alternatives alone do not block execution. If every required outcome can be implemented and verified as written, accept.

## Verdict

Apply the [review consistency rules](../plan-scope.md#review-consistency). On failure summarize assessed and unverified IDs. A confirmed defect takes precedence over missing evidence elsewhere.

Start with exactly one status line. Use `STATUS: NOT_FEASIBLE` for confirmed material defects, `STATUS: BLOCKED` if missing evidence or an ambiguous target prevents a decision, or `STATUS: FEASIBLE` when all required checks are satisfied.

After the status give `SCOPE: work` or `SCOPE: <filename> <selector>` for a repair. On failure list each independent blocker once, with the affected part, ID or path and consequence. Identify any unverified scope. Omit stylistic suggestions.

```text
STATUS: NOT_FEASIBLE
SCOPE: work
- [S2/ADR-004] S2 adds a required parameter, breaking existing callers. Preserve the public signature.
```
