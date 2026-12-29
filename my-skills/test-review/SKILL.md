---
name: test-review
description: Use `test-review plan.md` with `work` for all tests across the work ID, or a step ID or `all` for focused work. Assess whether tests prepared by create-test cover a make-it-specific plan and are ready for implement-plan. Verify focused cases before implementation without editing code. Use review for the final combined change.
---

# Test Review

Review in English. Preserve source, tests, project records, Git index and refs. Do not invoke other skills or fix defects. Return only the verdict below.

In `work` mode reconcile every part?s Test Spec with collected cases and report readiness only if all parts pass review. Assess the selected tests independently using the current checkout. No previous report or approval is required.

## Establish the evidence

1. Follow the [plan and step selection rules](../plan-scope.md).
2. Read applicable `AGENTS.md`, the original request as required by the shared rules, the recorded requirements, acceptance criteria and relevant public contracts and ADRs. Derive expected behavior before comparing the Test Spec and implementation steps. Flag contradictions.
3. Inspect actual tests, fixtures, entry points, runner configuration and relevant staged, unstaged and untracked changes. Distinguish unrelated user work from changes to the behavior under test.
4. Inspect command side effects. Run only safe focused checks for the selected cases. Allow disposable test caches. Redirect other outputs or use an isolated copy of the current snapshot when necessary. Never run destructive setup or change protected files. If execution is unsafe or unavailable, use supplied evidence only when it matches the current snapshot and cases. Report missing essential evidence as BLOCKED.
5. Check selected case names, counts, skips, exit status and actual failure causes. For explicitly requested post-implementation reviews expect Green. Check the [verification specifications](../verification.md) against observed results, including isolation and reset between runs.

## Decide whether implementation can proceed

- Check actual assertions against original outcomes, including gaps in the Test Spec. Map each required automated case to its criterion and actual test. Accept equivalent existing coverage. Separate manual checks and build commands from automated test cases.
- Verify discovery, deterministic setup, inputs, actions, assertions and side effects. For each critical behavior consider a plausible incorrect implementation, such as returning a constant or writing before validation. Flag tests that would accept it. Do not modify code to perform this check.
- Accept intended Red failures for missing behavior and Green results for preserved behavior. Block if a missing entry point prevents the intended assertion. Setup and discovery errors do not establish Red. Never infer an observed result from static inspection.
- Reject material gaps such as a missing case, an incorrect expectation, a broken fixture or a test that cannot pass after correct implementation. Ignore stylistic preferences. If essential evidence is unavailable, identify what cannot be verified.

## Verdict

Start with exactly one status line. Use `STATUS: NOT_FEASIBLE` for confirmed material defects, `STATUS: BLOCKED` if missing evidence or an ambiguous target prevents a decision, or `STATUS: FEASIBLE` when all required checks are satisfied.

On success return only the status, plus `SCOPE: <step>` on the next line for a step-specific review. Otherwise list each independent blocker once, with the affected part, ID or path and consequence. Identify any unverified scope. Omit stylistic suggestions.

```text
STATUS: NOT_FEASIBLE
- T2 omits the assertion that AC2 requires zero writes.
```
