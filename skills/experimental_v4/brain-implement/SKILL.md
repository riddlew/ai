---
name: brain-implement
description: Implement explicitly requested changes with or without specs and plans in dependency-aware, verified increments, preserving engineering rigor and optional execution history.
---

# Implement

Implement established requirements within agreed architecture. An explicit request can proceed **without a spec, plan, tasks, or previous brainstorm**, including substantial work when the user's objective is sufficiently settled. For complex/high-risk changes, perform detailed design reasoning and verification even when no document is requested. Honor `CLAUDE.local.md` for decisions, context and write scope.

## Collaboration and design boundary

**Automatic skill invocation is not authorization to modify code.** Begin implementation only on an explicit implementation request. Writing or discussing a spec/plan/task list is not itself implementation authorization. Preserve established decisions and consult for genuinely unresolved consequential changes.

**Inline execution is the default; subagents require explicit opt-in.** Implement and verify coherent increments without routine approval pauses; report meaningful progress and actual results. Explicitly consult the user on unresolved consequential behavior, architecture, persistence, concurrency, protocol or security choices. When subagents are requested, use `${CLAUDE_SKILL_DIR}/references/subagent-driven.md` and preserve the authorized ownership boundaries.

## 1. Establish the boundary

1. Read the project core, active feature's specifications, existing implementation plans, tasks, ADRs and technical source knowledge; inspect all relevant code owners, callers, tests and current Git changes. `brain-context` is optional, not a substitute for discovery: when uncertain, **read more**. If no Brain exists, proceed from the request and mention `/brain-init` once.
2. Recheck binding plan assumptions against current source and `Design inspected at:`. If established design assumptions are stale, recheck source and consult only for material unresolved changes; independent authorized work may proceed.
3. Note `git status`; preserve unrelated edits. Record the **true review base before the first code change** and preserve it on resume (do not substitute the design SHA or latest HEAD). Reconcile any recorded base that no longer represents the actual work.
4. Use inline execution by default; preserve a previously explicit delegation/workspace choice within the same work. Worktrees use a shared Brain: **do not copy brain documents into it**. Verify new worktrees against committed/uncommitted work and user authorization; never silently discard uncommitted or untracked dependencies, auto-merge, or remove worktrees.

## 2. Track execution progress separately from design

For multi-session or complex feature work, optionally use `.brain/features/<feature-slug>/execution.md`, **not** `04-implementation-plans/`, for true review base, verification, blockers, rulings and deviations. Read existing history and preserve factual evidence; do not require an execution record for direct one-session work. Scaffold a missing record with `brain-tool doc new --kind execution` and append verified events with `record`; preview writes and pass the real authorized scope. Do not mark a task complete from a checkbox or successful scaffold.

If that write is denied or outside the session's authorized boundaries, follow `CLAUDE.local.md` §Worktrees and brain writes. Never route around a restriction. For new/changed tracked work items, review task/plan coverage using `${CLAUDE_SKILL_DIR}/references/impl-plan-review.md`. On resume, inspect the actual diff and any user changes **since the last reviewed checkpoint** before editing.

## 3. Implement and verify

1. Choose the next unblocked requirement/example and smallest coherent behavior slice; do not introduce speculative owners, layers or dependencies.
2. When observable testing is feasible: write a spec-derived test, verify a meaningful **red** result, make the smallest change, verify **green**, and rerun affected checks. If it already passes, investigate; don't manufacture failure. When tests are impractical, use proportionate observable evidence and disclose limits.
3. Review the actual diff, requirements and established binding design; inspect command results. Technically verified is not permission to invent unspecified behavior; completion requires the relevant implemented behavior and proportionate verification. Maintain evidence in an existing or useful optional execution record.
4. Check the relevant diff, acceptance cases and executed test results as work proceeds; no routine per-increment approval pause. If the user edited files, preserve and reverify them before proceeding. Ask only when a consequential choice or blocker requires input.
5. For consequential design deviations, stop the affected scope and consult/return to `brain-design-implementation`. Minor reversible illustrative adjustments may proceed and be reported.

Commit only upon explicit user instruction; stage only authorized files. For subagent task review and detailed test/review modes, read `${CLAUDE_SKILL_DIR}/references/implement-details.md` **when that mode or situation arises**.

## 4. Finish

Run risk-proportionate checks and inspect the full diff, including in-scope uncommitted and relevant untracked files. For complex/high-risk work perform deep correctness, requirement and regression assessment; invoke a specialist review only when explicitly requested or materially warranted. Address real findings. Record evidence; never automatically invoke `brain-update`. Report changed files, actual verification and unresolved issues; never claim completion with critical failures. For evidenced repeated process friction only, optionally suggest `/brain-retro <feature>` with a reason. **Never invoke it** for routine work.

**Detailed exceptions:** `${CLAUDE_SKILL_DIR}/references/implement-details.md` covers worktree creation, paused/resumed runs, subagent review packets, failed-test diagnosis, final independent review and fix-pass mechanics. The CLI contract is `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md`.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
