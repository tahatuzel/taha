---
name: create-test
description: Use `create-test plan.md S2` to write or repair the selected task's tests before its production edits.
---

# Create Tests

Read and follow the mandatory [execution rules](../execution.md) before editing and use their chat handoff format.

Use English for all user communication.

Work from the user-selected plan. Write all selected tests and run ready cases before production changes. Leave independent assessment of the resulting tests to `test-review` and subsequent implementation to `implement-plan`. Limit edits to relevant tests and their fixtures or helpers. Keep production code, project plans, and decision records unchanged. Leave any next skill invocation to the user.

## Derive the cases

1. Follow the [plan and step selection rules](../plan-scope.md). Read the selected scope and relevant active ADR constraints.
2. Read the applicable project `AGENTS.md` for the test framework, placement, and commands. Confirm the specified fixtures, conventions and helpers against nearby tests and runner configuration.
3. Translate the expected behavior into inputs, conditions, and observable outcomes before examining any implementation. Base expectations on the specification and user request. Consult public signatures or contracts only as needed to call the supported entry point. Report unresolved behavior decisions as BLOCKED. Fill derivable coverage gaps within the authorized case. Never change a specified expectation.
4. Use the saved Test Spec as the test design. Map each test ID to its criterion IDs, path, suite and test name. Add or extend the specified cases and reuse existing coverage where it already satisfies the contract. Follow the planned setup, actions, assertions and cleanup. Track direct checks and manual criteria separately. Derive expected values independently of the code under test. Verify behavior through the relevant interface and keep fixtures deterministic. Tests must distinguish correct behavior from plausible incorrect behavior; avoid assertions that only confirm code ran or mirror the implementation.

## Organize tests by flow

Follow the plan's test paths and runner discovery rules. Where placement is open, use a folder such as `tests/export/` with separate files for independent flows, such as `test_csv.py` and `test_json.py`. Keep related boundary cases together. If a split would invalidate planned paths or checks, flag it for plan revision and preserve the specified paths.

Make each case runnable in isolation with fresh mutable state and its own cleanup. Keep setup local until multiple cases need the same behavior, then reuse a narrowly scoped fixture or helper. Keep the action and expected outcome visible in each test.

## Verify the appropriate mode

For initial creation, inventory every planned T in the selected scope before editing. Write shared fixtures, helpers and adapters first, then all unit and integration cases, including cases awaiting production dependencies. Reuse equivalent existing tests. Reconcile the inventory against actual files and case names before running any focused checks. Apply [test adequacy and repair](../plan-scope.md#test-adequacy-and-repair). Add needed examples and assertions within the selected case, including review repairs. Never invent expected behavior. Apply the [deferred check rules](../plan-scope.md#deferred-checks) in every scope. Never start production to unblock a test.

Follow the [verification protocol](../verification.md) for selected cases. Run `baseline` for ready test-first cases or `current` for post-implementation work. Use the plan's working directory, prerequisites and focused commands for each selected part. Run any additional checks the selected plan or project rules require for this pass. Use the command line for tests and build checks. Do not use interactive computer or browser control.

- **Test-first (Red).** Confirm that each case for pending behavior fails because that behavior is missing. Inspect the test output. Correct only mechanical errors under the retry limit. Accept a planned presence failure only when the same test checks behavior once the entry point exists. Block an unintended import or setup failure. If a test passes unexpectedly, check whether it exercised the intended path or the behavior already exists. Keep genuine existing coverage passing.
- **If explicitly asked to update tests after implementation.** Confirm that the same tests pass against the implementation. Apply the same correction limits. Review results against the coverage map and acceptance criteria. Passing tests support the conclusion that the planned behavior is implemented well only when all applicable criteria are covered and the checks exercise the intended paths; report any uncovered, unverified, or discrepant criteria explicitly.

Report the plan and part, test IDs, criterion IDs, files, commands and observed results. For each expected Red, identify the actual failing assertion and cause. Report blocked cases for plan correction. Flag uncovered or unverified criteria. After test creation suggest `$test-review <filename>.md`. Include the selected step ID whenever present. Leave invocation to the user.
