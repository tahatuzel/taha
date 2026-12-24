---
name: create-test
description: Write and validate automated tests for a specified make-it-specific plan or part using its Test Spec and Acceptance Criteria. Use for test-only work before implementation or to close coverage gaps afterward.
---

# Create Tests

Use English for all user communication.

Work from the plan reviewed by `plan-review`. Write and run its tests before production changes. Leave independent assessment of the resulting tests to `test-review` and subsequent implementation to `add-feature`. Limit edits to relevant tests and their fixtures or helpers. Keep production code, project plans, and decision records unchanged. Leave any next skill invocation to the user.

## Derive the cases

1. Resolve the specified plan from supplied text, path, or an unambiguous ID or slug under `.taha/.ai/plans/`. For a whole work ID include all parts, respecting file ownership. For a named part stay within its scope. If the plan is missing or ambiguous, ask for the target before editing. Leave plan creation to `make-it-specific`. Read the Test Spec, Acceptance Criteria, implementation steps and applicable ADRs linked by `decision_ids`.
2. Read the applicable project `AGENTS.md` for the test framework, placement, and commands. Use nearby tests and existing runner configuration to resolve unspecified conventions. Use existing fixtures and helpers when they support the cases.
3. Translate the expected behavior into inputs, conditions, and observable outcomes before examining any implementation. Base expectations on the specification and user request. Consult public signatures or contracts only as needed to call the supported entry point. Ask about conflicts or omissions that materially change an expected result.
4. Map each test ID to its criterion IDs, path, suite and test name. Add or extend the specified cases and reuse existing coverage where it already satisfies the contract. Follow the planned setup, actions, assertions and cleanup. Track direct checks and manual criteria separately. Derive expected values independently of the code under test. Verify behavior through the relevant interface and keep fixtures deterministic. Tests must distinguish correct behavior from plausible incorrect behavior; avoid assertions that only confirm code ran or mirror the implementation.

## Verify the appropriate mode

Use the plan's working directory, prerequisites and focused commands for each selected part. Run any additional checks the selected plan or project rules require for this pass. Use the command line for tests and build checks. Do not use interactive computer or browser control.

- **Test-first (Red).** Confirm that each case for pending behavior fails because that behavior is missing. Inspect the test output. Repair test setup or discovery errors that are within scope and rerun. If an absent entry point prevents execution, report it as a blocker to observing the intended failure. If a test passes unexpectedly, check whether it exercised the intended path or the behavior already exists. Keep genuine existing coverage passing.
- **If explicitly asked to update tests after implementation.** Confirm that the same tests pass against the implementation. Fix test defects while preserving independently derived expectations. Review results against the coverage map and acceptance criteria. Passing tests support the conclusion that the planned behavior is implemented well only when all applicable criteria are covered and the checks exercise the intended paths; report any uncovered, unverified, or discrepant criteria explicitly.

Report the plan and part, test IDs, criterion IDs, files, commands and observed results. For each expected Red, identify the actual failing assertion and cause. List blocked cases with the planned step and rerun command for `add-feature`. Flag uncovered or unverified criteria.
