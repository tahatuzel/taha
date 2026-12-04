# Project Instructions

<!-- Copy this template to the project root as AGENTS.md. Replace bracketed fields with verified project facts. Remove optional entries that do not apply. Mark a missing verification command as "Not configured". Link to the authoritative config or runbook when details already live there. -->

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

## Local Development

Document commands in execution order. Commands run from the repository root unless another working directory is listed.

1. Install dependencies with `[install command]`.
2. Set up local configuration from `[example config path]`. List the required environment variable names, what they configure, and where authorized developers obtain any credentials. Keep credential values in the approved secret store.
3. Start required services with `[service start command]`. Run `[local migration or seed command]` if the project requires it. Identify which local database or service these commands target.
4. Start the application with `[dev command]`. Open `[local URL and port]` or use `[CLI entry point]`. Check readiness with `[command, endpoint, or expected output]`.

## Verification

List exact commands and any test-only services or fixtures. Note which checks CI and releases require.

| Task | Command | Prerequisites or working directory |
| --- | --- | --- |
| Run a focused test | `[command for one test file or case]` | [Test environment or fixtures] |
| Run the full test suite | `[test command]` | [Required services or fixtures] |
| Lint | `[lint command]` | [Required setup, if any] |
| Type check | `[typecheck command]` | [Required setup, if any] |
| Build | `[build command]` | [Required setup and output location] |
| Security and dependency audit | `[audit command]` | [Required setup, if any] |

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
