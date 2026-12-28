---
name: create-vision
description: Define or revise a project's long-term roadmap and vision in .taha/.ai/vision.md. Use when the user wants to clarify the product's purpose, audience, MVP, or long-term scope. Exclude single-feature plans and implementation requests.
---

# Create Vision

Read private project guidance in `.taha/.ai/AGENTS.md` when present alongside applicable repository instructions.

Agree on the direction and boundaries of the whole project with the user. Use English for all user communication. Write the vision and glossary entries in English.

## Establish the baseline

At the target project root, read `.taha/.ai/vision.md`, `.taha/.ai/repo_map.md`, and `.taha/.ai/glossary.md` when present. Preserve existing commitments and terminology. Confirm any repository facts that materially affect the draft and distinguish current behavior from future goals. Continue with the user's context when files are missing. Keep v1 skill invocation manual.

## Discuss and propose

Ask focused questions about unresolved choices. Cover the problem and desired outcome, target users and their main use cases, MVP capabilities and later phases, explicit non-goals, and technical or UX constraints. Skip questions already answered by the user or confirmed by project evidence. Where a boundary is unclear, ask about a concrete scenario that would change what belongs in scope. Label inferred choices as proposals.

Present the proposed vision in chat once material choices are clear. For a revision, show the proposed changes against the existing vision. Include any glossary additions and ask the user to approve the proposed content. Incorporate feedback and obtain approval before editing either file. Keep the proposal in chat while approval is pending.

## Save the approved vision

Write `.taha/.ai/vision.md` with the title `# Project Vision — <Project Name>`, a `Last Updated` date in `YYYY-MM-DD` format, and a `Status` compatible with `Draft`, `Active`, or `Revised`. Use `Active` for the first approved vision and `Revised` for an approved update.

Organize the document into five sections.

- **Purpose and Problem.** State who faces the problem and the outcome the project enables.
- **Target Users and Use Cases.** Pair each audience with its key tasks.
- **Core Features (Scope).** Group capability checklists under **Phase 1 (MVP)** and **Future Phases**. Describe the desired outcome of each phase and order later capabilities by agreed priorities and dependencies. Keep undecided sequencing explicit. Leave detailed feature plans to `make-it-specific`.
- **Non-Goals.** Name plausible requests outside the project's scope.
- **Technical and UX Principles.** Record agreed constraints and concrete principles that can guide future decisions.

If the discussion introduced approved project-specific terms, append their entries to `.taha/.ai/glossary.md`. Create the glossary if needed with the columns `Term`, `Code Equivalent / Symbol`, and `Description`. Use a symbol or path where a mapping exists and preserve unrelated entries.

Keep the discussion in chat and limit edits to the vision and any approved glossary additions. Check that the saved text matches the approved scope and report the resulting paths.
