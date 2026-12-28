# Project Instructions

<!-- Copy this template to .taha/.ai/AGENTS.md in the target repository. Replace bracketed fields with verified project facts. Remove optional entries that do not apply. Mark a missing verification command as "Not configured". Link to the authoritative config or runbook when details already live there. -->

## Stack

- [Application purpose and primary entry point]
- [Required runtimes, tool versions, and where versions are pinned]
- [Framework and package manager, if applicable]
- [Data store and test framework, if applicable]

## Repository Layout

| Path | Responsibility |
| --- | --- |
| `[source directory]` | [Application entry points and core modules] |
| `[test directory]` | [Test suites, fixtures, and test placement] |
| `[configuration directory or files]` | [Build, tooling, or deployment configuration] |

## Project Knowledge

Consult relevant files under `.taha/.ai/` when available. Verify implementation details against current sources.

| File | When to read |
| --- | --- |
| `repo_map.md` | Locate unfamiliar modules, symbols and dependencies. |
| `vision.md` | Check product goals and feature scope. |
| `decisions.json` | Check architectural constraints before changing affected components. |
| `glossary.md` | Resolve unfamiliar domain terms. |
| `plans/` | Follow the selected plan for planned work. |

## Architecture

- [Entry points, data flow, module ownership and integration boundaries]

## Coding Conventions

- [Recurring implementation and testing patterns with representative paths]

## Development Constraints

- [Verified pitfalls, generated files and required companion changes with evidence]

## Project Commands

<!-- Fill these tables once per project. Use exact, non-interactive commands. Keep <file> and <case> as runtime arguments and provide an example below. Duplicate rows for separate services or packages. Use "Not configured" for unavailable checks and "Not applicable" for irrelevant tasks. -->

Read this section first. Use the documented commands directly. Avoid rediscovering them in package scripts, CI or README files on every run. Inspect the relevant configuration only to resolve a missing, stale or conflicting entry or to verify a plan assumption. Never execute unfilled placeholders. Report discrepancies and any checks left unverified.

- Default working directory and shell: [repository root or subdirectory, shell]
- Runtime activation: `[command to select runtime or activate environment]`
- Environment: [example config path, local config path, required variable names and secret source. Never include secret values.]
- Execution context: [host or container, service name and command prefix if required]

### Local development

Follow the listed order for a fresh checkout. For an existing environment, check readiness first and reuse running services. Run setup only when needed. Stop only processes started for this task.

| Task | Command | Working directory, prerequisites and expected result |
| --- | --- | --- |
| Install pinned dependencies | `[install command]` | [lockfile and setup requirements] |
| Prepare local configuration | `[setup command]` | [expected files, preserve existing values] |
| Start supporting services | `[services command]` | [service names and readiness check] |
| Apply local migrations | `[migration command]` | [local database and approval requirements] |
| Load local fixtures | `[seed command]` | [target and when safe to run] |
| Start application | `[development command]` | [URL or CLI entry point, port, foreground or background] |
| Check readiness | `[health check command]` | [expected status and response] |
| Inspect logs | `[logs command]` | [service or log location] |
| Stop application and services | `[shutdown command]` | [preserve local data] |

## Verification

Use one-shot commands that exit when finished. Run checks against the designated test environment. Record exit codes, relevant counts, skips and artifacts. Report skipped or unavailable checks separately.

- Test environment: [configuration, isolated database, services and fixtures]
- Focused example: `[working command with a real test path and case name]`
- Required before review: [checks by change type, including cross-service changes]
- CI and release requirements: [additional checks and workflow path]

| Task | Command | Working directory, prerequisites and expected result |
| --- | --- | --- |
| Prepare test environment | `[test setup command]` | [test target and readiness signal] |
| Run one test case | `[command with <file> and <case>]` | [selector syntax and discovery signal] |
| Run one test file | `[command with <file>]` | [path relative to which directory] |
| Run unit tests | `[unit command]` | [expected result] |
| Run integration tests | `[integration command]` | [required services and expected result] |
| Run end-to-end tests | `[end-to-end command]` | [application startup and expected result] |
| Run full suite | `[full test command]` | [included suites and permitted skips] |
| Check formatting | `[read-only format check]` | [scope] |
| Lint | `[lint command]` | [scope and warning policy] |
| Type check | `[type check command]` | [scope] |
| Build | `[build command]` | [expected artifact path] |
| Audit dependencies and security | `[audit command]` | [failure threshold] |
| Stop test services | `[test shutdown command]` | [test-only resources] |

### Application behavior

| Scenario and entry point | Test setup and exact one-shot command | Expected observable result | Evidence and limitations |
| --- | --- | --- | --- |
| [User action or job with concrete input] | [Working directory, fixture and command] | [Exit code and stable output, response, artifact or state change] | [Source paths, mocked boundaries, inspected or executed] |

- Runner evidence: [Stable output flags or report format and path, case identity, assertion failure, pass, skip and zero-test signals]
- Repeatable inputs: [Clock, timezone, random seed and fixture controls]
- State isolation: [Temporary workspace, disposable test database, reset and cleanup before reruns]
- External dependencies: [Local fakes or sandbox services, network restrictions and remaining variability]

### Planned changes

- During planning, copy the applicable commands into the plan with concrete selectors, working directories, prerequisites and expected outcomes. Assign verification IDs within each part.
- During test writing and implementation, run the reviewed commands for the current phase. Distinguish expected assertion failures from setup or discovery errors. If a missing or conflicting command requires a new decision, report BLOCKED with the affected check and evidence.
- During final review, independently rerun critical checks and compare results with the acceptance criteria and execution reports.

## Production

- **Build and release.** [Link the CI workflow or release runbook. Identify the production build command, artifact, deployment target, and who can approve a release.]
- **Runtime.** [Identify the hosting or distribution model and the start command or entry point. List required services and link the production configuration. Document environment variable names and secret injection, keeping secret values out of the repository.]
- **Migrations.** [If applicable, record the approved command, who runs it, its order relative to deployment, and any compatibility or recovery requirements.]
- **Verification and recovery.** [Record the readiness or smoke check, where to inspect logs, and the approved rollback procedure or runbook.]

## Project Rules

- [Name the protected files, contracts, or boundaries and state the rule for changing them.]
- [Describe the required workflow for project-specific changes such as migrations or updates to public API schemas.]

## Domain Terminology

When a task uses project-specific terms, consult `.taha/.ai/glossary.md` if it exists.
