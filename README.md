# Private V1 workflow

Run from this source repository with Python 3.10+ and Git. Supply the target project's Git root.

```powershell
python install.py "C:\path\to\project"
python install.py "C:\path\to\project" --check
```

The first command adds missing ignore rules to the target .gitignore and installs the bundle. Existing decisions are preserved. Conflicting local files and tracked private paths stop installation. The second command checks the installed files against this source without changing them. Neither command stages or commits anything.

| Location in target | Contents |
| --- | --- |
| `.agents/skills/` | Skills, shared instructions and skill assets |
| `.taha/scripts/` | Verification, validation and repository mapping helpers |
| `.taha/.ai/` | Decisions and, as agents work, private guidance, map, vision, glossary and plans |

Keep both installation directories ignored. Git ignore rules do not protect secrets. Keep credentials out of plans and project records. The root AGENTS.md of the target remains under the project's control.

## Pilot

Open a fresh session in the target and invoke `$learn`. Confirm that the private guidance and map reflect the actual project. Use `$create-vision` if needed. Run one phase per session and keep the same checkout.

1. Invoke `$make-it-specific` with the original request, then `$plan-review` with the saved filename.
2. For each step use `$create-test`, `$test-review`, `$implement-plan` and `$review` with the same filename and step selector, for example `001-export.md S1`.
3. Run `$review 001-export.md all` before considering a commit. Only invoke `$commit` explicitly.

Stop on failed checks. See [failure routing](my-skills/execution.md#failure-routing) and [interrupted steps](my-skills/verification.md#recover-an-interrupted-step). Temporary scope and transition records belong outside the checkout and expire with the invocation.

## Source checks

```powershell
python -B -m unittest discover -s my-skills/scripts
```
