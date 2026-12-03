# Task record: [task-id]

## Request and scope

- **Original user request:** [Quote it or link to its source.]
- **Target repository:** [Absolute or unambiguous path.]
- **Worktree and branch:** [Path and branch name.]
- **Task type and status:** [Bug fix or new feature. Current status.]
- **Parent task or related records:** [IDs and paths, or `None`.]
- **Scope:** [Observable behavior this task covers.]
- **Out of scope:** [Explicit exclusions, or `None`.]
- **Acceptance criteria:**
  - [ ] [Observable result and how to recognize it.]

## Dependencies and context

- **Dependencies:** [Task IDs and order, or `None`.]
- **Repo map entries:** [Relevant paths or section names, or `None`.]
- **Decision IDs:** [Relevant active IDs, or `None`. Subagents read these records only.]
- **Glossary terms:** [Relevant terms, or `None`.]

## Starting Git state

- **Captured at:** [Date and time, with timezone.]
- **Commit:** [Commit hash, or `No commit`].
- **`git status --short`:** [Paste output or link to the captured baseline.]
- **Staged and unstaged changes:** [List paths and note existing user changes.]
- **Untracked files:** [List paths, including user files.]
- **Task-diff boundary:** [How this task's changes will be separated from the baseline.]
- **Restorable task-start baseline:** [Commit or local snapshot reference, relevant inputs it covers, and any local differences needed to reproduce the starting state.]

## Test preparation and coordinator RED approval

- **Test agent:** [Fresh agent identifier or name.]
- **Test diff:** [Paths and brief description.]
- **Acceptance criterion tested:** [Criterion from above.]
- **Focused test command:** [Exact command.]
- **Test agent's predicted failure:** [Assertion expected to fail against unchanged application code and why.]
- **Coordinator test-diff review:** [Accepted or returned, with reason.]
- **Task application code unchanged during RED check:** [Yes or no. If no, explain. Preserve existing user work and do not claim RED against an unchanged baseline.]
- **Coordinator's observed command result:** [Exact output or concise evidence.]
- **RED approval:** [Approved or not approved, with the observed reason and date.]

## Implementation and GREEN result

- **Implementation agent:** [Fresh agent identifier or name, distinct from the test agent.]
- **Implementation diff:** [Paths and brief description.]
- **Approved test preserved:** [Yes, or identify the approved test change and renewed RED approval.]
- **Verification command:** [Exact command.]
- **Observed GREEN result:** [Exact result. Report only a result that was actually observed.]
- **Remaining implementation issues:** [Findings or `None`.]

## Independent review

- **Reviewer:** [Fresh agent identifier or name, distinct from the test author and implementer.]
- **Review report:** [Path or link.]
- **Task diff reviewed:** [Test and implementation paths included.]
- **Tests run by reviewer:** [Relevant unit or integration commands and results, or why none applied or could run.]
- **Review status:** [`ONAY`, `DÜZELTME İSTENDİ`, or `DOĞRULANAMADI`.]
- **Findings:** [Finding, path, evidence, and disposition for each. Use `None` when there are no findings.]
- **Revised-test evidence, per applicable round:** [Test revision and baseline reference. Record the isolated baseline command and observed RED, then the current implementation command and observed GREEN for the same test. If verification failed, record the blocker and status.]
- **Corrections and re-review:** [Changes, fresh reviewer report, and result, or `None`.]

## Closure

- **Acceptance criteria covered:** [List each criterion and its evidence.]
- **Final task diff:** [Paths and summary.]
- **Map refresh:** [Learn result and affected entries, `Not applicable`, or `Stale` with reason.]
- **Durable decision update:** [Coordinator-only update and IDs, `Considered but not eligible`, or `None`.]
- **Open issues or verification limits:** [Details, or `None`.]
- **Coordinator closure decision:** [Closed or not closed, with reason.]
- **Closed at:** [Date and time, with timezone, or `Open`].
