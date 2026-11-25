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
- For a bug or feature, delegate test writing and implementation to their separate agents. Keep the implementation to the smallest complete change, reuse project utilities, and avoid unrelated cleanup.

## Record and protect the task

For each bug or feature, create `.taha/.ai/tasks/<task-id>.md` from the installed task-record template when available. Record the original request, target repository and worktree, task type and status, scope, acceptance criteria, dependencies, relevant map entries and decision IDs, Git baseline, test evidence, review, and closure. Give each independently verifiable parallel task its own record.

Before work starts, inspect repository status, staged and unstaged diffs, and untracked files. Record the baseline so the task diff can be separated from existing work. Preserve user changes. Keep each task within its recorded scope, and coordinate overlapping file edits before running work in parallel.

## Require separate test, implementation, and review roles

For every `bug-fix` or `new-feature` task:

1. Use a fresh test agent with `create-test` to prepare a narrow behavior test and its focused command. The test agent changes tests only and reports the expected failure as a prediction.
2. Review the test diff against the acceptance criteria. With the task's application code unchanged, run the focused command yourself. Approve RED only when the intended assertion fails for the expected behavior. Record the command and observed result. If the test passes or fails for another reason, resolve the test issue first. If you cannot verify expected RED, record `DOĞRULANAMADI` and keep implementation stopped.
3. After RED approval, use a different fresh implementation agent. Give it the task record, approved test diff, root-cause evidence when fixing a bug, relevant decisions, and focused command. Require it to preserve the approved test and report observed GREEN.
4. After implementation, use a fresh reviewer with `review-the-diff`. The reviewer must be distinct from the test author and implementer. Give the reviewer the original request, task record, acceptance criteria, approved tests, relevant decisions, and complete task diff.
5. If a correction changes tests, return to the test role and repeat coordinator RED approval. After any correction, use a fresh reviewer.
6. Close only after review and evidence cover every original acceptance criterion. Record findings, corrections, verification limits, and the coordinator's closure decision in the task record.

The reviewer runs only relevant unit and integration tests. A full build, E2E test, browser session, or UI automation needs explicit user authorization. The reviewer reports `ONAY`, `DÜZELTME İSTENDİ`, or `DOĞRULANAMADI` and does not edit files.

## Keep decisions with the coordinator

Subagents may read `decisions.jsonl` but never edit it. Only the coordinator may add or update a durable decision. Add one only when it is hard to reverse, surprising without context, and the result of a real trade-off. Keep task-specific choices in the task record. When a new decision replaces an active one, mark the old entry `superseded` and make the new entry refer to it.

## Close the work

At closure, check the final task diff and repository status. Confirm that pre-existing user changes remain intact and that the task diff contains no unrelated edits. For a bug or feature, run `learn` for affected map entries, record any eligible durable decision update, and write the review outcome and closure status to the task record. Report only checks that were actually performed.
