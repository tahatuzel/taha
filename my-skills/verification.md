# Verification specifications

Under each `### V1 - Title` in Verification put exactly one unindented fenced json object. The heading supplies the V ID. Use a separate V for each focused case. Every S and T must participate in automated verification. Name the T in its S and cite the corresponding V on each acceptance checkbox. Keep additional suite, build and audit commands in the relevant check's prose with their own expected outcomes and timing.

```json
{
  "step": "S1",
  "test": "T2",
  "command": ["python", "tests/check_export.py", "over_limit"],
  "red": {"exit": 1, "stdout": "over_limit FAIL expected ValueError but wrote 3 rows"},
  "green": {"exit": 0, "stdout": "over_limit PASS too many titles, 0 writes"}
}
```

Use actual project commands and exact observable values. Omit red only for preserved behavior, which must match green twice. Green requires exit 0. Red requires a positive test failure code below 126 and the exact intended assertion. Make skipped, empty, wrong-case and infrastructure results distinguishable. Prefer a stable runner mode. If necessary specify a small test-side adapter in Target Files and Test Spec for create-test to write. Derive output from real assertions or structured runner evidence. Preserve failures and reject unexpected counts or skips. Never print expected strings unconditionally or read expectations from the plan.

For an additional human-only observation use a separate V with setup, actions, reason and exact expected evidence, for example

```json
{"manual":"Open the exported preview at 200% zoom. Both titles remain fully visible."}
```

## Run a check

Resolve scripts relative to this document. From the target Git root validate the saved plan first. Older plans without blocks need a planning amendment before automated execution. Validation never runs plan commands.

```text
python "<scripts>/validate_plan.py" "<plan>"
python "<scripts>/verify.py" "<plan>" V1 before
python "<scripts>/verify.py" "<plan>" V1 after
```

Inspect each argument, executable, referenced script and side effect before invoking verify.py. It runs the selected command directly with inherited environment and project-root working directory. Use only trusted, authorized, noninteractive checks. Never embed credentials. Block unsafe or unreviewed commands.

Specify and restore the same starting state before each invocation. Fix relevant clock and timezone, seed random generators, use fresh temporary directories and isolated database fixtures with rollback or reset, and replace external calls with controlled fakes or sandbox services. Clean up even on failure. Identify uncontrolled conditions and block affected claims.

The runner compares UTF-8 stdout exactly after universal newline conversion and removal of one final newline. Stderr remains diagnostic. Commands time out after 300 seconds. A verifier exit of zero means the expected phase matched, including expected Red. Any other exit blocks progress. Inspect the actual failure cause and report both command and verifier outcomes. Manual checks require separate evidence and cannot satisfy an automated gate.
