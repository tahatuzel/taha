---
name: new-feature
description: Use when a user requests new or changed product behavior, a capability, or scope and intends implementation.
---

# New Feature

Coordinate a behavior change from a clear user outcome through independently reviewed tasks. The coordinator owns product decisions, task boundaries, RED approval, review disposition, and closure; implementation agents work only inside an approved task.

## Choose this path

- Use for a new capability or a material change in behavior or scope.
- Route incorrect existing behavior to `bug-fix`.
- Route a clear, low-impact text or local style edit with no behavior, data, or access change to `small-change`.
- If the user asks only to plan, explore, or design, use `make-it-spesifik` and stop after the requested plan and scenarios. Do not create implementation handoffs, tests, or code.

## Clarify the outcome

1. Use `make-it-spesifik` before implementation. Read project guidance and, when present, `.taha/.ai/vision.md`, `current_plan.md`, `glossary.md`, `decisions.jsonl`, `repo_map.md`, and relevant task records. Verify mapped facts against source and existing tests. If the map is missing or stale, run `learn`; if vision is missing and project direction matters, tell the coordinator to suggest `create-vision`.
2. State the requested behavior, boundaries, exclusions, and observable acceptance criteria. Use concrete normal, boundary, and failure scenarios. Ask only about unresolved choices that can change user-visible behavior, data, access, compatibility, scope, or acceptance. Find repository facts yourself.
3. Check domain terms and active decisions. Route conflicts with the glossary or an active decision to the coordinator. The coordinator presents outcome-changing choices and their consequences, resolves architectural questions, and asks the user when their choice affects the requested outcome. Keep only affected tasks and their dependents waiting; continue independent specification.
4. Do not begin implementation while a task depends on an unresolved behavior or architecture decision. Record ordinary implementation assumptions in the task; only the coordinator may update `decisions.jsonl`, and only for a hard-to-reverse, surprising trade-off.

## Make verifiable tasks

Use one task when one agent can deliver and verify the whole change. Split only distinct behavior that can be independently accepted, or a real dependency whose result is needed by another task. Define dependencies in order. Run tasks in parallel only when their scopes and file ownership do not overlap and their dependencies are ready. Do not split one outcome into technical layers just to delegate it.

Each task must name its contribution to the original request, bounded scope and exclusions, observable acceptance criteria, dependencies, relevant repo-map entries and decision IDs, and a test approach grounded in the existing test setup. Capture the target repo/worktree and initial Git status/diff before work. Preserve pre-existing user changes; do not stage, reset, overwrite, or reformat them.

Create or update `.taha/.ai/tasks/<task-id>.md` after checking that the ID is unused. Keep this handoff record concrete:

```text
Task ID / title / status:
Original request and parent criterion:
Contribution / scope / exclusions:
Acceptance criteria:
Dependencies and blocked-by decisions:
Target repo/worktree and initial Git status/diff:
Repo-map entries and active decision IDs:
Test approach:
Test handoff: test diff, focused command, predicted failure:
Coordinator RED result: command, observed assertion/failure, approval or blocker:
Code handoff: implementation diff, verification command and actual GREEN result:
Reviewer handoff: status, evidence, findings:
Coordinator closure: criterion coverage, decision update, learn result:
```

The task status names the next owner. Use `WAITING ON DECISION` until blockers are resolved, then `READY FOR TEST`; the test agent returns `READY_FOR_COORDINATOR_RED_CHECK`, `NEEDS_CLARIFICATION`, or `BLOCKED`. Only the coordinator can record observed RED approval and move the task to `READY FOR CODE`. The code agent hands off as `READY FOR REVIEW` with actual GREEN evidence. The reviewer reports `ONAY`, `DÜZELTME İSTENDİ`, or `DOĞRULANAMADI`. Record fix, unverified, or blocked states explicitly; only the coordinator marks a fully accepted task `CLOSED`.

## Run each task through the gates

For every task, use distinct, fresh agents for test authoring, implementation, and review. Do not let one role authorize its own next stage.

1. **Test agent:** Assign the task record, acceptance criteria, relevant map/decision pointers, and test boundary. The agent may change tests only. It returns the test diff, exact focused command, and a predicted failure with the assertion and reason. That prediction is not observed RED; the test agent never approves RED or starts implementation.
2. **Coordinator RED gate:** Inspect the test diff and run the focused command against unchanged application code. Approve RED only when it fails at the expected behavior assertion for the expected reason. If it passes, fails for another reason, or is blocked by infrastructure, investigate and send it back for clarification or test revision; record `DOĞRULANAMADI` when the expected failure cannot be established. No code agent starts before RED approval.
3. **Fresh code agent:** Provide the task record, approved test diff, and command. The agent changes implementation only, keeps the acceptance criteria and approved tests intact, and returns the implementation diff with actual GREEN evidence. If the test or behavior boundary needs to change, return to the coordinator and test gate first. Route architectural choices to the coordinator instead of deciding them in the code task.
4. **Fresh reviewer:** Use `review-the-diff` with the original request, task record, approved tests, actual task diff, baseline, and relevant decisions. Review correctness against acceptance criteria and inspect only the code relationships needed to verify the behavior. Run relevant unit and integration tests; do not run a full build, E2E, or UI automation without explicit user authorization. The reviewer does not edit or close the task.

## Handle findings and close

- For `DÜZELTME İSTENDİ`, route implementation findings with the task record, current diff, evidence, and finding to a fresh code agent. If test scope changes, return to the test agent and repeat coordinator RED approval. Start a fresh reviewer for every review round.
- For `DOĞRULANAMADI`, record the missing evidence and keep the task unverified or blocked; do not report approval. Resume when the test or review can be verified.
- If acceptance criteria change, return to the decision gate and update affected task records before continuing.
- If two fixes fail the same check based on the same assumption, directly test that assumption before attempting a third fix. If the assumption or required evidence remains unresolved, stop the loop and report the blocker to the coordinator.
- Close the feature only after approved task reviews collectively cover every criterion from the original request. The coordinator considers any durable decision update and runs `learn` to incrementally update `repo_map.md` for changed files. Record the closure and remaining limitations in the task record.

