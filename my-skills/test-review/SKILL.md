---
name: test-review
description: Use `test-review plan.md` to assess the tests for one app-part plan before implementation. Select one task by step ID for multi-task plans.
---

# Test Review

Review in English. Preserve source, tests, project records, Git index and refs. Do not invoke other skills or fix defects. Return only the verdict below. The only review metadata write allowed is the private [review cache](../review-cycle.md).

Reconcile the selected plan's Test Spec with its actual tests. Assess test quality for this app part. Implementation verifies the step baseline separately. Assess the selected tests independently using the current checkout. No previous report or approval is required.

## Establish the evidence

1. Follow the [plan and step selection rules](../plan-scope.md). Determine [review mode](../review-cycle.md) first. Limit the following checklist to that scope.
2. Read applicable `AGENTS.md`, the original request as required by the shared rules, the recorded requirements, acceptance criteria and relevant public contracts and ADRs. Derive expected behavior before comparing the Test Spec and implementation steps. Flag contradictions.
3. Inspect actual tests, fixtures, entry points, runner configuration and relevant staged, unstaged and untracked changes. Distinguish unrelated user work from changes to the behavior under test.
4. Apply the [deferred check rules](../plan-scope.md#deferred-checks). Inspect command side effects. Run only safe focused checks for the selected cases. Allow disposable test caches. Redirect other outputs or use an isolated copy of the current snapshot when necessary. Never run destructive setup or change protected files. If execution is unsafe or unavailable, use supplied evidence only when it matches the current snapshot and cases. Report missing essential evidence as BLOCKED.
5. Check selected case names, counts, skips, exit status and actual failure causes. For explicitly requested post-implementation reviews expect Green. Check the [verification specifications](../verification.md) against observed results, including isolation and reset between runs.

## Assess test quality

- Check actual assertions against selected outcomes, including gaps in the Test Spec. Respect other tasks' explicit ownership. Use the agreed public boundaries. Do not turn a new example into a requirement when representative coverage proves the same obligation. Map each required automated case to its criterion and actual test. Accept equivalent existing coverage. Separate manual checks and build commands from automated test cases.
- Verify discovery and deterministic setup. Use the saved Test Spec as the design reference. Compare each planned violation and assertion with the combined coverage, accepting equivalent tests. For older plans derive missing examples from the required outcomes. Block a coverage gap only if it could let a specific required outcome fail undetected. Cite the requirement and counterexample. Do not modify code to perform this check.
- Accept intended Red failures for missing behavior and Green results for preserved behavior. Accept a planned presence assertion as Red when the test also checks the required behavior once the entry point exists. Presence alone cannot prove behavior. Setup and discovery errors do not establish Red. Never infer an observed result from static inspection.
- Reject material gaps such as a missing case, an incorrect expectation, a broken fixture or a test that cannot pass after correct implementation. Ignore stylistic preferences. If essential evidence is unavailable, identify what cannot be verified.

## Verdict

Apply the [review consistency rules](../plan-scope.md#review-consistency). On failure summarize assessed and unverified IDs. A confirmed defect takes precedence over missing evidence elsewhere.

Start with exactly one status line. Use `STATUS: NOT_FEASIBLE` for confirmed material defects, `STATUS: BLOCKED` if missing evidence or an ambiguous target prevents a decision, or `STATUS: FEASIBLE` when coverage is sound and all checks due now are satisfied. A documented deferral alone does not block review.

After the status give `SCOPE: <filename> <selector>` for a selected task, or `SCOPE: <filename>` for the selected plan. For each confirmed defect use one category and name the file, IDs, evidence and impact.

Apply [test adequacy and repair](../plan-scope.md#test-adequacy-and-repair). Use TEST_DEFECT for coverage that can be repaired within an existing case. Reserve PLAN_DEFECT for necessary plan changes. Name the smallest affected scope and check to repeat.

Report a shared cause once. Keep missing evidence separate from defects. Append any `DEFERRED: <file T/V> - <dependency> - due before <file step>` lines even on success. Omit stylistic suggestions.

```text
STATUS: NOT_FEASIBLE
SCOPE: 001-export.md
- TEST_DEFECT | 001-export.md AC2/T2 | The plan requires zero writes. T2 only checks the exception. Writing before raising would pass. Verify the writer received no calls.
```
