---
name: create-vision
description: "Use when a project's purpose, goals, or scope boundaries are being defined or changed, and the approved vision needs to be written to the target project's .taha/.ai/vision.md after separating source evidence from user decisions."
---

# create-vision

Create a project vision that helps future reviewers accept or reject changes. Keep facts found in sources separate from the user's product decisions; never choose a direction on the user's behalf.

## Workflow

1. **Identify the target project.** Use the current working directory unless the user names another target. Do not treat the repository containing this skill as the vision's target unless the user says so.
2. **Read the available context.** If the target has a `.taha/.ai/` directory, read whichever of these files exist: `vision.md`, `repo_map.md`, `decisions.jsonl`, `glossary.md`, and `current_plan.md`. Also inspect the relevant `AGENTS.md`, README, product documents, source code, and accessible history. If the map may be stale, verify important findings against source files. Missing files are normal during initial setup; do not treat their absence as a blocker.
3. **Separate evidence from decisions.** Keep two short lists while working:
   - **Found in sources:** Goals, users, behavior, and boundaries stated in files, code, or history. Name the relevant file or commit.
   - **User decisions needed:** Choices that the sources cannot answer and that would change the product's direction.
   Do not assume current code behavior is the intended goal, and do not invent unsupported values or objectives. For a new or sparsely documented project, use the available brief and ask the user to resolve the gaps.
4. **Clarify decisions with short scenarios.** Ask only about uncertainties that affect the outcome. Present two plausible options and their consequences through a concrete example, and explain the case for each fairly. For example, if “opening the tool to teams” is under consideration, clarify whether teams are a target audience and which concrete needs that choice includes. Do not ask questions that the code or existing decisions already answer.
5. **Prepare the draft.** State the target user, the need being addressed, and the expected outcome; explicit goals; out-of-scope areas; and positive and negative alignment criteria that can be applied to a real request. Do not turn the vision into a feature list or roadmap. Each criterion should support a judgment that a proposed change aligns, conflicts, or needs a decision. Keep source evidence distinguishable from direction the user has explicitly chosen.
6. **Get approval.** Show the complete draft and any unresolved decisions; ask the user to approve or revise it. Do not treat silence or the initial request as approval. If a vision already exists, make proposed changes visible in the draft and avoid creating a conflicting second vision document.
7. **Write the approved text.** Only after approval, create or update `.taha/.ai/vision.md` in the target project, creating missing parent directories there. If a vision already exists, update it to match the approved text. Do not change `decisions.jsonl` or other context files as part of this task.
8. **Verify the result.** Confirm that the file was saved, matches the approved text, includes goals, out-of-scope areas, and concrete alignment criteria, and contains no placeholders or unresolved assumptions. Report the file path and any open decisions to the user.

## Vision file format

```markdown
# Vision

`{Project}` serves `{target user}` by addressing `{need}` and producing `{expected outcome}`.

## Goals
- {Concrete, user-approved goal}

## Out of scope
- {Concrete area this project will not take on}

## Alignment criteria
- A change aligns if {observable condition}.
- A change conflicts if {condition that violates an observable boundary}.
```

Write criteria as single sentences. If a goal or boundary has not been decided, do not state it as settled in the vision; return it to the user as an open decision.
