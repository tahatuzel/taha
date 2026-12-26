---
name: test-review
description: Assess whether tests prepared by create-test cover a make-it-specific plan and are ready for implement-plan. Use for a read-only test feasibility verdict before implementation. Use review for the final combined change.
---

# Test Review

Role: Strong model.

Review silently and read-only. Do not edit files, run project scripts, or invoke other skills. Return only the English verdict below.

A `Feasible` verdict means the tests are ready for `implement-plan`. Test defects belong to `create-test` for correction and another review. Keep these next steps out of the verdict.

## Establish the evidence

1. Resolve the supplied plan text, path, or unambiguous ID or slug under `.taha/.ai/plans/`. Review all parts for a whole work ID or only the selected part and its relevant integration contracts. Treat a missing or ambiguous target as a blocker.
2. Read applicable `AGENTS.md` files, the Test Spec, Acceptance Criteria and implementation steps. Inspect the actual tests, fixtures, entry points and runner configuration, including staged, unstaged and untracked files. Check relevant active ADRs. Compare the create-test report with the actual diff and verify evidence for each Red cause, preserved Green, skip and planned deferral. Reject missing essential evidence or unauthorized production edits.

## Decide whether implementation can proceed

- Map each required automated case to its criterion and actual test. Accept equivalent existing coverage. Separate manual checks and build commands from automated test cases.
- Verify discovery, deterministic setup, inputs, actions, assertions and side effects against the plan. Check whether incorrect behavior could pass through weak assertions, skipped cases or mocks that replace the behavior under test.
- Accept intended Red failures for missing behavior and Green results for preserved behavior. A planned missing entry point may block execution until its specified step and rerun. Setup and discovery errors do not establish Red. Never infer an observed result from static inspection.
- Reject material gaps such as a missing case, an incorrect expectation, a broken fixture or a test that cannot pass after correct implementation. Ignore stylistic preferences. If essential evidence is unavailable, identify what cannot be verified.

## Return exactly one line

On success, return exactly `Feasible`.

Otherwise return `Not feasible because "<specific blocker>"`. Replace the placeholder with the decisive blocker and its consequence. Cite the test ID, criterion ID or file when available.

Example failure verdict

Not feasible because "T2 checks the exception but omits AC2's requirement that the writer receive no calls."

Do not add headings, Markdown, progress messages, suggestions, questions, or a separate report.
