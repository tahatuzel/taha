---
name: small-change
description: Use when a requested edit is clear, low-impact, and limited to visible text or a local visual style with no behavior, data, or access changes.
---

# Small change

Handle a precise, low-impact presentation edit directly as the coordinator. Examples include correcting a typo, changing a button label, or adjusting a local color or spacing value.

## Check the scope

Use this path only when the requested result and target are clear and the edit changes presentation alone. A short diff is not automatically low-impact: a one-line change to behavior, data, access, or permissions is outside this path.

- Existing behavior that contradicts the request belongs in `bug-fix`.
- Requested new or changed behavior belongs in `new-feature`.
- An unclear target, wording, or intended result needs specification through `make-it-spesifik` before editing.
- A style change that affects visibility, interaction, keyboard use, accessibility, or responsive behavior is outside this path; specify and route it as a behavior or feature change.

If inspection shows the task crosses one of these boundaries, stop without editing and hand it to the matching flow. Do not guess to keep it small.

## Make and check the edit

1. Read the applicable project guidance and the target in context. Locate the exact text or style property the user identified.
2. Inspect `git status` and the existing diff before editing. Keep pre-existing user changes intact.
3. Make only the requested text or local style change. Preserve nearby structure and conventions; skip cleanup, reformatting, and unrelated edits.
4. Inspect the final diff and status. Confirm the requested result is present, only intended lines changed, and pre-existing changes remain untouched.

This flow uses no subagent, test writing, or test execution. Close the task after the diff check and briefly report the changed file and what was verified.
