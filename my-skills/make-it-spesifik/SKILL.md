---
name: make-it-spesifik
description: Use when a bug or feature request needs its expected behavior, scope, acceptance criteria, or implementation tasks clarified before work begins.
---

# Make It Specific

Turn an implementation request into a source-grounded, testable handoff. Do not write application code or tests in this planning step.

## Workflow

1. **Read project context.** Read `AGENTS.md` and, when present, `.taha/.ai/vision.md`, `current_plan.md`, `glossary.md`, `decisions.jsonl`, `repo_map.md`, and relevant records under `.taha/.ai/tasks/`. If `repo_map.md` is missing or stale, run `learn` before direct repository discovery. Then use the map to find likely files and verify task-relevant behavior in source and existing tests. Use targeted source inspection as a fallback only if `learn` cannot complete or leaves a relevant gap, and record that limitation in the handoff. For other missing context files, discover repository facts from files and report the gap; never ask the user to locate facts the repository can provide. If `vision.md` is missing, tell the coordinator to suggest `create-vision` when project direction matters.

2. **Define the requested outcome.** Restate the user’s request, desired behavior, scope, and explicit exclusions. Separate observed current behavior from the requested behavior and from assumptions. Check domain terms against the glossary. Use concrete normal, boundary, and failure scenarios to expose ambiguous behavior. When source contradicts the request’s description, cite the relevant file and symbol or line, then ask only if the discrepancy changes the intended outcome.

3. **Resolve only outcome-changing decisions.** Ask about a choice only when its plausible answers change user-visible behavior, data, access, compatibility, scope, or an acceptance criterion. Find technical and repository facts yourself. Respect active decisions; if a request conflicts with one, describe the affected boundary and ask whether to preserve or revise it. Ask prerequisite decisions in dependency order: present the currently answerable questions together, state the consequence of each option, and give a recommendation. Recompute the next questions after each answer. Record ordinary conventions as assumptions when they do not change the outcome. If there are no outcome-changing open decisions, mark implementation tasks `READY FOR TEST` without questions.

4. **Keep progress independent.** Continue specifying work that does not depend on an open decision. Mark only the affected task and its downstream dependents `WAITING ON DECISION`; the next owner is the coordinator, who obtains the required user decision. Mark independent tasks `READY FOR TEST` to enter `create-test`; the next owner is the test agent. Never present a task as ready when its acceptance criteria depend on an unresolved choice.

5. **Write testable tasks.** Keep one task when one agent can deliver and verify the whole change. Split only distinct, independently verifiable behavior or work with real dependencies. For each task, state its contribution to the original request, bounded scope, observable acceptance criteria, dependencies, relevant source/map entries and decision IDs, and a test approach grounded in the repository’s existing test setup. Describe tests to be written; do not write or run them here. Mark each task `READY FOR TEST` or `WAITING ON DECISION`, name the blocking decision IDs, and include the next owner. The next owner of a `READY FOR TEST` task is the test agent. The next owner of a `WAITING ON DECISION` task is the coordinator. Parallelize only tasks with independent scopes.

6. **Record and hand off.** For implementation work, create or update `.taha/.ai/tasks/<task-id>.md` with the original request or its link, target repo/worktree, work type and status, scope, overall acceptance criteria, task breakdown, dependencies, relevant map entries, active decision IDs, and unresolved decisions. Check for an existing record before choosing an ID; do not overwrite another task’s record. Later workflow stages append Git baseline, test diff and RED approval, GREEN result, reviewer report, open findings, and closure decision. Never edit `decisions.jsonl`; report a durable decision candidate to the coordinator only when it is hard to reverse, surprising without context, and follows a real trade-off.

For a planning-only request, provide the requested design or plan and its scenarios without creating implementation handoffs, tests, or agents. Leave undecided options explicit.

## Handoff

Return a compact summary with:

- The original request, clarified scope, exclusions, and overall acceptance criteria.
- The task records or task breakdown, each task’s test approach, dependencies, exact status, and next owner.
- Only the decisions the user must make now, with their consequences and recommendation. If none remain, say implementation tasks are `READY FOR TEST` with zero questions.
- Evidence pointers for relevant source, tests, repo-map entries, and active decision IDs; note missing or stale context files.
