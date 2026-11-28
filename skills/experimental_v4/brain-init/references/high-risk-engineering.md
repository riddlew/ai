# High-risk engineering procedures (on demand)

This reference restores deep v4 engineering safeguards without restoring document approval states, approval-based synchronization, mandatory specs/plans, automatic agents, or per-increment user checkpoints. Read only the relevant sections for consequential, complicated or cross-session work. A risk-based process changes *which evidence is necessary*, never whether the evidence is truthful or whether established requirements remain binding.

## Scope, authority and repository boundaries

1. Identify the explicit request, existing observable behavior, binding decisions, affected interfaces, and deliberately unchanged behavior. Separate source facts from proposed changes and user-owned decisions. Never infer a new requirement from current implementation or a handoff summary.
2. Inspect current Git branch, HEAD, staged/unstaged/untracked changes, linked worktrees and the actual code owners/callers/tests. Record the true review base before the first implementation edit; the design-inspection SHA is not a substitute for that review base. On resume, compare actual changes since the last verified checkpoint; protect user edits.
3. For technically consequential changes, trace all producers and consumers of affected state or public contracts. Include configurations, deployed integrations, stored representations, lifecycle owners and error handling, not only the file named by the request.
4. If an existing authority contradicts another, use explicit amendments and supersession anchors; do not guess from timestamps. Consult the user on unresolved material decisions. Approval of a document is unnecessary; editing production code still requires an explicit implementation request.

## Specifications and architectural design when useful

- Write general normative invariants first (limits, ordering, allowed state transitions, failure semantics, compatibility guarantees). Use stable requirement IDs and concrete Examples with known inputs/preconditions and exact expected outcomes: ordinary success, meaningful boundary inputs, invalid/denied access, partial failures, and preserved existing behavior.
- For each Example, name an observable test boundary. Avoid asserting current code behavior as the expected outcome unless preservation is an established requirement. If the expected behavior depends on an unresolved product decision, mark it open instead of inventing it.
- Design against actual owners and dependencies: files, signatures, control/data flow, persistence and lifecycle, call order, failure/rollback paths, compatibility and migration. Distinguish user-established binding structure from illustrative pseudocode and routine implementation discretion.
- A new abstraction, service, manager or ownership boundary needs an explicit justification against the smallest viable change. When an established design changes during implementation, use a scoped amendment only if its durable value warrants it; identify precisely what it supersedes.

## Implementation and recovery

1. Make coherent increments with complete compilation/runtime prerequisites; never describe an increment as finished when it refers to missing classes, methods, migrations or callers.
2. Prefer a requirement-derived failing test when feasible. Verify that failure occurs for the expected reason, implement the smallest correction and verify green. If the test already passes, investigate before rewriting it. If test-first is inappropriate, record direct observable verification and its limitations.
3. Validate normal, boundary and failure paths plus unchanged behavior. Check impacted callers and integration tests, not only local unit tests. Distinguish tests read from tests executed, and code that compiled from behavior that was actually exercised.
4. For complex or high-risk changes, inspect the full final diff, changed configuration/schema/contracts, and relevant tests against the original goal. A separate review agent or skill is optional, not a substitute for disciplined self-review.
5. If checks fail, preserve raw observations, form competing hypotheses, choose a discriminating experiment and change approach based on results. Do not rerun the same failure or make equivalent speculative patches without new evidence. No fixed retry count; stop with a precise blocker if further safe progress is impossible.
6. For multi-session work, maintain concise execution state: actual review base, completed and remaining behavior, verification commands/results and commit, important blockers, and active amendments. Handoffs point to authoritative sources and must be checked against current code. Stop once authorized behavior and proportionate verification are complete.

## Protocols and external specifications

- Keep the authoritative manual or standard accessible at a stable path/URL. Index exact document revision and technical sections: normative commands, formats, field widths/offsets, endianness, encodings, checksums, limits, state transitions, error cases and vendor/version differences. Record partial/unverified/stale coverage rather than implying full ingestion.
- Verify literal bytes against original source tables, not a generated summary. Exercise golden fixtures, malformed/truncated/oversized messages, unknown version/field behavior, network interruption, retransmission and old/new compatibility wherever applicable.
- Keep branch-only source/implementation facts provisional until verified on main. A completed source map is retrieval guidance, not proof that a protocol claim is correct.

## Persistence and concurrency

- Identify transaction boundaries, isolation/locking assumptions, ordering, idempotency rules, uniqueness constraints, migration direction, backfill and rollback/restart behavior. Check how old/new application versions coexist and what happens after partial writes.
- Test simultaneous operations, duplicate requests, stale reads, retries, partial failure, integrity violations and recovery paths as applicable; a passing happy-path test does not establish these invariants.

## Security and authorization

- Follow untrusted inputs, caller identity, roles, tenant/resource ownership and secret material from origins through enforcement points to persistence, external calls and output sinks. Inspect middleware plus service-level resource checks, serialization and error disclosure, not just endpoint annotations.
- For suspected vulnerabilities, establish threat actor, reachable entry, prerequisites, exact failed boundary, counterevidence and impact. Try to disprove every candidate with actual guards, tests and safe reproductions. Missing evidence is uncertainty, not a confirmed exploit.
- Avoid exposing real secrets and destructive testing. Propose the smallest mitigation that restores the boundary, add negative authorization/tenant isolation tests and identify residual risks. Consequential policy changes remain user decisions.

## Code and change review

1. Resolve the actual comparison base from explicit instruction, preserved review base or verified PR target; do not treat an upstream-tracking branch as the target by default. Include committed diffs and relevant staged, unstaged and untracked content without double counting or erasing pre-existing user work.
2. Independently assess **correctness** (edge/failure, lifecycle, resource leaks, races, data integrity, caller regression), **requirement fit** (each applicable REQ/example/acceptance criterion and unauthorized behavior), and **repository fit** (ownership, conventions, public interfaces, avoidable complexity).
3. Trace each proposed finding through real code and try to disprove it. Name locations, severity, concrete failure conditions, evidence and verification limits; distinguish concerns and hypotheses from demonstrated defects. Drop findings contradicted by guards or test evidence.
4. For high-risk changes, report coverage gaps explicitly and identify material unresolved constraints. Do not declare comprehensive safety from a scoped review.

## Pair-programming boundaries

Pair mode (AI-led, Developer-led, Learning Mode) requires explicit selection once if missing and persists in the conversation. Inline execution defaults without a question; subagents require explicit request. In Developer-led and Learning Mode, the user owns production code edits. Learning Mode begins with the user's design and adapts hints without withholding directly requested answers. Always review the user's actual files, not an earlier example snippet.
