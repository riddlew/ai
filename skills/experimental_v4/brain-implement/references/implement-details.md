# Implementation details (v5)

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
