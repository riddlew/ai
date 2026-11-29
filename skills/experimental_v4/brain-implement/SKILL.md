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

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

## Collaboration and design boundary

## 1. Establish the boundary

1. Read the project core, active feature's specifications, governing implementation plans, tasks, ADRs and technical source knowledge; inspect all relevant code owners, callers, tests and current Git changes. `brain-context` is optional, not a substitute for discovery: when uncertain, **read more**. If no Brain exists, proceed from the request and mention `/brain-init` once.
3. Note `git status`; preserve unrelated edits. Record the **true review base before the first code change** and preserve it on resume (do not substitute the design SHA or latest HEAD). Reconcile any recorded base that no longer represents the actual work.
4. Resolve the previously chosen workspace and collaboration/execution modes without re-asking. Worktrees use a shared Brain: **do not copy brain documents into it**. Verify new worktrees against committed/uncommitted work and user authorization; never silently discard uncommitted or untracked dependencies, auto-merge, or remove worktrees.

## 2. Track execution progress separately from design


If that write is denied or outside the session's authorized boundaries, follow `CLAUDE.local.md` §Worktrees and brain writes. Never route around a restriction. For new/changed tracked work items, review task/plan coverage using `${CLAUDE_SKILL_DIR}/references/impl-plan-review.md`. On resume, inspect the actual diff and any user changes **since the last reviewed checkpoint** before editing.

## 3. Implement and verify

1. Choose the next unblocked requirement/example and smallest coherent behavior slice; do not introduce speculative owners, layers or dependencies.
2. When observable testing is feasible: write a spec-derived test, verify a meaningful **red** result, make the smallest change, verify **green**, and rerun affected checks. If it already passes, investigate; don't manufacture failure. When tests are impractical, use proportionate observable evidence and disclose limits.
5. For consequential design deviations, stop the affected scope and consult/return to `brain-design-implementation`. Minor reversible illustrative adjustments may proceed and be reported.

Commit only upon explicit user instruction; stage only authorized files. For subagent task review and detailed test/review modes, read `${CLAUDE_SKILL_DIR}/references/implement-details.md` **when that mode or situation arises**.

## 4. Finish


**Detailed exceptions:** `${CLAUDE_SKILL_DIR}/references/implement-details.md` covers worktree creation, paused/resumed runs, subagent review packets, failed-test diagnosis, final independent review and fix-pass mechanics. The CLI contract is `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md`.
