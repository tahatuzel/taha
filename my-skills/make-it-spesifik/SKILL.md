---
name: make-it-spesifik
description: Use when a repository change needs a requirements interview or a concrete implementation plan before coding, especially when behavior, scope, or acceptance criteria are unclear.
---

# Make It Specific

Turn a repository change request into an agreed specification, a decision log, and an implementation plan. Stop after saving and reporting the records. Describe the tests for later implementation without writing or running them.

## 1. Inspect the repository before asking questions

- Read the target repository's `AGENTS.md`, `.taha/.ai/repo_map.md`, and `.taha/.ai/decisions.json` when present. Consult relevant vision, glossary, prior plans, and `decisions.jsonl` if the project has them. Use the map to locate source, callers, and tests. Use decision records to understand constraints and the reasons behind them.
- If the map is missing or stale, use `learn` when available. Search the relevant source directly when the map is unavailable or leaves a gap. Verify relevant behavior and test conventions in the files themselves before asking the user anything.
- Establish the current behavior and the requested outcome. Use concrete normal, boundary, and failure cases to reveal ambiguities. Surface conflicts with code, glossary terms, or prior decisions with a file or decision ID.

## 2. Interview the user in decision order

- Ask only about choices that materially change behavior, data, access, compatibility, scope, or acceptance criteria. Resolve repository facts through inspection. When the request conflicts with an active decision, explain the trade-off and ask whether to keep or revise it.
- Group independent questions into short rounds. For each question, give the relevant finding, explain the consequence of each viable option, and put **Default (recommended)** first with a reason grounded in the request or repository. Let the user accept the default or give a different answer. Treat a recommendation as agreed only when the user accepts it or delegates the choice.
- Wait for the user's answers before asking dependent questions. Reassess the remaining choices after each round. The interview is complete when the desired behavior, scope, relevant edge cases, and observable acceptance criteria are settled. Proceed directly to recording if the original request already settles those points.

## 3. Save the decisions and implementation plan

Create directories as needed under the target repository. Choose an unused plan ID and decision IDs after reading existing records. When the user revises the same plan, reuse its ID and preserve unrelated records.

**Decisions** · Save the agreed scope and approach, including material decisions resolved in the interview, in `.taha/.ai/decisions.json`. Record the agreed request and approach even when the request was clear and needed no questions. Start with a JSON array if the file is absent. Preserve existing records and the file's structure. If the existing file cannot be read or extended safely, preserve it and report the blocker. Keep any `decisions.jsonl` available as project context. Each new entry includes:

- `decision_id` and `plan_id`
- `timestamp` with date, time, and timezone in ISO 8601
- `context` describing the previous situation
- `goal` describing the desired outcome
- `approach` describing how to implement the decision
- `reason` explaining why this approach was chosen
- `supersedes` with the previous decision ID if the user approved replacing it

**Plan** · Write `.taha/.ai/.implementations/{id}.md` using the plan ID. Include the original request, current behavior with relevant source pointers, agreed scope and exclusions, overall acceptance criteria, and relevant decision IDs. For long work, prefer the smallest tasks with independently verifiable outcomes and list them in dependency order. Keep a single task for one cohesive change. For each task, include:

- Task ID, what it delivers, and observable acceptance criteria.
- Affected source and test paths relative to the repository root, with proposed files marked as new.
- Dependencies and relevant decision IDs.
- Unit tests to write, with the input or edge case and expected result.
- Integration tests to write, with the entry point, components exercised, and expected result. If either test level is inapplicable, say why.

If a caller requires a separate execution record, give the coordinator the saved plan path and task IDs for that record. Report the paths written, the decision IDs, and a short summary of the agreed scope and task order. If either write was blocked, identify the missing record and its blocker.
