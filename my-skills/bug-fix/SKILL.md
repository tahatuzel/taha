---
name: bug-fix
description: Diagnose and correct faulty behavior without requiring a feature plan, including large fixes across multiple components. Verify with regression tests and update affected existing plans or architectural decisions when needed.
---

# Fix a Bug

Read private project guidance in `.taha/.ai/AGENTS.md` when present alongside applicable repository instructions.

Handle diagnosis, regression tests, production edits, project records and final verification. Finish in this session without delegation or a feature plan. `bug-fix` is the unrestricted recovery route: it may change any file needed to restore confirmed behavior, unlike plan-based implementation. Respect user approval boundaries and preserve unrelated work.

Use English for all user communication.

## Establish the expected behavior

Compare the reported behavior with the intended outcome using applicable instructions, current code, tests, contracts and any relevant `.taha/.ai/vision.md`, `.taha/.ai/decisions.json` and existing plans under `.taha/.ai/plans/`. Follow supersession links to active decisions. Resolve material conflicts with the user before changing the affected contract.

Investigate and fix the defect directly regardless of file count. Do not require or create a feature plan. Keep the work limited to restoring intended behavior and respect project approval requirements. Separate requests for new capabilities or intentional behavior changes from the fix.

## Capture the failure before editing

For defensive security fixes, use source inspection and existing evidence in place of the reproduction paths below. Throughout the workflow, verify the corrected control with safe checks. This includes regression tests and UI verification. Do not reproduce the vulnerability or develop an exploit.

- **UI, frontend, or desktop.** Use computer use by default to reproduce the issue in the permitted browser or desktop environment and verify the fix there. Record the input, application state, steps, and actual result. If the user disables computer use or the tools or environment are unavailable, use the automated or CLI path and report the limitation.
- **Backend, API, CLI, or library.** Use an automated unit or integration test, a CLI invocation, or a safe HTTP request in the permitted test environment. Capture the mismatch between expected and actual behavior without controlling the desktop or browser.

Make the reproducer small and repeatable. If a failure is intermittent or the environment is unavailable, use the strongest available evidence and state the reproduction limitation. Separate setup failures from evidence about the reported defect.

## Fix and verify

1. Trace the failing state to the code that introduced it. Use observations from the failing path and a nearby working path to test the cause when it is unclear.
2. Add a persistent regression test for the affected behavior. Where practical, confirm that it fails for the reported reason before the patch. Apply the smallest fix at the responsible layer and preserve intended behavior outside the failing case.
3. Rerun the regression test and run the project test suite and build with the documented commands. If you used the UI reproduction path above, repeat its steps in the permitted environment after the CLI checks. Report unavailable or failed checks with the observed reason.

## Keep affected records consistent

Correct any affected project record directly, including vision, glossary, decisions and plans. Update vision.md when its description contradicts confirmed intent. Preserve unrelated goals and history. Never redefine the expected outcome to justify the patch. Inspect the final diff and check the corrected records against the regression evidence.


- If the fix makes an existing plan inaccurate, update only the affected parts, including relevant steps, Test Spec, acceptance criteria and `updated_at`. Preserve IDs, unrelated scope and status. Keep the plan unchanged when it already describes the correct behavior.
- When the fix introduces or replaces an agreed architectural decision, follow the ADR format in the `Record architectural decisions` section of `make-it-specific/SKILL.md`. Append the new decision to `.taha/.ai/decisions.json`. Preserve replaced records and mark them `superseded` with `superseded_by` pointing to the new ID. Link affected plans through `decision_ids` and `plan_ids`. Use an empty `plan_ids` array when no plan applies. Run `python .taha/scripts/validate_decisions.py <decisions-path>` from the target Git root for existing and updated records. Check plan links manually.

In the final report, include the observed failure, root cause, fix, regression coverage, verification results and all changed project records and ADR IDs. After a verified fix, suggest `$review` for the same working tree changes. Leave invocation to the user.
