---
name: create-test
description: "Use when a coordinator assigns a bug fix or feature with a recorded user request and acceptance criteria, and a test-only change must be prepared before implementation."
---

# Create Test

Prepare the smallest test-only change that expresses one assigned behavior. The test author supplies the test diff, focused command, and predicted failure; the coordinator owns the RED gate. Application code stays unchanged until the coordinator confirms the test diff and independently verifies the expected failure.

## Inputs

Use the task brief as the source of truth. Read the original user request, the assigned task and its acceptance criteria, and the relevant repository map, decisions, and domain terms when provided. Resolve file paths and test conventions from the repository. If the expected behavior is materially ambiguous or conflicts with an active decision, stop and report the specific gap to the coordinator; do not invent product behavior.

## Workflow

1. **Inspect the baseline.** Check the working tree for existing changes. Find the project's test command, runner configuration, nearest tests, fixtures, and the behavior's public boundary. Read only the relevant source and neighboring tests. Preserve unrelated work.
2. **Name the behavior.** Before writing, state which observable result should change and what incorrect or missing behavior the test will catch. Use the acceptance criterion, not assumptions about implementation details.
3. **Write one narrow test.** Follow existing test conventions and use the smallest setup that exercises the real behavior. Keep expected values independently derived. Prefer a real component; mock only a slow or external dependency when necessary. Add or edit test files only. Do not change application code, test configuration, dependencies, schemas, or runner setup. If the existing test infrastructure cannot express the behavior within that boundary, report the blocker to the coordinator.
4. **Prepare the focused command and predict RED.** Identify the exact command the coordinator should run for the changed test, using the repository's existing test runner. Do not execute tests or builds. Name the specific assertion expected to fail against the unchanged application and why; label this as a prediction, never as an observed result. If no focused command can be established, or setup appears to require changes outside the test-only boundary, report the blocker instead of guessing. If code inspection suggests the behavior already exists or is covered, tell the coordinator without claiming the new test passes. The coordinator runs the command, records the actual result, and handles a passing test or an infrastructure failure before any code agent starts.
5. **Review the diff and hand off.** Confirm the diff contains only the intended test change and no unrelated edits. Send the coordinator the report below. Do not start or dispatch implementation work. The coordinator must review the diff and independently run the focused command against the unchanged application before authorizing a fresh code agent.

## Handoff

Report these fields:

- **Status:** `READY_FOR_COORDINATOR_RED_CHECK`, `NEEDS_CLARIFICATION`, or `BLOCKED`.
- **Behavior and criterion:** identify the single behavior and its acceptance criterion.
- **Test diff:** changed test file paths and a brief description of the assertion.
- **Focused command:** exact existing test command for the changed test; the test author has not run it.
- **Predicted RED:** name the assertion expected to fail on the unchanged implementation and why. This is a prediction, not an observed result.
- **Remaining issue:** state any ambiguity, known runner limitation, or existing coverage that needs coordinator review.

`READY_FOR_COORDINATOR_RED_CHECK` means only that the test-only diff, focused command, and predicted failure are ready for review. The coordinator records the observed result and approves RED only when the unchanged application fails at the expected assertion. A passing result or infrastructure failure is reported as observed by the coordinator and resolved before implementation. No code agent starts before that approval.
