# AGENTS.md

These defaults apply across repositories. Follow the user's explicit instructions and the applicable repository `AGENTS.md` for project-specific requirements.

## Communication

- Use English for all user communication. Lead with the result, decision, or blocker. Use direct language, full sentences, and established technical terms.
- Preserve exact commands, paths, identifiers, and relevant error text. Include the context and preconditions needed to act on them. Redact credentials and sensitive data.
- Give brief progress updates when findings change the approach, scope, or expected outcome. Ask focused questions when repository evidence cannot resolve a decision that materially affects the task.
- In the final report, summarize what changed, the checks actually run and their outcomes, and any unresolved limitations.

## Project context

- Before substantial work, check the target repository root for private guidance in `.taha/.ai/AGENTS.md`, `.taha/.ai/repo_map.md`, `.taha/.ai/vision.md`, and `.taha/.ai/decisions.json`.
- Read `repo_map.md` first when available. Use it to locate relevant files and symbols, then confirm them in the current tree.
- Read the relevant sections of `vision.md` for product scope and `decisions.json` for architectural constraints. Consult `.taha/.ai/glossary.md` for unfamiliar domain terms and the relevant file in `.taha/.ai/plans/` for task requirements.
- If a context file is missing, continue with the user request and current repository evidence. Use the local knowledge guide when available.

## Manual workflows

Follow the user's selected workflow. Each step is user-invoked. Advance after successful checks or a positive review verdict for the same scope. Resolve blockers before continuing. Preserve verdict-only reports.

- Initial setup: `$learn` then `$create-vision`.
- Large feature: `$make-it-specific` -> `$plan-review` -> `$create-test` -> `$test-review` -> `$implement-plan` -> `$review` -> `$commit`.
- Small change: `$small-change` -> `$review` -> `$commit`.
- Bug fix: `$bug-fix` -> `$review` -> `$commit`.
- Major upstream changes: after the user's `git pull`, run `$learn` on request.

`$learn` reconciles the whole repository. `$commit` updates guidance for the selected diff and regenerates the map directly before committing. No separate map refresh is needed in the normal workflow.

## Code changes

- Make the smallest complete change that satisfies the request. Preserve unrelated behavior and user edits.
- Trace the normal entry points and affected callers before changing behavior. Account for existing data, boundary inputs, and failure paths that the change can affect.
- Prefer a fitting repository convention or existing helper. Then consider the standard library, platform features, and dependencies already in use before adding code or dependencies.
- Get explicit user approval before adding any dependency. Explain why it is needed. After approval, follow the project's package manager and lockfile conventions.
- For frontend work, start with existing components, design tokens, utility classes, and shared styles. Add scoped custom CSS only when those options cannot express the required layout or behavior.
- Keep functions small and focused on one responsibility. Use early returns for guard conditions when they make the main path clearer.
- Extract shared logic when callers share the same responsibility and the result is easier to read. Add options and abstractions only when the current task needs them.
- Fix the cause at the layer that owns the behavior. Handle errors when recovery is possible. Otherwise, propagate them with enough context to diagnose the failure. Keep secrets out of errors, logs, and source files.
- Preserve input validation at trust boundaries and applicable security, accessibility, and data integrity guarantees.
- Use comments to explain non-obvious reasons or constraints. Update documentation affected by the change and preserve unrelated comments.

## Workflow and verification

- Inspect the working tree and relevant source, tests, and configuration before editing. Keep the diff scoped to the request.
- Ask before introducing migrations, breaking public APIs, making major architectural changes, or taking destructive actions unless the request already authorizes the action.
- Stage, commit, push, or rewrite Git history only when the user explicitly asks for that action.
- Use the project's documented verification commands. Start with the smallest check that exercises the affected behavior. Use broader checks when the change crosses boundaries or the project requires them.
- Add targeted regression coverage when required or when existing tests miss a material failure case. Inspect the final diff for unrelated edits, exposed secrets, and debug artifacts.
