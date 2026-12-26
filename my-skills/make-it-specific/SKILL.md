---
name: make-it-specific
description: Plan a new feature or refactor, update the intended behavior of an existing feature, or amend a plan after a blocker or review. Use before test writing and implementation.
---

# Make It Specific

Role: Strong model.

Produce an implementation plan under `.taha/.ai/plans/` in the target repository. Write plan documents and ADRs in English. Use English for all user communication. The deliverables are the plan and, when a new architectural decision is agreed, its ADR. Plan the work to follow test-driven development (TDD): tests are written from this plan's Test Spec before implementation begins. After `plan-review` returns `Feasible`, `create-test` writes and runs the tests. Once `test-review` returns `Feasible`, `implement-plan` implements the plan. The final pre-commit check belongs to `review`. Leave implementation and test execution for later. Skill invocation stays manual in v1.

## Establish the specification

1. Read the request and applicable project instructions. Read the relevant parts of `.taha/.ai/repo_map.md`, `vision.md`, `glossary.md`, and `decisions.json` when present. Inspect the current working tree, including pending changes, affected entry points and existing tests. Use the repository map for navigation. Establish the gap between current behavior and the relevant vision phase, then apply the active decisions to scope this plan. Note missing context in the handoff when it affects the plan and continue from the request and available evidence.
2. Identify contradictions with the vision, accepted ADRs, or the current contract. Resolve questions the repository can answer. Ask the user about every unresolved choice that could change what is built or how its correctness is judged, including scope, behavior, data, interfaces, errors, compatibility, and acceptance. Use concrete scenarios for edge cases. Offer a recommendation and its trade-off when useful, and ask dependent questions after their prerequisites are settled.
3. Do not leave implementation or test decisions to the implementer or test author. Before saving, close all material questions and make the plan precise enough that an agent can implement it by following the written steps and write tests by following the Test Spec, without choosing product behavior, architecture, APIs, data shapes, error handling, or expected outcomes. If a decision depends on facts in the repository, inspect and record those facts. If a required decision cannot be established from the request or repository, ask the user and wait for the answer. A complete request can proceed without an extra approval round.

Keep project direction in `vision.md` and the history of choices, alternatives, and trade-offs in `decisions.json`. Compare each proposed choice with the vision and accepted decisions covering the same behavior or affected areas. Follow supersession links to the current decision. If a conflict remains, show the specific commitments in conflict and settle it with the user before planning. Never silently override a decision.

## Choose the planning mode

Search existing plans by ID, slug, title and affected paths. Check decisions linked through decision_ids and plan_ids. Choose the mode from the request and checkout. Route defects against confirmed intent to `bug-fix` and approved production execution to `implement-plan`.

- **Create** a new plan for a new capability or independent refactor.
- **Update** an existing feature when its intended behavior changes. Compare current and requested contracts through affected callers, tests and stored data. Specify compatibility, any approved migration, changed expectations and unchanged regression cases. Revise a matching active part in place. For completed or archived work, preserve the historical plan and reference it in the new plan's Goal. If no plan exists, create one from the observed baseline.
- **Amend** an active plan after a blocker or review. Inspect the actual diff, report, failing command and current signatures. Resolve the missing decision and identify the precise restart point.

For any in-place revision, follow these rules. Preserve the work ID, part, created_at, completed work and stable case IDs. Resolve the decision, refresh updated_at and reset the affected part to draft. Record changed assumptions, invalidated evidence, exact restart step and required reruns. Recheck downstream parts. Require fresh plan-review and test-review for changed scope before resuming. Never treat a prior verdict as approval of a revised plan.

## Write the plan

Use one plan for a coherent change. For large changes split by independently testable behavior. Each part gets the full test-first and review cycle. Order dependent parts explicitly in Goal and require verified prerequisites before execution. Allow concurrent parts only with independent inputs and disjoint edit boundaries. Define shared contracts, ownership and final integration checks up front. Keep the work ID and slug across parts, using files such as `003-export-part-1.md` and `003-export-part-2.md` with `part_no` values `"1/2"` and `"2/2"`.

For a new plan, choose the next unused numeric work ID after inspecting existing plan names. Use at least three digits and a lowercase kebab-case slug. Keep the ID as a quoted string. Save a single-part plan as `.taha/.ai/plans/{id}-{slug}.md` with `part_no: "1/1"`. Avoid overwriting existing plans.

```yaml
---
id: "001"
slug: "export-task-titles"
title: "Export Task Titles"
status: "draft"
part_no: "1/1"
decision_ids: []
depends_on: []
created_at: "YYYY-MM-DD"
updated_at: "YYYY-MM-DD"
---
```

Use quoted JSON strings and inline arrays as shown. List other prerequisite work IDs in depends_on, e.g. ["002"]. Reject missing, cyclic and self dependencies. Verify their completed outcomes in the checkout before execution. Use the actual dates. The plan lifecycle values are `draft`, `in_progress`, `completed`, and `archived`. The user or strong planner maintains status and updated_at on manual handoff. Move to in_progress when approved execution starts, completed only after READY for that scope, archived when retired. Reviewers and low-cost models never edit status.

Assign local IDs anew for each part based on its actual cases and checks. Never copy sample commands or assume a particular stack. Use unique IDs per part. Start each test, production step and check with a heading like `### T1 - Title`, `### S1 - Title` or `### V1 - Title`. Use `- [ ] AC1 - condition (T1, S1, V1)` for criteria. Follow the frontmatter with an H1 carrying the ID, title, and part where applicable, then these sections.

- **Goal** — State the current behavior, the intended observable change and how it advances the relevant vision goal when available. Include all binding constraints needed to implement it inline, even when linked by ADR ID. Keep rationale, option comparisons, and project history out of the plan. Each part must be usable with the checkout alone, without the conversation, another part, or a lookup in project context documents.
- **Target Files** — Name confirmed paths, identify proposed new paths, and explain each file's responsibility. For existing files, inspect the relevant code and describe the exact area or contract to change. Do not present guessed paths or unverified current behavior as facts.
- **Non-Goals** — List plausible work deliberately outside the current scope.
- **Test Spec** — Specify the tests to write and run before production edits, using the case format below.
- **Implementation Steps** — Give numbered edits in execution order, using the instructions below.
- **Verification** - Define each V check from project instructions and tooling, including working directory, prerequisites, phase, command, expected exit code, case counts or IDs, allowed skips, artifacts and failure action. Include applicable full suite, static, build and audit checks. State unavailable checks and manual evidence explicitly.
- **Acceptance Criteria** — Give each observable requirement a checkbox ID (`AC1`, etc.), a pass/fail condition, and the corresponding test and step IDs. Include final regression, build, and static checks as applicable. For anything that cannot be automated, explain the limitation and give exact setup, manual actions, and expected observations.

### Test Spec detail

Inspect nearby tests, fixtures, runner configuration, and project scripts. Give the working directory, prerequisites, exact focused and full check commands, and expected outcomes. Distinguish verified commands from proposed commands for new targets. Reuse shared setup within the plan. Cover success, boundaries on both sides of a limit, invalid inputs, dependency failures, and preserved behavior wherever applicable.

For each case or parameter row, specify:

1. **Identity and coverage** — Assign a test ID (`T1`, etc.), criterion ID, test path, suite, test name, level, and the specific behavior or regression it detects. Identify tests to add, extend, or keep passing.
2. **Arrange and act** — Give literal fixture values and initial state, controlled clock or randomness, stub responses or failures, isolation and cleanup as needed. Name the exact interface and show the call, request, or ordered user actions with concrete inputs.
3. **Assert** — For each condition write the actual expression, matcher, and exact expected value or precise invariant in the project's assertion syntax where available. Include relevant return values, error types and fields, persisted state, emitted events, call arguments and counts, and effects that must **not** occur. Derive expectations from the contract independently of production logic.
4. **Red** — Predict the failing assertion and cause for pending behavior. Mark existing behavior expected to stay green. Identify missing entry points that block observing the assertion and the step after which to rerun it. Setup, discovery, and import failures do not prove the intended Red.

### Implementation step detail

Start with `create-test` for the entire Test Spec and independent `test-review` against this plan. For `implement-plan`, plan the smallest ordered production edits that turn the specified failures green. For each step (`S1`, etc.):

1. State existing and required behavior, exact repository-relative path, operation (create/update/remove), protected boundaries and stop conditions for mismatches. Name the existing symbol or insertion point, and exact new or changed signature, types, defaults, imports, dependencies, and callers as applicable. Identify existing helpers to reuse by name and path.
2. Walk through the code in execution order. Specify each branch predicate, validation precedence, field mapping, transformation, state transition, side effect and its timing, failure propagation or rollback, and exact output where relevant. Include wiring through the entry point and downstream consumers. Use concrete code snippets or branch-by-branch pseudocode wherever prose leaves room for different implementations.
3. Link the affected test IDs and give the focused rerun command or reference a command defined in this part. State which assertions should now pass, which remain pending until later steps, and what must stay green. Specify any required refactoring after green and the checks to rerun afterward.

Where a working pattern helps, include a Reference Implementation with verified path and symbol, what to reuse and what to exclude. Specify failure handling for each step and reference its V checks.

For example, replace “validate the limit and test edge cases” with this level of detail, adapted to the actual repository:

- `T1 / AC1` — In `tests/test_export.py::test_exact_limit`, pass `["A", "B"]` to `export_titles(titles, limit=2, writer=writer)` with a fresh mock writer. Assert `writer.write.assert_called_once_with("A\nB")`. Existing behavior stays green.
- `T2 / AC2` — In the same file, `test_over_limit` uses a fresh mock and `["A", "B", "C"]` with the same call. Capture `ValueError` with `pytest.raises`, assert `str(exc.value) == "too many titles"` and `writer.write.assert_not_called()`. Expect Red at `pytest.raises` because the current function writes all three titles.
- `S1` — In `src/export.py`, insert `if len(titles) > limit: raise ValueError("too many titles")` at the start of `export_titles`, before joining titles or calling the writer. Keep the existing write path unchanged. From the repository root run `python -m pytest tests/test_export.py -k "exact_limit or over_limit"`. T2 turns green and T1 stays green.

## Record architectural decisions

Only strong planning workflows and the single-model bug-fix workflow may write ADRs. Assess reversal cost, whether the choice would be hard to understand without context, and concrete trade-offs. Record an ADR when all three apply or project rules require one. Skip routine edits. Evaluate agreed material changes to data models, architecture, dependencies or services, authentication or authorization, state management, and API contracts. Keep `decision_ids: []` if no ADR applies. Use existing relevant ADR IDs for unchanged decisions.

For each new ADR, append a record to `.taha/.ai/decisions.json`. If missing, initialize it with `{"version": 1, "decisions": []}` before adding the record. Preserve unrelated entries. Include these fields.

- `id` uses the next unused `ADR-NNN` ID. `date` is the decision date in `YYYY-MM-DD` format.
- `status` is `accepted` for the agreed decision and `superseded_by` is `null`.
- `title` names the choice. `problem` describes the context, relevant vision goals, constraints, and prior ADR IDs that influenced it. `decision` states the binding rule, where it applies, and any exceptions.
- `rationale` explains which evidence and criteria favored this choice, what costs or risks were accepted, and what change in assumptions would justify reconsideration. For a replacement, explain what changed since the prior ADR and why its rule no longer fits.
- `alternatives_considered` is a string array. For each real alternative, including the status quo where viable, record its benefit and the specific reason it lost against the same criteria. Do not invent deliberations.
- `affected_areas` is a string array naming the components and contracts future changes should check for conflicts. `plan_ids` is an array of quoted work IDs.

When replacing an existing decision, keep the old record and set its `status` to `superseded` and `superseded_by` to the new ID. Add the new ID to each affected plan part's `decision_ids`, and list the shared work ID once in the new ADR's `plan_ids`. Check the existing JSON before updating it. Surface invalid data without replacing it.

## Finish

Include cross-part integration criteria and checks in split plans. Resolve scripts relative to this skill directory. Run `python ../scripts/validate_plan.py <plan-path>` for each saved part and `python ../scripts/validate_decisions.py <decisions-path>` when present. Check plan-to-ADR links manually. Resolve structural errors before handoff. Report the mode, changed and preserved behavior, plan paths, any new ADR IDs, and relevant missing context. Leave the final feasibility check to a separate `plan-review` request.
