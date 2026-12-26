# Selecting a plan in V1

The user invokes one phase per session and manages transitions. Use the current checkout. Never require earlier conversations, review receipts or execution state. Do not start another phase.

- Resolve a bare filename exactly under `.taha/.ai/plans/` at the target Git root. Select only that file, even if siblings share its work ID. Read siblings only for relevant prerequisites and integration contracts. Never substitute another file for a missing filename.
- Also accept supplied plan text, an explicit path or an unambiguous ID or slug. An explicit whole-work review may span parts. Before editing a multi-part work, require the specific file.
- A step ID such as `S2` or an unambiguous description narrows the phase to that step, its linked tests, criteria and checks due at that point. Inspect prerequisites without performing other steps. Respect expected intermediate results. Never claim whole-plan completion from a step result.
- With no step selection, review the named file. For edits spanning multiple steps with distinct work, request the step unless the user explicitly asks for all steps or all tests.
- For missing or ambiguous targets return `STATUS: BLOCKED` and identify the needed selection. Never guess. Before editing, verify the selected step's prerequisites against the checkout. Report missing prerequisites without implementing them.
