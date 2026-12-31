# Verification specifications

Under each `### V1 - Title` in Verification put exactly one unindented fenced json object. The heading supplies the V ID. Use a separate V for each focused case. Every S and T must participate in automated verification. List each T in its S. Every T must name exactly the AC IDs it verifies. Each checkbox must list its V IDs and exactly the corresponding T and S IDs. Every V must appear on a checkbox. A manual-only checkbox cites only manual V IDs. Distinct T IDs require distinct focused commands.

For example, use `### T2 - Reject over-limit export (AC2)`, `### S1 - Enforce export limit (T2)` and `- [ ] AC2 - Reject excess rows (T2, S1, V1)` with this V1 block. Keep additional suite, build and audit commands in the relevant check's prose with their own expected outcomes and timing.

```json
{
  "step": "S1",
  "test": "T2",
  "transition": "red_to_green",
  "test_files": ["tests/check_export.py"],
  "command": ["python", "tests/check_export.py", "over_limit"],
  "red": {"exit": 1, "stdout": "over_limit FAIL expected_ValueError unexpected_write"},
  "green": {"exit": 0, "stdout": "over_limit PASS too many titles, 0 writes"}
}
```

Use stable evidence for each case. For Red emit the case name, failing assertion and observed failure reason. Keep variable runner messages, timings and paths on stderr. If needed, plan a test adapter that maps structured results to these tokens only after validating the case, counts, assertion and cause. A different failure must produce a mismatch. Preserve exact comparisons for contractual values and existing plans.

Use actual project commands and exact observable values. Declare `red_to_green` for new or changed behavior and include red. Use `green_to_green` for preserved behavior and omit red. It must match green twice. List the repository-relative test, adapter, helper and fixture files that define the check in test_files. Green requires exit 0. Red requires a positive test failure code below 126 and the exact intended assertion. Make skipped, empty, wrong-case and infrastructure results distinguishable. Prefer a stable runner mode. If necessary specify a small test-side adapter in Target Files and Test Spec for create-test to write. Derive output from real assertions or structured runner evidence. Preserve failures and reject unexpected counts or skips. Never print expected strings unconditionally or read expectations from the plan.

For an additional human-only observation use a separate V with setup, actions, reason and exact expected evidence, for example

```json
{"manual":"Open the exported preview at 200% zoom. Both titles remain fully visible."}
```

## Run a check

From the target Git root validate the saved plan first using the installed helpers under `.taha/scripts/`. Older plans missing required fields or links need a planning amendment before automated execution. Validation never runs plan commands.

```text
python -B .taha/scripts/validate_plan.py "<plan>"
python -B .taha/scripts/verify.py "<plan>" S1 before --state "<private-temp-dir>/S1.json"
python -B .taha/scripts/verify.py "<plan>" S1 after --state "<private-temp-dir>/S1.json"
```

Only implement-plan uses this sequence. Create a fresh private directory outside the checkout for this invocation, separate from the scope snapshot. Before editing, require every automated check for the step to match. The runner writes a baseline only after all match. Keep the same path for after. The runner checks the checkout path, plan, step and declared test files, then consumes the baseline on success. A failed Green allows a mechanical correction and another after. Clean up temporary records when stopping. Never reuse a previous session's evidence. Keep the scope check for edits outside declared files.

For independent inspections use `python -B .taha/scripts/verify.py "<plan>" V1 baseline` to check the starting expectation or replace `baseline` with `current` to check Green. These modes neither create nor consume implementation evidence. Use them for ready cases during test creation, reviews and additional reruns after a completed transition.

For final review run `python -B .taha/scripts/verify.py "<plan>" all current` when every automated V is safe and shares a compatible environment. It reports all automated mismatches and lists manual checks separately. Otherwise run individual V checks with their respective setups. Always verify manual checks and run the planned full suites separately. A successful automated run alone cannot establish READY.

Inspect each argument, executable, referenced script and side effect before invoking verify.py. It runs the selected command directly with inherited environment and project-root working directory. Use only trusted, authorized, noninteractive checks. Never embed credentials. Block unsafe or unreviewed commands.

Specify and restore the same starting state before each invocation. Fix relevant clock and timezone, seed random generators, use fresh temporary directories and isolated database fixtures with rollback or reset, and replace external calls with controlled fakes or sandbox services. Clean up even on failure. Identify uncontrolled conditions and block affected claims.

The runner compares UTF-8 stdout exactly after universal newline conversion and removal of one final newline. Stderr remains diagnostic. Commands time out after 300 seconds. A verifier exit of zero means the expected phase matched, including expected Red. Any other exit blocks progress. Inspect the actual failure cause and report both command and verifier outcomes. Manual checks require separate evidence and cannot satisfy an automated gate.

## Recover an interrupted step

Inspect the selected step, staged and unstaged diffs, untracked files and starting assumptions. Preserve the index and every existing edit. Never reuse a stale state file, reset the checkout, weaken tests or reclassify changed behavior as preserved.

- If all starting expectations still hold, run a fresh step gate in the checkout and apply only the remaining planned edits. Stop if ownership or scope is unclear.
- If any intended Red is already Green, inspect every linked V independently using `current`. A Green inspection alone cannot establish the transition. If only part is Green, stop with `PARTIAL` and identify the completed cases and remaining work. Request a planning amendment separating the completed behavior from still-failing cases. Verify completed behavior as described below before continuing.
- For apparently completed work, independently reproduce the transition in a disposable copy only when the exact pre-step production inputs and the step's delta are known. Preserve prior steps, dependencies and unrelated changes. Do not assume HEAD was the starting state. Use the same reviewed plan, request, tests and fixtures throughout. In that copy run a fresh `before`, apply only the identified production delta to the copy and run `after` in the same copy. Confirm the resulting inputs match the actual checkout. Never transfer state files across roots.
- If reproduction succeeds, run all remaining required checks on the actual checkout. Report the reproduced transition separately from current results and suggest independent `$review` for this scope. Never claim that the original session ran the gate. If reconstruction is uncertain, report `BLOCKED` with the missing evidence. If checks fail, follow [failure routing](execution.md#failure-routing). Do not proceed to a later step on incomplete evidence.
