---
name: bug-fix
description: Diagnose and fix a defect in existing behavior, then verify the fix with a regression test. Use for reported failures or unexpected behavior that needs investigation. For an intentional behavior change or a trivial edit with an obvious cause, use the corresponding workflow.
---

# Fix a Bug

Use English for all user communication.

## Establish the expected behavior

Read the applicable project instructions and the relevant plan under `.taha/.ai/plans/` or entries in `.taha/.ai/decisions.json` when available. Use them to distinguish defects from intentional behavior. If the records are absent, continue from the user report and available repository evidence.

## Capture the failure before editing

For defensive security fixes, use source inspection and existing evidence in place of the reproduction paths below. Throughout the workflow, verify the corrected control with safe checks. This includes regression tests and UI verification. Do not reproduce the vulnerability or develop an exploit.

- **UI, frontend, or desktop.** Use computer use by default to reproduce the issue in the permitted browser or desktop environment and verify the fix there. Record the input, application state, steps, and actual result. If the user disables computer use or the tools or environment are unavailable, use the automated or CLI path and report the limitation.
- **Backend, API, CLI, or library.** Use an automated unit or integration test, a CLI invocation, or a safe HTTP request in the permitted test environment. Capture the mismatch between expected and actual behavior without controlling the desktop or browser.

Make the reproducer small and repeatable. If a failure is intermittent or the environment is unavailable, use the strongest available evidence and state the reproduction limitation. Separate setup failures from evidence about the reported defect.

## Fix and verify

1. Trace the failing state to the code that introduced it. Use observations from the failing path and a nearby working path to test the cause when it is unclear.
2. Add a persistent regression test for the affected behavior. Where practical, confirm that it fails for the reported reason before the patch. Apply the smallest fix at the responsible layer and preserve intended behavior outside the failing case.
3. Rerun the regression test and run the project test suite and build with the documented commands. If you used the UI reproduction path above, repeat its steps in the permitted environment after the CLI checks. Report unavailable or failed checks with the observed reason.
4. If an incorrect assumption in an existing plan or ADR caused the defect, add a short correction note to the relevant record. Preserve the original decision history.

In the final report, include the observed failure, root cause, fix, regression coverage, and verification results. Leave any next skill invocation to the user.
