---
name: brain-implement
description: Implement explicitly requested changes with or without specs and plans in dependency-aware, verified increments, preserving engineering rigor and optional execution history.
---

# Implement

Implement established requirements within agreed architecture. An explicit request can proceed **without a spec, plan, tasks, or previous brainstorm**, including substantial work when the user's objective is sufficiently settled. For complex/high-risk changes, perform detailed design reasoning and verification even when no document is requested. Honor `CLAUDE.local.md` for decisions, context and write scope.

## Collaboration and design boundary

**Automatic skill invocation is not authorization to modify code.** Begin implementation only on an explicit implementation request. Writing or discussing a spec/plan/task list is not itself implementation authorization. Preserve established decisions and consult for genuinely unresolved consequential changes.

**Collaboration mode is separate from execution mode. Collaborative is the default** unless the user selects guided or autonomous; preserve an explicit continuing choice. All modes verify each coherent increment, but differ in user review cadence:
- **Collaborative (default):** show the actual diff, covered behavior and executed tests after **each small coherent increment**, then **wait for user review/approval or revisions** before advancing.
- **Guided:** discuss fewer method details and present **larger coherent functional increments** for user review; **wait for approval or revisions** between increments.
- **Autonomous (opt-in):** implement verified increments without routine user-review pauses; report the cumulative diff, checks and remaining risks at the end.
A response to continue accepts **only the presented increment**, not future changes. These are code-review checkpoints, **not** document approval states, plan prerequisites or extra `brain-update` calls. No mode permits inventing unresolved consequential behavior, architecture, persistence, concurrency, protocol or security choices. **Inline execution defaults** independently; implementation and review subagents require explicit opt-in (automatic read-only context rehearsal under the shared policy is separate) and `${CLAUDE_SKILL_DIR}/references/subagent-driven.md`.

## 1. Establish the boundary

1. Read the project core, active feature's specifications, existing implementation plans, tasks, ADRs and technical source knowledge; inspect all relevant code owners, callers, tests and current Git changes. Apply the shared automatic context rehearsal procedure in `${CLAUDE_SKILL_DIR}/../brain-init/references/context-rehearsal.md` before costly exploration; verify task-critical facts against current source. `brain-context` is optional, not a substitute for discovery: when uncertain, **read more**. If no Brain exists, proceed from the request and mention `/brain-init` once.
2. Recheck binding plan assumptions against current source and `Design inspected at:`. If established design assumptions are stale, recheck source and consult only for material unresolved changes; independent authorized work may proceed.
3. Note `git status`; preserve unrelated edits. Record the **true review base before the first code change** and preserve it on resume (do not substitute the design SHA or latest HEAD). Reconcile any recorded base that no longer represents the actual work.
4. Resolve a previously selected collaboration mode or default to collaborative; use inline execution by default and preserve previously explicit delegation/workspace choices within the same work. Worktrees use a shared Brain: **do not copy brain documents into it**. Verify new worktrees against committed/uncommitted work and user authorization; never silently discard uncommitted or untracked dependencies, auto-merge, or remove worktrees.

## 2. Track execution progress separately from design

For multi-session or complex feature work, optionally use `.brain/features/NNN-<stub>/execution.md`, **not** `04-implementation-plans/`, for true review base, verification, blockers, rulings and deviations. Read existing history and preserve factual evidence; do not require an execution record for direct one-session work. Scaffold a missing record with `brain-tool doc new --kind execution` and append verified events with `record`; preview writes and pass the real authorized scope. Do not mark a task complete from a checkbox or successful scaffold.

If that write is denied or outside the session's authorized boundaries, follow `CLAUDE.local.md` §Worktrees and brain writes. Never route around a restriction. For new/changed tracked work items, review task/plan coverage using `${CLAUDE_SKILL_DIR}/references/impl-plan-review.md`. On resume, inspect the actual diff and any user changes **since the last reviewed checkpoint** before editing.

## 3. Implement and verify

**Testing:** Invoke `brain-test` inline for planning, implementation/execution and effectiveness assessment as applicable (or read its skill/reference if invocation is unavailable). Reuse agreed coverage; if none exists, inspect existing tests and propose proportionate scenarios before editing. For substantial/high-risk work, discuss the proposed strategy and material gaps with the user; a small settled fix needs only a focused regression scenario. Establish the relevant pre-change baseline when feasible and authorized. No separate plan, skill handoff or approval per test; preserve selected collaboration/delegation modes. Keep production changes with `brain-implement` and record observed evidence in the existing optional `execution.md`.

1. Choose the next unblocked requirement/example and smallest coherent behavior slice; do not introduce speculative owners, layers or dependencies.
2. When observable testing is feasible: write a spec-derived test, verify a meaningful **red** result, make the smallest change, verify **green**, and rerun affected checks. If it already passes, investigate; don't manufacture failure. When tests are impractical, use proportionate observable evidence and disclose limits.
3. Review the actual diff, requirements and established binding design; inspect command results. Technically verified is not permission to invent unspecified behavior; completion requires the relevant implemented behavior and proportionate verification. Maintain evidence in an existing or useful optional execution record.
4. **Review evidence and optional commit:** after each small verified increment in collaborative mode, or larger coherent increment in guided mode, present concrete changed files and the relevant diff (or focused excerpts with full diff available), covered Examples/criteria, observed test commands/results, unchanged behavior and design deviations. Ask for approval, corrections or a change in approach and **wait before the next increment**. If the user edited files, preserve and reverify them before proceeding. In autonomous mode review each diff internally and continue after verification. **Commits and staging always require explicit authorization**; an approval to continue does not authorize a commit.
5. For consequential design deviations, stop the affected scope and consult/return to `brain-write-plans`. Minor reversible illustrative adjustments may proceed and be reported.

Commit only upon explicit user instruction; stage only authorized files. For subagent task review and detailed test/review modes, read `${CLAUDE_SKILL_DIR}/references/implement-details.md` **when that mode or situation arises**.

## 4. Finish

Run risk-proportionate checks, including agreed cross-boundary/regression tests and `brain-test` effectiveness assessment (consider targeted mutation testing for meaningful logic/high-risk behavior; report limitations and material survivors), and inspect the full diff, including in-scope uncommitted and relevant untracked files. For substantial or consequential changes perform a thorough `brain-review-code` assessment of correctness, requirement fit and repository fit, including actual in-scope uncommitted/untracked changes; use inline self-review by default, or an independent reviewer only with explicit subagent opt-in. Small low-risk changes receive disclosed, proportionate self-review. Review final fix-pass changes with the user in collaborative/guided mode. Address real findings. Record evidence; never automatically invoke `brain-update`. Report changed files, actual verification and unresolved issues; never claim completion with critical failures. For evidenced repeated process friction only, optionally suggest `/brain-retro <feature>` with a reason. **Never invoke it** for routine work.

**Detailed exceptions:** `${CLAUDE_SKILL_DIR}/references/implement-details.md` covers worktree creation, paused/resumed runs, subagent review packets, failed-test diagnosis, final independent review and fix-pass mechanics. The CLI contract is `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md`.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
