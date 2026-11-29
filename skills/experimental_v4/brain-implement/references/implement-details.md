# Implementation details (v4)

## Objective, scope and context

Implement the explicit user's requested behavior; brainstorming decisions and code can provide scope without formal specs, plans or tasks. If present, read applicable authoritative requirements, focused amendments, technical contracts and concise handoff/optional execution state. Verify current Git changes and actual source. Recheck uncertain or stale assumptions against code; load more relevant files when needed.

## Execution

Default inline, no execution-mode question. Subagents require explicit opt-in. Protect unrelated staged, unstaged, untracked and worktree changes. Never silently merge, drop dependencies or commit. For a multi-session feature, optional `execution.md` records review base, objective, completed/remaining work, tests, active amendments and blockers, not every conversational step.

Choose meaningful coherent behavior slices rather than arbitrary layer order. Write failing tests first when useful; if a test already passes, investigate rather than manufacture a red state. Implement minimal code under existing ownership, test appropriate normal/edge/failure and unchanged behavior, inspect actual diff. High-risk security, protocol, persistence, concurrency and backwards compatibility require deeper checks.

No mandatory user checkpoint after each increment and no default final specialist-review skill. Ask only for genuinely unresolved consequential choices. Routine internal design details may be selected and implemented. A significant newly settled design change may be recorded as a focused plan/spec amendment; no wholesale reapproval of original documents. Without a plan, a focused durable record is optional.

## Failures

Investigate actual symptoms, logs, test outputs and causes before retrying. Do not repeat essentially identical failing tests or speculative edits without new evidence; change the diagnostic approach. If blocked, report completed work and the specific evidence or decision needed.

## Completion

Stop when the requested behavior is implemented, meaningful tests/verification completed (or limitations disclosed), and no material blocker remains. Inspect final diff for scope and regressions. Do not automatically refactor, create unrelated tests/docs, add abstractions, invoke `brain-update`, run expensive blanket reviews or stage/commit. Final response: changed files, actual verification, unresolved issues. Use `references/subagent-driven.md` only when opted into delegated work.

## Complex/high-risk implementation procedure

### Establish scope, evidence and review base
Start with the explicit implementation request; read the settled direction, governing requirements, source contracts, ADRs and active amendments if present. No document is a prerequisite. Inspect code **beyond the immediate diff**: owners, callers, integration wiring, tests, config, build and compatibility assumptions. Record actual Git branch/status, in-scope dirty and untracked changes, and the **true review base before first edits**; on resume reconcile the stored base with the actual diff, not the last known design SHA. Preserve user edits, shared Brain/worktree boundaries and authorization. Do not silently copy a Brain into a worktree, reset, discard, merge, stage or commit.

### Plan and implement coherent, buildable increments
Sequence by real dependencies (contracts before dependent code, migrations before consumers when necessary), without imposing a universal architectural layer order. Each slice should compile or have a clearly documented prerequisite within the same slice; do not present calls to nonexistent classes as completed functionality. Reuse existing owners. For applicable behaviors, write a spec/decision-derived test and observe a meaningful red outcome before the smallest code change; if already green, investigate. Test-first is a technique, not a ceremony for trivial edits. Independently verify expected behavior against governing requirements, not just against an implementation that can accidentally restate its own error.

After a slice, inspect the actual diff and observed test output, including caller compatibility and unchanged behavior. Continue without routine user approval. Ask only when a consequential unresolved decision blocks the affected work. Save optional compact execution state for multi-session work: original review base, revision, completed/remaining behavior, active amendments, observed verification and blockers. On resume compare that record with current code and newly edited user files; a checkbox or handoff alone is never proof.

### High-risk verification matrix (select applicable checks; never skip due to token targets)
- **Security/authorization:** map entry points to enforcement and sensitive sinks, tenant/resource ownership, denied and malformed inputs, privilege changes, logging/secrets and negative permission tests.
- **Persistence/migrations:** transactions and rollback, schema/data compatibility, backfill/restart/retry semantics, mixed-version readers/writers, preservation and recovery.
- **Concurrency/lifecycle:** lock ownership, event ordering, cancellation, races, idempotency, resource release and state transitions under concurrent or repeated calls.
- **Protocols/compatibility:** verify authoritative exact bytes/fields/endianness, framing, version negotiation, error response, timeouts and actual producer/consumer behavior. A summary is not proof of the normative original.
- **Reliability:** partial failure, retries/backoff and deduplication, deadlines, shutdown, observability and regression in surrounding callers.

Use relevant unit/integration/compatibility tests plus focused negative cases, then final regression checks proportional to risk. An unexecuted check must be reported as unverified, never passed. For important new contracts, an independent review may be warranted when available/explicitly requested; default is a rigorous inline review, not compulsory delegation.

### Failure diagnosis and stopping
For failure, record the symptom and actual output, form competing causal hypotheses, inspect the origin and discriminating evidence, then change one focused cause. Do not repeat identical failing runs or speculative patches; if no new evidence emerges, switch diagnostics or report the blocker. Do not impose a fixed retry count. Before stopping, compare the entire authorized diff against the requested scope, requirements, caller paths and tests. Finish when requested behavior is implemented and meaningful verification passed or limitations are explicitly disclosed. Do not expand into unrelated refactoring, documentation, broad test rewrites or automatic brain-update.

### Explicit subagents
Only when requested, load subagent-driven.md and pass each agent a bounded scope, source/requirement references, exact worktree permissions and verification expectations. Do not infer subagent authorization from task size. Preserve main coordinator and user's selected authorship boundaries; reconcile overlapping edits and validate their claims against actual diff/test evidence.

---

## Detailed engineering procedure (retained from the original v4)

The procedures below supply concrete evidence, failure, edge-case and implementation guidance. They do not restore approval statuses, mandatory documents, repeated `brain-update` calls, per-increment approval pauses or execution-mode prompts. Established decisions and the current project policy take precedence.

**Open only for conditional branches described by SKILL.md.** The original full procedure is preserved below; current primary skill and policy govern where both discuss the same rule.


# Implement


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.


## Collaboration modes and blueprint gate

**Collaboration mode defaults to `collaborative`** unless the user or the existing execution record selected another mode. It is independent from `Execution mode` (inline or subagent-driven):


## 1. Establish the boundary

Before editing production code:

2. Read repository guidance and applicable ADRs in `.brain/adrs/`.
4. Check `git status` and branch conventions. Do not overwrite unrelated changes or switch branches if that could endanger user work.

   For a worktree, `HEAD` includes **committed** local work, including unpushed commits, but **not** uncommitted edits or untracked files. Before creating a worktree identify any such work needed by the feature and agree how to preserve/access it; never silently proceed without those changes. Verify the destination and branch name are unused, then create from current HEAD with `git worktree add <repo root>/.claude/worktrees/<feature-slug> -b <feature-slug> HEAD`. Ensure `.claude/worktrees/` is listed once in `info/exclude` under `git rev-parse --git-common-dir`. Work inside it. It shares the project brain (`CLAUDE.local.md` §Worktrees and brain writes), so do not copy brain documents into it. Never merge or remove the worktree automatically. Report path and branch at the end.

**Execution mode switch.**
- **Subagent-driven:** follow `${CLAUDE_SKILL_DIR}/references/subagent-driven.md` for each task. The main session coordinates and does not edit code. It must respect user-selected authorship and delegation boundaries; routine per-task user approvals are not required. Stop for unresolved consequential decisions.
- **Inline:** implement each task yourself per §4–§5. There is no task reviewer.

If a consequential choice is unresolved, consult before acting on it and continue independent authorized work meanwhile.

## 2. Track execution progress separately from design


## 3. Resume from evidence, not notes

At the start of every resumed session:

2. Inspect branch, Git history and status, relevant code, and tests. Check completed items against code and observed verification; a checked box is not proof. **Compare the current diff and relevant file contents against the last reviewed checkpoint before touching code:** the user may have edited code between sessions or increments.
3. Reconcile stale status, branch information, design assumptions, blockers, and verification notes. Preserve user edits and rerun affected verification before building on them. If source changes invalidate a binding blueprint constraint, return to `brain-design-implementation`; do not silently repair the plan to match code.
4. Select the next unblocked, authorized behavioral increment, respecting real task dependencies and the collaboration-mode review boundary.

## 4. Implement within the agreed design


## 5. Test-first increments


**Start from the specification's Examples.** Each Example is a candidate first test. Then add tests for the stated invariants and failure paths the Examples do not cover; examples are not exhaustive.

Choose test boundaries:

- Prefer stable or public interfaces through which callers observe behavior.
- Exercise real project-owned components together where practical; fake genuine external boundaries (network, time, randomness, expensive infrastructure).
- Do not test private implementation or mock project-owned internals for convenience.
- Derive expected results independently from the specification, its Examples, or manually worked cases, never from the implementation's current output.
- If meaningful testing requires a consequential change to public contracts or ownership, consult first.

For each increment:

1. Write one targeted test for the observable behavior.
2. Run it and confirm it fails for the intended reason. Fix invalid red states (environment, fixtures, syntax) before counting it.
3. If it already passes, investigate whether the behavior already exists or the test is inadequate. Do not force a failing test or manufacture changes.
4. Make the smallest coherent production change across the layers needed.
5. Rerun the test and confirm it passes. Simplify the affected code where useful and rerun relevant checks.

Work in behavioral slices, not layer batches. Where no practical automated test exists (configuration, documentation, some UI, production-only faults), use characterization tests, static checks, manual reproduction, or diff inspection, and disclose coverage limits. Never fabricate red-green history or claim a static inspection demonstrated runtime behavior.

### User review and optional commit


## 6. Keep state accurate


Update `execution.md` after verified progress, when blockers change, and before ending a session, not after every edit. Keep unresolved user choices visible and do not proceed through blocked work.


## 7. Finish

Do not run the full suite or `brain-review-code` as a ritual while work remains.


1. Run relevant static checks and targeted tests. For substantial work, run the full suite once where feasible. For small, low-risk changes, use proportionate checks and say what was skipped.
2. Inspect the complete diff for missed requirements, scope creep, unnecessary abstraction, duplicated ownership, and regressions. Simplify within scope.
4. Address in-scope findings by applying `${CLAUDE_SKILL_DIR}/references/review-feedback.md`, rerun affected checks, and consult before any new consequential decision.
5. Report, and record in `execution.md`, only checks actually performed and whether `brain-review-code` ran or was skipped as disproportionate. Do not claim completion with unexplained failures.
