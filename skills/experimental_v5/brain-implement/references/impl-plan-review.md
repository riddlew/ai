# Optional execution readiness review (v5)

Only for complex scope or when the user requests a planning review; never a precondition for code editing. Read the actual request, existing applicable docs and amendments, code, Git state, tests and relevant blockers. Identify a feasible sequence of coherent behaviors, preserved user edits, concrete verification needs and new consequential questions.

No mandatory spec, plan, tasks, execution record or collaboration-mode gate. Inline is automatic; subagents only if explicitly requested. If an optional `execution.md` already exists, preserve its verified history and true review base, but do not treat checkboxes as proof or request approvals.

Do not run `brain-update` or generate task files just to fill a checklist.

## Complex pre-implementation readiness (not a gate)

For large or high-risk work, trace material requirements and explicit amendments to code owners, dependent callers, buildable increments and planned verification. Confirm the current worktree, original diff/review base and preservation of unrelated user edits. Identify exact normative sources for protocols, persisted data and security controls; unresolved consequential choices must be surfaced before affected edits. Plan negative tests, concurrency/rollback/compatibility checks and meaningful final diff inspection in proportion to risk.

A concise readiness note can help execution/resumption, but never infer that an approved plan is required or that its presence proves implementation correctness. If requirements are sufficiently clear, proceed directly without a document stage. Report missing evidence and genuinely blocked decisions instead of manufacturing tasks.
