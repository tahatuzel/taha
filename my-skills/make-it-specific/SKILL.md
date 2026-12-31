---
name: make-it-specific
description: Plan a new feature or refactor, update the intended behavior of an existing feature, or amend a plan after a blocker or review. Use before test writing and implementation.
---

# Make It Specific

Read private project guidance in `.taha/.ai/AGENTS.md` when present alongside applicable repository instructions.

Produce an implementation plan under `.taha/.ai/plans/` and record agreed architectural decisions. Use English for documents and communication. Plan test-first work. The user invokes each phase separately. Leave execution readiness to `plan-review`, test creation and execution to later phases.

## Establish the specification

1. Read the request and applicable project instructions. Read the relevant parts of `.taha/.ai/repo_map.md`, `vision.md`, `glossary.md`, and `decisions.json` when present. Inspect the current working tree, including pending changes, affected entry points and existing tests. Use the repository map for navigation. Establish the gap between current behavior and the relevant vision phase, then apply the active decisions to scope this plan. Note missing context in the handoff when it affects the plan and continue from the request and available evidence.
2. Identify contradictions with the vision, accepted ADRs, or the current contract. Resolve questions the repository can answer. Ask the user about every unresolved choice that could change what is built or how its correctness is judged, including scope, behavior, data, interfaces, errors, compatibility, and acceptance. Use concrete scenarios for edge cases. Offer a recommendation and its trade-off when useful, and ask dependent questions after their prerequisites are settled.
3. Record agreed behavior, interfaces, errors and expected outcomes. Resolve repository facts from source. Ask for any material decision that remains open. A complete request can proceed without an extra approval round.

Keep project direction in `vision.md` and the history of choices, alternatives, and trade-offs in `decisions.json`. Compare each proposed choice with the vision and accepted decisions covering the same behavior or affected areas. Follow supersession links to the current decision. If a conflict remains, show the specific commitments in conflict and settle it with the user before planning. Never silently override a decision.

## Choose the planning mode

Search existing plans by ID, slug, title and affected paths. Check decisions linked through decision_ids and plan_ids. Choose the mode from the request and checkout. Route defects against confirmed intent to `bug-fix` and approved production execution to `implement-plan`.

- **Create** a new plan for a new capability or independent refactor.
- **Update** an existing feature when its intended behavior changes. Compare current and requested contracts through affected callers, tests and stored data. Specify compatibility, any approved migration, changed expectations and unchanged regression cases. Revise a matching active part in place. For completed or archived work, preserve the historical plan and reference it in the new plan's Goal. If no plan exists, create one from the observed baseline.
- **Amend** an active plan after a blocker or review. Inspect the actual diff, report, failing command and current signatures. Resolve the missing decision and identify the precise restart point.

For in-place amendments preserve the work ID, part, created_at, completed work and stable case IDs. Refresh updated_at, reset the affected part to draft and record changed assumptions, affected downstream parts, restart step and required reruns. The user manages subsequent reviews.

## Write the plan

Write one mission per new plan file. A mission delivers one independently testable outcome through one local production step (`S1`). Split separately deliverable outcomes into sibling files even when they touch the same component. Keep all edits needed for one outcome together across layers. Respect existing module and service boundaries. Plan one test-first cycle across the entire work ID. Write all T cases across all files, then review them together, then implement S missions in dependency order with independent missions in parallel. Never interleave test creation and production by mission.

Design every test for writing and review up front. Define each baseline against the state immediately before its own step, after declared prerequisites pass. For dependent cases name the prerequisite, readiness check and affected T/V in Test Spec. Isolate imports and setup so pending dependencies cannot break other checks. Follow the [deferred check rules](../plan-scope.md#deferred-checks). Schedule full-suite Green after all missions.

- Give each mission a distinct action-oriented title. In Goal, state its outcome, owned files or symbols, inputs, outputs and failure contract. List prerequisite sibling filenames with observable readiness checks and identify siblings safe to run in parallel. Part numbers identify files, not execution order. Check sibling dependencies for cycles. Give each shared edit one owner. Specify shared test fixtures, helpers and adapters once, with paths, signatures, setup, cleanup and consumers. Schedule them before all cases in the initial test batch. For a shared production contract specify its signature now and name the mission that delivers it. Order parts that still share writes or mutable test state.
- Under S1, list the edits in order. Link as many tests, checks and criteria as the mission needs. All local checks must be achievable without future missions. Preserve existing multi-step plans on amendment and put new missions in separate files.
- When integration needs its own production change, give it a separate mission. Otherwise assign integration checks to the mission that completes the behavior. For example, after a shared export interface is ready, CSV and JSON exporters can proceed in parallel in separate files. A final part registers both and tests format selection.

Keep the work ID and slug across parts, using files such as `003-export-part-1.md` and `003-export-part-2.md` with `part_no` values `"1/2"` and `"2/2"`.

For a new plan, choose the next unused numeric work ID after inspecting existing plans and request files. Use at least three digits and a lowercase kebab-case slug. Keep the ID as a quoted string. Save a single-part plan as `.taha/.ai/plans/{id}-{slug}.md` with `part_no: "1/1"`. Avoid overwriting existing plans.

Save the original user request verbatim in UTF-8 at `.taha/.ai/plans/{id}-request.txt` before drafting the solution. Preserve its language, formatting and examples. Compare the saved text with the user message. Never persist secrets. If the source is missing or unsafe to store, request a safe original and stop. Share one file across all parts. Never overwrite it on updates or amendments. For older work recover missing text only from a user-supplied original. Record later agreed changes separately in Goal, identifying any superseded requirements.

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

Use quoted JSON strings and inline arrays as shown. List other prerequisite work IDs in depends_on, e.g. ["002"]. Reject missing, cyclic and self dependencies. Use actual dates. The user manages lifecycle status manually. Use `draft` for new plans, `in_progress` during execution, `completed` after a READY review and `archived` when retired.

Assign local IDs anew for each part based on its actual cases and checks. Never copy sample commands or assume a particular stack. Use unique IDs per part. Start each test, production step and check with a heading like `### T1 - Title`, `### S1 - Title` or `### V1 - Title`. Use `- [ ] AC1 - condition (T1, S1, V1)` for criteria. Follow the frontmatter with an H1 carrying the ID, title, and part where applicable, then these sections.

- **Goal** - Reference the request filename and separate agreed clarifications from technical choices. Describe the current and intended behavior, required starting conditions and invariants. Include binding constraints inline, even when linked by ADR ID. Keep rationale and project history in the ADR.
- **Target Files** — Name confirmed paths, identify proposed new paths, and explain each file's responsibility. For existing files, inspect the relevant code and describe the exact area or contract to change. Do not present guessed paths or unverified current behavior as facts.
- **Non-Goals** — List plausible work deliberately outside the current scope.
- **Test Spec** — Specify all tests up front and when each can run, using the case format below.
- **Implementation Steps** — Use a single `### S1 - Title` heading with numbered edits in execution order.
- **Verification** - Define each V check from project instructions and tooling, including working directory, prerequisites, phase, command, expected exit code, case counts or IDs, allowed skips, artifacts and failure action. Include applicable full suite, static, build and audit checks. State unavailable checks and manual evidence explicitly.
- **Acceptance Criteria** - Give each observable requirement a checkbox ID (`AC1`, etc.), a pass/fail condition and at least one defined V ID on the checkbox line. Include relevant T and S IDs. For manual criteria define a V check with setup, actions and observable results. Explain why automation is unavailable.

Read [verification specifications](../verification.md) and include one JSON block per V. For each automated V declare test_files and the explicit transition, red_to_green for changed behavior or green_to_green for preserved behavior. Use the application checks discovered by `$learn` when available. Plan each S as a vertical slice from a callable entry point to an observable outcome, including all necessary layers. Give each slice its own focused check. Combine scaffolding with the behavior that proves it. For a new entry point, plan an executable assertion through an existing boundary or a deliberate presence assertion before edits. Require a meaningful baseline by the start of the owning step. A presence assertion must be followed by checks of the required behavior once the entry point exists.

### File layout by flow

Resolve design decisions during planning. Each part must be executable from that part, its declared prerequisites and the repository without relying on chat history or asking the implementer to choose between designs. Use the existing Target Files, Test Spec and S1 sections to record these decisions.

Map independent flows to separate production files under the relevant feature directory. Define how they exchange data through small, explicit contracts. Keep related steps together. Reuse existing modules and plan a shared helper only for genuinely repeated behavior.

Trace each flow from entry point to result before assigning files. In Target Files, give each rule and side effect one owner. In S1, order edits by dependency and name the caller, callee and data passed at each boundary. Specify which decisions stay local to a flow and which existing behavior must remain untouched. Avoid new layers that only forward calls.

For example, if CSV and JSON exports share a title limit, assign the check once to the existing export entry point before dispatch. Put formatting in separate CSV and JSON modules. Specify that each formatter receives validated titles and returns text, and that only the entry point calls the writer. Test the limit and absence of writes on failure at the entry point, and format-specific output in each formatter's suite.

For multi-flow plans, group tests under `tests/<feature>/` or the project's equivalent. Give each independent flow its own discoverable file, such as `tests/export/test_csv.py` and `tests/export/test_json.py`. Group variants of one behavior in the same file. Ensure each file can run independently and use consistent paths in Target Files, T cases, V `test_files` and focused commands.

### Test Spec detail

Inspect nearby tests, fixtures, runner configuration, and project scripts. Give the working directory, prerequisites, exact focused and full check commands, and expected outcomes. Distinguish verified commands from proposed commands for new targets. Reuse shared setup within the plan. Cover success, boundaries on both sides of a limit, invalid inputs, dependency failures, and preserved behavior wherever applicable.

For each case or parameter row, specify:

1. **Identity and coverage** — Assign a test ID (`T1`, etc.), criterion ID, test path, suite, test name, level, and the specific behavior or regression it detects. Identify tests to add, extend, or keep passing.
2. **Arrange and act** — Give literal fixture values and initial state, controlled clock or randomness, stub responses or failures, isolation and cleanup as needed. Specify the exact signature or request contract, including any planned entry point. Name the exact interface and show the call, request, or ordered user actions with concrete inputs.
3. **Assert** — For each condition write the actual expression, matcher, and exact expected value or precise invariant in the project's assertion syntax where available. Include relevant return values, error types and fields, persisted state, emitted events, call arguments and counts, and effects that must **not** occur. Derive expectations from the contract independently of production logic.
4. **Red** — Predict the failing assertion and cause for pending behavior. Mark existing behavior expected to stay green. Resolve missing entry points in the test design. Setup, discovery, and import failures do not prove the intended Red.

Before saving, walk through writing all fixtures and then every test across all parts, including integration tests, without changing production. Separate dependencies needed to write each case from those needed only to run it. Mark each case ready or identify the declared production prerequisite and exact step where its baseline is due. Check the combined Test Spec against each required observable outcome, including preserved behavior. Record the result in the relevant T cases so a fresh `create-test` or `test-review` session can use the same design without inventing scenarios.

- For each outcome identify a concrete violation, the input that exposes it and the assertion that would fail. Reuse an existing case by name when it already detects the violation. Add a case only for an uncovered requirement.
- Check that setup reaches the intended branch and that a stub does not supply the result under test. For required side effects and forbidden effects specify how to observe them. For example, if invalid input must raise without writing, an exception assertion alone allows a write before raising. Specify the writer spy and zero-call assertion too.
- Walk through the proposed cases together. A correct implementation must pass them without relying on unspecified internals. Resolve missing assertions, conflicting expectations and fixture gaps in the plan before handoff. Leave implementation preferences and unrelated edge cases out of the acceptance criteria.

### Implementation step detail

Map each step to the cases to create and review before its production edits. Specify the required starting state, checks due at this step and checks deferred until integration. For `implement-plan`, plan the smallest ordered production edits that turn the specified failures green. For each step (`S1`, etc.):

1. State existing and required behavior, exact repository-relative path, operation (create/update/remove), protected boundaries and stop conditions for mismatches. Name the existing symbol or insertion point, and exact new or changed signature, types, defaults, imports, dependencies, and callers as applicable. Identify existing helpers to reuse by name and path.
2. Walk through the code in execution order. Specify each branch predicate, validation precedence, field mapping, transformation, state transition, side effect and its timing, failure propagation or rollback, and exact output where relevant. Include wiring through the entry point and downstream consumers. Use concrete code snippets or branch-by-branch pseudocode wherever prose leaves room for different implementations.
3. Link the affected test IDs and give the focused rerun command or reference a command defined in this part. State which assertions should now pass, and what must stay green. Specify any required refactoring after green and the checks to rerun afterward.

Where a working pattern helps, include a Reference Implementation with verified path and symbol, what to reuse and what to exclude. Specify failure handling for each step and reference its V checks.

For example, replace “validate the limit and test edge cases” with this level of detail, adapted to the actual repository:

- `T1 / AC1` — In `tests/test_export.py::test_exact_limit`, pass `["A", "B"]` to `export_titles(titles, limit=2, writer=writer)` with a fresh mock writer. Assert `writer.write.assert_called_once_with("A\nB")`. Existing behavior stays green.
- `T2 / AC2` — In the same file, `test_over_limit` uses a fresh mock and `["A", "B", "C"]` with the same call. Capture `ValueError` with `pytest.raises`, assert `str(exc.value) == "too many titles"` and `writer.write.assert_not_called()`. Expect Red at `pytest.raises` because the current function writes all three titles.
- `S1` — In `src/export.py`, insert `if len(titles) > limit: raise ValueError("too many titles")` at the start of `export_titles`, before joining titles or calling the writer. Keep the existing write path unchanged. From the repository root run `python -m pytest tests/test_export.py -k "exact_limit or over_limit"`. T2 turns green and T1 stays green.

## Record architectural decisions

Only `make-it-specific` and `bug-fix` may write ADRs. Assess reversal cost, missing context and concrete trade-offs. Record an ADR when all three apply or project rules require one. Skip routine edits. Evaluate agreed material changes to architecture, data, dependencies, services, authentication, authorization, state management and API contracts. Use existing relevant ADR IDs for unchanged decisions and `decision_ids: []` when none apply.

For each new ADR, append a record to `.taha/.ai/decisions.json`. If missing, initialize it with `{"version": 1, "decisions": []}` before adding the record. Preserve unrelated entries. Include these fields.

- `id` uses the next unused `ADR-NNN` ID. `date` is the decision date in `YYYY-MM-DD` format.
- `status` is `accepted` for the agreed decision and `superseded_by` is `null`.
- `title` names the choice. `problem` describes the context, relevant vision goals, constraints, and prior ADR IDs that influenced it. `decision` states the binding rule, where it applies, and any exceptions.
- `rationale` explains which evidence and criteria favored this choice, what costs or risks were accepted, and what change in assumptions would justify reconsideration. For a replacement, explain what changed since the prior ADR and why its rule no longer fits.
- `alternatives_considered` is a string array. For each real alternative, including the status quo where viable, record its benefit and the specific reason it lost against the same criteria. Do not invent deliberations.
- `affected_areas` is a string array naming the components and contracts future changes should check for conflicts. `plan_ids` is an array of quoted work IDs.

When replacing an existing decision, keep the old record and set its `status` to `superseded` and `superseded_by` to the new ID. Add the new ID to each affected plan part's `decision_ids`, and list the shared work ID once in the new ADR's `plan_ids`. Check the existing JSON before updating it. Surface invalid data without replacing it.

## Finish

Read each part in isolation as the implementer. Trace a success case and each distinct failure path through the named symbols to the planned assertions. Check that shared signatures agree across parts, every required edit has an owner, and no step depends on an undeclared future change. Replace vague directions such as “extract common logic as needed” with a concrete decision or remove the unnecessary work.

Include integration criteria and checks for split plans. Run scripts from the target Git root. Run `python .taha/scripts/validate_plan.py --single-mission <plan-path>` for each saved part (omit the flag only for an existing multi-step plan) and `python .taha/scripts/validate_decisions.py <decisions-path>` when present. Check plan-to-ADR links manually. Resolve structural errors before handoff.

Start the final report with `STATUS: PLANNED` after saving and validating, or `STATUS: BLOCKED` if unable to finish. Report mode, changed and preserved behavior, exact plan and request filenames, each mission's prerequisites and parallel execution groups, step IDs, ADR IDs and any unresolved issue. After validation, suggest `$plan-review <filename>.md work` for the complete set. Leave invocation to the user.
