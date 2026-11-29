---
name: brain-next
description: Recommend the next useful step from actual context and blockers; no approvals or mandatory document sequence.
disable-model-invocation: true
---

# Brain next

Read only relevant current feature/decision/implementation context and Git evidence. Recommend ONE actionable next command, or say no action is needed. Requirements unclear → brainstorm; clear work → implement directly; recommend optional spec, design, decomposition or tasks only when they materially help. Never require an approval status, parent hashes, or an implementation plan just to implement.

A user may request a narrow existing-document reconciliation; if established and safely scoped, the relevant Brain skill may make the edit directly. For substantial or conflicting changes, recommend the appropriate owner and explicit amendment. Never automatically invoke `brain-update`, `brain-implement` or other skills, write code or commit.

Briefly give the rationale, no administrative checklist. Default inline.

## Evidence-based routing

1. Resolve the user-specified feature or task, active branch, existing Brain decisions, and current Git/code evidence. Use `execution.md` only if it exists and is relevant; it is not a mandatory status ledger.
2. Identify the next *substantive* blocker, not the next document in a fixed pipeline. If observable behavior or ownership remains unsettled, recommend `brain-brainstorm`. If a clear authorized change is ready to build, recommend `brain-implement` directly.
3. Suggest `brain-write-spec` when explicit expected outcomes, failure semantics or traceable requirements would materially help. Suggest `brain-design-implementation` when significant multi-component architecture, technical contracts or implementation constraints warrant a durable design. `brain-decompose-feature` and `brain-write-tasks` are optional for genuine complexity.
4. Suggest `brain-diagnose` for an unexplained failing behavior; choose `brain-review-code`, `brain-review-security` or `brain-review-architecture` when the user wants those assessments and evidence supports the scope.
5. Do not classify an existing feature document as unusable merely because it has historical v4 `status` or `parent_hashes`. Interpret established decisions and explicit focused amendments; conflicting authorities need consultation, not a timestamp-based choice.
6. For a narrow existing-document edit already settled by the user, the appropriate owner may make that change directly without a round of approvals. Material changes should preserve stable identifiers and use scoped supersession when necessary.
7. Recommend one next useful action with its concrete basis, or state that no action is needed. Do not auto-invoke any skill, update root knowledge, write code, perform reconciliation, create placeholders or commit.

## Safe routing examples

- User has settled cancelation behavior and asks to build: `brain-implement` immediately, whether a spec exists or not.
- User asks to design retry behavior but has not decided ownership/idempotency: `brain-brainstorm` with the consequential dependency.
- User has a verified multi-component requirement and wants an implementation blueprint: `brain-design-implementation` as an optional selected artifact.
- User has finished implementation and wants project knowledge refreshed: suggest explicit `brain-update`; do not run it.
- User is blocked by a repeatable test failure: `brain-diagnose` before another speculative patch.
