---
name: create-test
description: Write and run specification-driven automated tests as a standalone task. Use for test-only requests before or after implementation, including requests to verify a plan's Test Spec and Acceptance Criteria. Skip when the user asks to implement or fix production behavior as part of the same task.
---

# Create Tests

Use English for all user communication.

Treat this as an independent v1 test-writing pass. Limit edits to relevant tests and their fixtures or helpers. Keep production code, project plans, and decision records unchanged. Leave any next skill invocation to the user.

## Derive the cases

1. Find the relevant plan under `.taha/.ai/plans/` when available. Use the selected part for split plans. Read its **Test Spec** and **Acceptance Criteria**, and consult relevant entries in `.taha/.ai/decisions.json` using the plan's `decision_ids` when present. Use the user's request for any missing plan or decision context.
2. Read the applicable project `AGENTS.md` for the test framework, placement, and commands. Use nearby tests and existing runner configuration to resolve unspecified conventions. Use existing fixtures and helpers when they support the cases.
3. Translate the expected behavior into inputs, conditions, and observable outcomes before examining any implementation. Base expectations on the specification and user request. Consult public signatures or contracts only as needed to call the supported entry point. Ask about conflicts or omissions that materially change an expected result.
4. Cover each specified scenario and acceptance criterion that can be expressed as an automated behavior check. Use direct checks for criteria such as a required build. Derive expected values independently of the code under test. Verify behavior through the relevant interface and keep fixtures deterministic.

## Verify the appropriate mode

Run the targeted tests with the project's test command. Run any additional checks the selected plan or project rules require for this pass. Use the command line for tests and build checks. Do not use interactive computer or browser control.

- **Test-first (Red).** Confirm that each case for pending behavior fails because that behavior is missing. Inspect the test output. Repair test setup or discovery errors that are within scope and rerun. If an absent entry point prevents execution, report it as a blocker to observing the intended failure. If a test passes unexpectedly, check whether it exercised the intended path or the behavior already exists. Keep genuine existing coverage passing.
- **After implementation (Green).** Confirm that the new or updated tests pass. Fix mistakes in the tests while preserving the specified expectations. Report any remaining discrepancy between the observed behavior and the specification for the implementation pass.

In the final report, include the cases covered, test files, commands run, and observed results. Identify expected Red failures by case and cause. State which cases or checks could not be verified and why.
