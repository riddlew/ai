# Optional feature execution record (v4)

```markdown
# Feature execution

Objective:
- <requested result>

Review base:
- <verified commit when needed>

Current focus:
- <next coherent behavior>

Completed:
- <verified work>

Remaining:
- <uncompleted scope>

Active amendments:
- <IDs if any>

Blockers:
- None

Verification:
- <actual test/command and outcome>
```

Execution state is a concise factual resume aid, not a governing plan or approval ledger. No mandatory checkpoints, status transitions or parent hashes. For small one-session work, do not create a record. A handoff references authoritative decisions rather than repeating them.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Execution record template

This file is **only** the mutable implementation history for one feature, stored at `.brain/features/<feature-slug>/execution.md`. Technical designs remain in `04-implementation-plans/` and executable definitions in `05-tasks/`. Do not copy, overwrite, or combine governing plans into this file.


## Rules

- Retain the original review base, branch, collaboration mode, workspace, and execution mode across sessions; reconcile stale facts from Git and actual code, not historical text alone.
- Record command outcomes only when actually executed. Preserve existing user changes, worktree history, blockers, deviations and checkpoints.
- Use meaningful testable behavior increments. For unticketed/direct implementations, work items may refer to verified behaviors instead of task IDs.
