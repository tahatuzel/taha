# Skill package

This package contains installable skill folders and two coordinator references for target projects.

## Package layout

- `<skill-name>/SKILL.md` contains one installable skill. Keep the folder name as the skill name.
- `target-project-AGENTS.md` is a copyable routing and coordinator-rules template.
- `references/task-record-template.md` is the starting point for one bug or feature task record.

## Install in a target project

Set `$sourceSkills` to the absolute path of this package's `my-skills` folder, and set `$targetProject` to the target repository root. The command copies every direct child folder that contains a `SKILL.md` into the matching target path. It skips existing skill folders and warns, so review and merge an existing skill by hand.

```powershell
$sourceSkills = 'C:\path\to\skill-package\my-skills'
$targetProject = 'C:\path\to\target-project'
$targetSkills = Join-Path $targetProject '.agents\skills'

New-Item -ItemType Directory -Force -Path $targetSkills | Out-Null
Get-ChildItem -LiteralPath $sourceSkills -Directory |
    Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') } |
    ForEach-Object {
        $destination = Join-Path $targetSkills $_.Name
        if (Test-Path -LiteralPath $destination) {
            Write-Warning "Skipped existing skill folder. Compare and merge it manually: $destination"
        } else {
            Copy-Item -LiteralPath $_.FullName -Destination $destination -Recurse
        }
    }
```

The result for each skill is `<target-project>/.agents/skills/<skill-name>/SKILL.md`. Copy the full folder so any skill references remain beside `SKILL.md`.

Merge `target-project-AGENTS.md` into the target project's `AGENTS.md`. If the target has no `AGENTS.md`, copy the template as its starting file. If one exists, add or reconcile the routing and coordinator sections without replacing existing project rules. Keep more specific project rules and user instructions intact, and resolve any conflict before using the workflow.

When the target adopts task records, copy `references/task-record-template.md` to `<target-project>/.taha/.ai/task-record-template.md` if that path does not already contain a maintained template. Create each record at `<target-project>/.taha/.ai/tasks/<task-id>.md`. Preserve an existing template and merge changes by hand. The planner treats personal `.taha/` files as local state outside version control; follow the target project's established privacy and ignore rules.

## Check the installation

- Confirm each selected skill is at `.agents/skills/<skill-name>/SKILL.md` in the target project.
- Confirm the target `AGENTS.md` still contains its original rules and points to installed skill names.
- Confirm the task template is available before creating task records.
- Use a task record to check that routing, RED approval, GREEN evidence, independent review, and closure are recorded for a bug or feature.
