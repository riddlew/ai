---
name: brain-implement
description: Implement requested changes with or without a Brain spec, plan, tasks or prior brainstorming; verify proportionately without routine approvals.
---

# Implement

**A direct explicit user request is sufficient authorization to implement within its established scope.** No spec, plan, task list, approved blueprint, previous brainstorm, `brain-update` or execution record is required. Use the ongoing brainstorming conversation, a concise decision record, optional handoff, or existing feature docs when available.

1. Locate the task and relevant Brain index/decisions/amendments (if present). Inspect current Git state, actual code owners, callers, tests and applicable source contracts. Use targeted context, expanding when dependencies or contradictions emerge; never treat a handoff as proof of current source.
2. Resolve consequential undecided behavior or architecture with the user. For routine reversible details, choose an appropriate implementation and proceed. Plans and specs are optional aids, not gates. Do not ask for mode: **inline is default; subagents require explicit request**.
3. Implement small coherent increments, respecting existing worktrees and user edits. Use test-first when useful, run risk-proportionate focused checks, inspect actual diffs; do not require approval between increments, a separate code-review invocation or a user confirmation to proceed. High-risk security, persistence, protocol, concurrency and compatibility changes merit deeper checks.
4. A material newly established change to a documented design may be recorded as a focused amendment with explicit `amends`/`supersedes`; do not rewrite whole original specs or require a document for minor adjustments. Conflicting authoritative decisions require consultation; no latest-document-wins shortcut.
5. Diagnose a failure before changing code again; use new evidence and different diagnostic approaches, not repeated equivalent retries. Protect modified/untracked files and explicit write boundaries. Create a compact optional `execution.md` for multi-session work; `handoff.md` only when useful. No redundant approvals or copied normative decisions.
6. Stop when requested behavior is implemented, relevant verification completed or limitations disclosed, and no material blocker remains. Do not continue with unrequested refactors, tests, docs or reviews. Only stage/commit if explicitly instructed.

Never call `brain-update` automatically. Final answer: changed files, executed verification and unresolved issues. Read `references/implement-details.md` for complex/high-risk changes, cross-session recovery, specialized testing, difficult failures, or delegated implementation. These situations require deeper engineering evidence, not extra approval gates. Consult `../brain-init/references/high-risk-engineering.md` for a focused, risk-specific checklist when source contracts or safety boundaries are consequential.

## Establish and protect the implementation boundary

1. Identify the explicit user request and already settled constraints from this conversation, relevant feature documents, ADRs, decisions, amendments, and authoritative technical sources. A requirement can be established without a spec or plan; an unresolved consequential decision cannot be inferred.
2. Inspect actual source files, owners, callers, interfaces, configuration, tests, and relevant integration points. Check `git status`, branch, HEAD, staged and unstaged changes, and untracked files before editing. Respect the shared Brain and the session's authorized filesystem boundaries; never copy it into a new worktree or bypass denied writes.
3. Capture the *true review base before the first implementation edit* when reviewing a multi-commit feature. A design-inspection SHA is context, not necessarily the review base. Preserve the original base on resume and reconcile it against real Git history rather than substituting the latest HEAD.
4. For existing multi-session work, inspect `execution.md` or a handoff when present, but verify claimed completion and next steps against current source and actual diffs. Create a concise optional record only when it materially improves continuation.
5. Resolve new behavior, ownership, state, protocol, persistence, security and compatibility decisions with the user when genuinely unsettled. Small reversible choices consistent with established direction remain implementation discretion; do not require an approval document.

## Implement in coherent, verifiable slices

1. Choose the next unblocked behavior, its dependencies and existing ownership. Include compilation/runtime prerequisites in the same increment; do not introduce speculative layers or incomplete call chains.
2. Where feasible, create a requirement-derived regression test and observe a meaningful red result. If it already passes, investigate the test and existing behavior rather than fabricating failure. Apply the smallest appropriate change and verify green. When test-first is unsuitable, use equivalent concrete evidence and disclose the limit.
3. Cover ordinary success, boundary/invalid inputs, relevant failure and cleanup paths, and explicitly preserved behavior. Inspect callers and integrations for changed defaults, return types, exception semantics, persistence, ordering and resource lifecycle.
4. For protocols, verify literal wire data and versions against the authoritative source; for persistence, exercise migrations, rollback and restart; for concurrency, consider races, ordering and idempotency; for security, trace enforcement at the actual trust boundaries. See `references/implement-details.md` and `../brain-init/references/high-risk-engineering.md` when these risks apply.
5. Inspect actual diffs and test outcomes after meaningful slices. Do not require a routine user checkpoint after each slice or a specialist-review invocation. Consult when a consequential decision emerges; otherwise continue within the authorized scope.

## Failures, change management and completion

- Diagnose before repeating a failed patch or test. Record the observed symptom, competing causes and a discriminating next experiment. A repeated equivalent attempt without new evidence is not progress; no fixed retry count applies.
- If established behavior or design changes materially during implementation, reconcile the affected authoritative source or make a narrow `amends`/`supersedes` amendment with stable anchors, preserving unaffected decisions. No wholesale reapproval or automatic project knowledge sync.
- On resume, compare user changes and verification history against current source. Do not overwrite or silently discard uncommitted or untracked work. Do not merge worktrees or stage/commit without specific authorization.
- At completion inspect the full in-scope diff, run proportionate regression checks, report actual verification and limitations, and stop. Complex/high-risk work requires deeper technical evidence, not additional administrative stages.
