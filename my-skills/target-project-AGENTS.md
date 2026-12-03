# Skill routing and coordinator rules

Merge these sections into the target project's `AGENTS.md`. Keep existing project-specific rules and user instructions. Resolve conflicts before work begins.

## Read project context first

At the start of a request, inspect the target project's `.taha/.ai/` files when present: `vision.md`, `repo_map.md`, `decisions.jsonl`, `glossary.md`, and `current_plan.md`. Use the map to locate relevant code, then verify important relationships in source. If the map exists but is insufficient, search the repository. If it is missing or stale, follow the next bullet before searching directly.

- If `vision.md` is missing, tell the user that `create-vision` can establish an approved project direction. Use `create-vision` when the user asks to define or change that direction. Do not invent or write an unapproved vision.
- If `repo_map.md` is missing or stale, run `learn` first. If `learn` cannot complete or leaves a gap, inspect the relevant source directly. At bug-fix or new-feature closure, use `learn` to refresh entries for changed source files. If the refresh cannot finish, record that the map is stale.
- Use `mapper` when the user asks for a human-facing architecture guide. If `mapper` is not installed, state that limitation and use direct source inspection only for the immediate question.
- If a request conflicts with an active decision, record the conflict and resolve the decision with the user before implementation.
- Read repository facts from files and source. Ask the user only for product or architecture decisions that the repository cannot answer and that can change the outcome.

## Route by impact

- Route a clear, low-impact presentation edit, such as visible text or a local style value, to `small-change` when it changes no behavior, data, access, interaction, or accessibility. The coordinator makes the edit and checks its diff. This path uses no subagent, test writing, test run, or review.
- Route existing behavior that contradicts an established expectation to `bug-fix`.
- Route requested new behavior, capability, or scope to `new-feature`.
- Before every bug or feature implementation, use `make-it-spesifik` to prepare the acceptance criteria and handoff. A clear request can be ready with zero user questions. Keep the task at its decision gate while a product or architecture choice can change implementation.

## Record and protect the task

For each bug or feature, create `.taha/.ai/tasks/<task-id>.md` from the project's task-record template (installed at `.taha/.ai/task-record-template.md`). Use its fields throughout the task. Give independently verifiable parallel tasks separate records and coordinate ownership before editing overlapping files.

Before the test author edits anything, inspect repository status, staged and unstaged changes, and untracked files. Record a reference that can recreate the application and test inputs as they existed at task start. A commit ID suffices when those inputs match the commit. Otherwise retain the relevant local differences with that commit, including file contents for untracked inputs and paths for deletions. Without a commit, keep a scoped local copy of the required inputs. A list of paths or hashes alone cannot restore changed content. Keep this material local, scoped to the task, and free of credentials. Put only the reference and its scope in the task record. Preserve the user's working tree and index.

## Require separate test, implementation, and review roles

For every `bug-fix` or `new-feature` task:

1. Mark tasks awaiting an outcome-changing decision `WAITING ON DECISION`. For a task marked `READY FOR TEST`, give its record to a fresh test agent using `create-test`. It changes tests only and returns the focused command and predicted failure with `READY_FOR_COORDINATOR_RED_CHECK`, or reports `NEEDS_CLARIFICATION` or `BLOCKED`.
2. Review the test diff against the acceptance criteria. Run the focused command yourself against the unchanged task-start application. Approve RED and mark `READY FOR CODE` only after observing the expected assertion fail for the expected reason. Record the command and result. Investigate an unexpected pass or failure. If the baseline or expected RED cannot be verified, record `DOĞRULANAMADI` and keep implementation stopped.
3. Give a different fresh implementation agent the task record, approved test, focused command, and any root-cause evidence. The agent reuses project utilities, makes the smallest complete implementation change, preserves the test, and returns the implementation diff and observed GREEN as `READY FOR REVIEW`.
4. Give a fresh reviewer using `review-the-diff` the original request, record, acceptance criteria, approved tests, relevant decisions, baseline, and complete task diff. The reviewer must be distinct from both authors. On `DÜZELTME İSTENDİ`, send implementation findings and evidence to a fresh implementation agent. If the criteria change, resolve them with the coordinator and update affected records first. If two fixes using the same assumption fail the same check, test that assumption before a third attempt. Keep the task open while the cause or evidence remains unresolved.
5. When a review correction changes a test, return it to the test agent. Recreate the recorded task-start application in an isolated temporary directory. Apply the complete revised test change against that baseline, including earlier test additions and fixtures. Leave the active implementation and the user's index intact. Run the focused command there and require the expected behavioral failure. Then run the same command with the same revised test on the current implementation and require GREEN, routing any implementation correction through the implementation agent. Record the baseline reference, test revision, commands and both observed results per round. If the baseline cannot be faithfully recreated or either result cannot be verified, record `DOĞRULANAMADI` and keep the task open.
6. Use a fresh reviewer after every correction. Only the coordinator marks a task `CLOSED`, after `ONAY` and evidence covering every original acceptance criterion. Record findings, corrections, verification limits, and closure in the task record.

The reviewer runs only relevant unit and integration tests. A full build, E2E test, browser session, or UI automation needs explicit user authorization. The reviewer reports `ONAY`, `DÜZELTME İSTENDİ`, or `DOĞRULANAMADI` and does not edit files.

## Keep decisions with the coordinator

Subagents may read `decisions.jsonl` but never edit it. Only the coordinator may add or update a durable decision. Add one only when it is hard to reverse, surprising without context, and the result of a real trade-off. Keep task-specific choices in the task record. When a new decision replaces an active one, mark the old entry `superseded` and make the new entry refer to it.

## Close the work

At closure, check the final task diff and repository status. Confirm that pre-existing user changes remain intact and that the task diff contains no unrelated edits. For a bug or feature, run `learn` for affected map entries, record any eligible durable decision update, and write the review outcome and closure status to the task record. Report only checks that were actually performed.
