---
name: commit
description: Refresh project guidance and the repository map from Git changes, then create a local commit. Use only for an explicit commit request, never for implementation, review or message drafting alone.
---

# Commit

## Select the change

Read applicable instructions. From the target Git root inspect `git status --short`, `git diff`, `git diff --cached`, relevant untracked files and recent commit subjects. Check for conflicts and ongoing Git operations. Respect explicit scope. Otherwise prefer staged changes when present, then the current task if nothing is staged. Clarify ambiguous scope or unrelated staged work before modifying the index. Preserve partial staging and unrelated edits. Stop for unresolved conflicts or an empty request with no changes.

## Refresh project knowledge

1. Review the selected patch including additions, renames and deletions. Follow the [learn guidance](../learn/SKILL.md) and [template](../learn/assets/local-AGENTS.md) to create root AGENTS.md if missing. Otherwise update only affected facts about layout, boundaries, patterns, constraints, setup and checks. Check changed dependencies against setup, moved modules against layout and boundaries, and changed scripts or CI against verification commands. Replace obsolete facts in place. Keep only durable guidance. Omit change history, temporary workarounds and feature-specific details. Preserve manual instructions. Leave accurate guidance unchanged. Do not rewrite plans, vision, glossary or decisions.
   Compare architectural, terminology or scope changes with relevant existing decisions, glossary or vision. Report concrete gaps or conflicts for follow-up without inventing decisions or requiring optional records.

2. Run relevant project checks. Resolve the existing [repo_map.py](../learn/repo_map.py) relative to this skill. Create the output directory if missing. Protect pending user edits to generated output before writing. Run directly from the project root with Python 3.10+.

   ```text
   python "<absolute-path-to-learn/repo_map.py>" . --output .taha/.ai/repo_map.md
   ```

3. Verify the output and inspect its diff, including new files. The script reads the working tree including non-ignored untracked files. Compare staged and working versions of partially staged files, including paths, symbols and imports. Check excluded new files, deletions and renames against the map and guidance. If either output describes changes outside the selected commit or consistency cannot be established, stop before staging those outputs and clarify scope. Never expand the commit to make the map match. Keep ignored local knowledge files local. Stop on generation or verification failures and report the blocker.

## Commit and confirm

Stage only selected changes and relevant non-ignored knowledge updates using explicit paths or selected hunks. Never stage entire partially staged files. Review `git diff --cached --check`, `git diff --cached` and status for scope, secrets and unintended artifacts. Stop if the index differs from the intended change.

Record the reviewed index tree with `git write-tree` and note excluded changes. Use the requested message or summarize the staged change following repository conventions. Run `git commit -m "<message>"` with normal hooks. Never amend, push or bypass failed hooks. Verify with `git show --stat -1` and `git status --short`. Compare `git rev-parse "HEAD^{tree}"` with the recorded tree to confirm the exact files and knowledge updates committed. Compare remaining staged and unstaged changes with the excluded work. Report unexpected hook edits or mismatches without amending or reverting. Report the hash, subject, knowledge updates, checks and remaining changes.
