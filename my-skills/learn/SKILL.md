---
name: learn
description: Use when a repository map is missing or stale for structural work, when an index is requested, when closing a bug fix or new feature that changed indexed source, or when project instructions require refreshing a missing or stale map before any lookup.
---

# Learn

Maintain `.taha/.ai/repo_map.md` as a compact, source-grounded index for finding code and understanding verified relationships. This is a Markdown index, not the visual HTML guide produced by `mapper`.

## When to use

- Build the initial index when requested or when structural work needs a missing map.
- Refresh an index that is stale or incomplete before relying on it for a structural question.
- At bug-fix or new-feature closure, update entries affected by the completed change.
- For a standalone file or symbol lookup, follow the target project's `AGENTS.md`: with a current map, search source directly without refreshing; if the map is missing or stale and project instructions require `learn` first, refresh it before answering with targeted source search.
- For `.taha/map.html`, use `mapper` instead.

## Workflow

1. Establish the target repository root. Read its applicable project instructions, the current map if present, and relevant project context. Treat `decisions.jsonl` as read-only. Determine the eligible source scope from project guidance and layout. By default, include tracked source and unignored new source; exclude VCS, dependencies, generated/build/cache output, local work files, and research copies.
2. Check freshness against the actual working tree, not only the last commit. When Git is available, inspect `git status --short` and compare the map's path inventory with the current eligible files. Account for staged and unstaged edits, untracked additions, deletions, and renames. Reuse an extraction only when a reliable per-file baseline confirms its content is unchanged; if the map has no such baseline, inspect that file rather than guessing. Record compact per-file content fingerprints and the extraction method/version in the map so later refreshes can distinguish unchanged files and invalidate entries when the method changes.
3. Create or update the existing Markdown structure. Keep paths, responsibilities, useful symbols, and source locations concise. Re-extract only new or changed eligible files and entries without a reliable baseline; retain verified unchanged entries. Treat a rename as removal of the old path and addition of the new path. Reuse a moved file's extraction only if its content matches, update every path reference, and recheck relationships affected by the move.
4. Ground relationships in source. Separate directly supported relationships from inferences, cite relevant paths and symbols or locations, and label dynamic or unresolved links as unresolved. An import shows a dependency; import frequency does not establish verified call flow.
5. Check that indexed paths exist, removed paths and references are gone, and refreshed entries point to current source. If any refresh cannot complete, preserve useful prior content but mark the map **stale**, identify the incomplete paths and reason, and do not present it as current. For the immediate question, continue with direct source inspection where possible.

Report the map path, scope or coverage gaps, and whether the refresh is current or stale. Do not create `.taha/map.html` in this skill.
