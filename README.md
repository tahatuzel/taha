# Taha's private coding workflow

Give your coding agent this prompt from the project where you want to work.

> Install https://github.com/tahatuzel/taha in this project. Follow the README's agent setup instructions.

For installation only, add "I will run `$learn` myself."

## Agent setup

**Run `$learn` by default after installation passes verification.** Skip it only if the user explicitly requests installation only, asks you to stop before onboarding, or says they will run it themselves.

1. Identify the target project before downloading anything. Use the explicitly named project or the user's current project. Run `git rev-parse --show-toplevel` there. If the target is ambiguous or outside a Git repository, ask for the intended Git root. Never initialize a repository or guess a sibling project.
2. Read applicable project instructions and record `git status --short`. Preserve existing work, including pending edits to `.gitignore`. Check for Git and Python 3.10 or newer. The installer uses only the standard library.
3. Run the Python block below **from the target project** using an available Python 3.10+ interpreter. Use standard input or a temporary script outside the project. The block works on Windows, macOS and Linux. It downloads the source into a temporary directory, installs from it, verifies against the same revision and cleans up the download.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10+ required")

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

target = Path(git("rev-parse", "--show-toplevel")).resolve()
print("Target", target)
with tempfile.TemporaryDirectory(prefix="taha-setup-") as temp:
    source = Path(temp).resolve() / "source"
    if source.is_relative_to(target):
        raise SystemExit("Choose a temporary directory outside the target and retry")
    git("clone", "--depth", "1", "--branch", "main",
        "https://github.com/tahatuzel/taha.git", str(source))
    print("Source revision", git("-C", str(source), "rev-parse", "HEAD"))
    install = [sys.executable, "-B", str(source / "install.py"), str(target)]
    subprocess.run(install, check=True)
    subprocess.run([*install, "--check"], check=True)

for name in (".agents/skills/learn/SKILL.md", ".taha/scripts/validate_scope.py",
             ".taha/.ai/decisions.json"):
    if not (target / name).is_file():
        raise SystemExit(f"Missing file: {name}")
    git("-C", str(target), "check-ignore", "--", name)
print("Private files verified")
```

### Verify and hand off

- Require successful exits, `Verified 12 private skills` from the installer and its check, and `Private files verified`. Compare `git status --short` with the initial state. Inspect any new ignore rules. Only missing exclusions for `/.agents/skills/` and `/.taha/` should change outside the private directories.
- If anything fails, report the failed step, error and any partial changes. Use existing Git credentials for private access. Never put tokens in URLs. Preserve conflicting files and tracked paths. Do not force an overwrite, untrack files, or claim success after a failed check.
- Leave the target's root `AGENTS.md`, global agent settings and Git index untouched. Do not stage, commit or push. Report the target, source revision, verification outcome and any `.gitignore` changes.

### Onboard the project

If the user opted out, stop after verification and confirm that `$learn` was skipped. Otherwise, run the full `$learn` skill from the target root. If the skill is unavailable in the current session, read and follow `.agents/skills/learn/SKILL.md` directly, resolving its relative links from that file.

Verify that `.taha/.ai/AGENTS.md` and `.taha/.ai/repo_map.md` reflect the target project and remain ignored by Git. Report the skill's findings and any blockers separately from installation success. Stop after onboarding. Leave `$create-vision` and all later phases to the user.

## Installed layout

| Target path | Purpose |
| --- | --- |
| `.agents/skills/` | 12 skills, shared workflow instructions and skill assets |
| `.taha/scripts/` | Repository mapping, plan, scope, decision and verification helpers |
| `.taha/.ai/decisions.json` | Initial decision register. Existing valid decisions are preserved. |

The installer can run again against identical files. It stops if a bundled file differs. Git ignore rules keep local files out of ordinary staging. Keep secrets out of these files.

The remaining knowledge files are created as needed. `$learn` writes private guidance in `.taha/.ai/AGENTS.md` and generates `.taha/.ai/repo_map.md`. Leave vision, glossary and plans for their respective phases.

## Manual V1 workflow after setup

Use a fresh session for every phase and keep each task's plan, tests, implementation and verification together in its own checkout.

1. If you opted out of onboarding, run `$learn`. Then run `$create-vision` to define the end state of the application.
2. Run `$make-it-specific` with the original request. One plan can contain several independently testable tasks. Run `$plan-review <plan>.md` for the full design.
3. For each ready task run `$create-test <plan>.md S1`, `$test-review <plan>.md S1`, `$implement-plan <plan>.md S1` and `$review <plan>.md S1` in order. Substitute the actual ID. Omit it for a single task. Write each task's tests only when its dependencies are ready.
4. Run independent tasks concurrently in isolated Git checkouts with the same private bundle, plan, request and prerequisites. Keep ports and data separate. Integrate prerequisite changes and verify them before starting a dependent task. Run serially when isolation is unavailable.
5. Once combined, run `$review <plan>.md all` for all focused checks, integration, full suites and manual acceptance. Invoke `$commit` explicitly after READY.

For example, the following single frontmatter line allows S1 and S2 to proceed independently. S3 owns wiring and its integration test.

```yaml
tasks: {"S1":{"needs":[],"writes":["agent.py","test_agent.py"]},"S2":{"needs":[],"writes":["store.py","test_store.py"]},"S3":{"needs":["S1","S2"],"writes":["runtime.py","test_runtime.py"]}}
```

Use `python -B .taha/scripts/validate_plan.py --require-tasks <plan-path>` for new plans. The validator checks dependencies and declared file conflicts. Reviewers check runtime isolation and implicit dependencies. Legacy plans without tasks retain ordered execution.

On failure, use [failure routing](my-skills/execution.md#failure-routing) and [interrupted steps](my-skills/verification.md#recover-an-interrupted-step). Repair the selected plan or tests when the failure belongs to planned work. Use `$bug-fix` when confirmed behavior is broken or diagnosis must span the existing codebase.

### Checking a repair in a fresh session

Repeat the same review command in the same checkout. The [review procedure](my-skills/review-cycle.md) keeps open findings and a file comparison point under ignored `.taha/reviews/`, separately for each plan, phase and scope. Reviewers may update this private cache. It stores no approvals. A new checkout or changed original request starts an initial assessment. Ask for a fresh review to reassess the complete scope.

To try this with a disposable plan, use a case requiring rejection above a limit without writing.

1. Run `$test-review <plan>.md S1` with a test that checks rejection alone. Expect INITIAL and a TEST_DEFECT for the missing zero-write assertion when no other test covers it.
2. Run `$create-test <plan>.md S1` to repair that case. In a fresh session repeat the review. Expect RECHECK, closure of the same finding and FEASIBLE if all other requirements pass. Another equivalent over-limit input alone should not block.
3. In a separate trial remove the rejection assertion during the repair. Expect RECHECK to catch this regression. After a successful review, another invocation starts INITIAL.

## Maintaining this source repository

From a local checkout of this repository, use `python install.py "<target-git-root>"` to install and `python install.py "<target-git-root>" --check` to verify. Run the source tests with `python -B -m unittest discover -s my-skills/scripts`.
