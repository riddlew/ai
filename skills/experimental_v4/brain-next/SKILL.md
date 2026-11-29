---
name: brain-next
description: Recommend the next useful step from actual context and blockers; no approvals or mandatory document sequence.
disable-model-invocation: true
---

# Brain next

Read only relevant current feature/decision/implementation context and Git evidence. Recommend ONE actionable next command, or say no action is needed. Requirements unclear → brainstorm; clear work → implement directly; recommend optional spec, design, decomposition or tasks only when they materially help. Never require an approval status, parent hashes, or an implementation plan just to implement.

A user may request a narrow existing-document reconciliation; if established and safely scoped, the relevant Brain skill may make the edit directly. For substantial or conflicting changes, recommend the appropriate owner and explicit amendment. Never automatically invoke `brain-update`, `brain-implement` or other skills, write code or commit.

Briefly give the rationale, no administrative checklist. Default inline.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Use `/brain-next` to determine what to do next after brainstorming, documentation, implementation or review. `$ARGUMENTS` may identify a feature, an existing task/increment, or an explicit `--reconcile` request. **Default mode is read-only: recommend a next action, do not perform it.** This skill owns no project artifacts and creates no global progress file.

## Default path and optional complexity

Prefer `brain-brainstorm` (if unresolved) → `brain-write-spec` → `brain-design-implementation` → `brain-implement` (or **`brain-pair-program` when the user chose hands-on pairing**). A spec can contain simple functional boundaries; a binding plan can contain ordered verifiable increments. Trivial settled work may implement directly.


## Workflow


## Explicit documentation reconciliation
