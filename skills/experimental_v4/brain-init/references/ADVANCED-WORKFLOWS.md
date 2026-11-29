# Detailed Brain engineering workflows

These are optional end-to-end examples. They retain the substantive engineering checks from the earlier v4 usage guide, but **do not** recreate its document approval states, repeated `brain-update` calls, mandatory plans or per-increment sign-offs. Exact repository state and designated authoritative sources always take precedence over examples.

## 1. Binary protocol feature across a client/server boundary

**Situation.** The project adds a message to an existing binary protocol. The intended behavior is partly unsettled, and the public wire format and older peers must remain compatible.

**Brainstorm.** Read transport encoders, decoders, call sites, tests and authoritative protocol revisions before questioning the user. Distinguish the existing packet envelope, sequence/acknowledgement model and ownership from desired changes. Resolve only consequential choices: command initiation, connection/session ownership, feature negotiation, how unknown message types are handled, retries, timeout behavior and partial send/receive semantics. Consider alternate designs with tradeoffs against established architecture. Capture unchanged behavior and non-goals explicitly.

**Optional spec.** For complicated messages, define precise requirements for lengths, field offsets and types, endianness, reserved fields, checksums, ordering and error behavior. Give concrete examples using literal packet bytes for normal, truncated, malformed, duplicate, stale and unsupported-version messages. Cite the original standard's exact section/table/revision and name the test boundary for every example. Do not derive expected bytes solely from the implementation.

**Optional plan.** Map writer and reader owners, threading/lifecycle and error surfaces. Identify minimal changes and integration points, migration or version rollout, and effects on other commands. Separate user-established architecture from illustrative helper names. Do not introduce a new transport abstraction without an actual requirement.

**Implementation.** Work in coherent, compiling slices. Run literal golden-vector tests for both endpoints, a mixed-old/new-peer compatibility test, negative tests for malformed/truncated frames and relevant concurrency/timeout behavior. Inspect all callers and changed defaults; include cleanup or rollback where applicable. Report actual tests run and unresolved source coverage. Neither a prior spec nor a plan is mandatory for a small settled wire fix; the technical verification still applies.

## 2. Investigate and fix a server-to-client message bug

**Situation.** A client receives a malformed message or decodes one field incorrectly.

Start with expected versus observed bytes, log/trace evidence and an exact reproduction. Track the value from source through encoding, transport and decoding; compare authoritative field widths, byte order and state transitions. Form competing hypotheses (incorrect offset, stale length, version mismatch, truncation, signedness, race) and choose a test that discriminates them. Do not implement a cast at the final failure site until the data's origin and desired contract are understood.

When authorized to fix, add a regression vector that fails for the observed cause, apply the narrowest correction at the correct owner, and run adjacent end-to-end and compatibility checks. If a fix fails, gather new evidence and reconsider the hypothesis. Do not repeat equivalent patches or impose a numerical retry quota. Only ask the user when a consequential protocol or behavior decision is unresolved. Record durable protocol findings through explicit `brain-update` if the user later requests it.

## 3. ZPL printer library with YAML configuration and transports

**Project intent.** Generate predictable ZPL labels from typed commands and YAML, optionally preview them, and print over TCP or USB in later feature cycles.

**Source knowledge.** Keep a stable authoritative ZPL manual available and map exact commands, arguments, units, encoding and firmware/model limitations into source-section-aware knowledge. A brief summary of the manual is not proof of byte-level correctness. The user invokes `brain-update` only when they want to ingest or refresh durable knowledge; routine brainstorm/spec/plan changes do not trigger it.

**Feature cycle: basic text label.** Discuss coordinate system, units, font and encoding defaults, output framing, escaping and preserved API behavior. If complex, write testable requirements for exact `^XA`/`^XZ` framing, coordinates, text and unsupported characters. Implement a pure render path first. Compare exact output bytes against verified examples rather than the code's own expectations.

**Feature cycle: YAML.** Decide schema, defaults, invalid and unknown key policy, order, paths and error messages. Keep YAML validation separate from ZPL encoding. Test valid labels, malformed files, missing fields, wrong types and common user mistakes. Do not infer printer behavior from what YAML accepts.

**Feature cycle: TCP and optional USB.** Resolve timeout, connection ownership, reconnect, partial-send and retry/idempotency semantics. Treat transport failures independently from rendering; test interrupted connections and error propagation. Don't silently resend a possibly printed label without deciding duplicate-print behavior. Introduce USB-specific dependencies or lifecycle only when the user actually chooses that transport.

**Continuation.** A later session reads a compact handoff plus authoritative decisions and current code. It can use `brain-implement` directly for a settled next feature. Preserve unresolved decisions without inventing them; plan documents and task trees are optional.

## 4. Refactor a tangled architecture without an unapproved redesign

Begin with an evidence-based `brain-review-architecture`. Trace actual responsibilities, dependencies, ownership, configuration, tests and prior architecture findings. For discovery, identify bounded candidates and measurable costs without automatically selecting one. For a focused review, evaluate the selected area, compare the smallest viable internal simplification against competing designs, and identify migration or rollback implications.

Discuss changes that would move lifecycle ownership, alter public contracts, persistence, data flow or security boundaries in `brain-brainstorm` if unresolved. A specification/implementation plan can clarify a risky refactor, but is not required as an administrative stage. Implement in testable behavior-preserving slices; inspect callers and regression coverage before removing old paths. Avoid unrelated reformatting, classes or speculative extensions. Run appropriate integration and compatibility checks and stop at the requested scope.

## 5. High-risk authorization, persistence or concurrent state

For a cancellation workflow, inspect identity propagation, authorization at the resource boundary, state ownership, database transaction and retry behavior. Resolve only unsettled policies: who may cancel, concurrent conflicts, idempotent repeated requests, expected error response and cancellation after external side effects.

Document invariants if they help: no unauthorized tenant/resource modification; exactly which state transitions are valid; no lost update; consistent rollback on partial failure; compatibility with old writers, schema and events. Map each invariant to negative/edge and integration tests. Verify simultaneous requests, stale readers, duplicate deliveries, transaction rollback, migrations and restart recovery where applicable. A passing happy-path test does not prove these guarantees.

Use actual logs, queries and code evidence. Disprove suspected security flaws before reporting vulnerabilities. Avoid secrets and destructive tests. A material contract or ownership change requires user decision even when no spec/plan approval state exists.

## 6. Review a pull request and re-review its correction

Determine exact source/target SHAs and the true merge base. Inspect committed changes plus relevant staged, unstaged or untracked content when in scope. Check PR description, applicable requirement examples and decisions, actual code/callers/tests, CI results and prior review threads.

Assess correctness, requirement fit and repository fit separately. Trace failure hypotheses through code and counterevidence; avoid style-only findings. Account for edge cases, cleanup, concurrency, data integrity and public compatibility. For each supported issue identify severity, location, reproducible conditions, impact and evidence. Missing tests and unknown assumptions are not automatic confirmed bugs.

After changes, validate each open finding against the updated diff and newly affected code. Do not blindly repeat previous comments or claim that a workflow passed without checking its run and SHA. Give a qualified merge recommendation if requested. Review work is read-only; never post comments, approve/merge or modify production code unless explicitly authorized through another task.

## 7. Change established design during implementation

Suppose the implementation plan used synchronous dispatch and the user now selects asynchronous messaging. Separate affected work from verified independent work. Record the new behavior, rationale, affected interfaces, delivery semantics, concurrency, compatibility and tests. For a meaningful durable change, create a focused plan amendment with `amends: [PLAN-001]` and `supersedes: [PLAN-001#dispatch-strategy]` where the original anchor exists. The original remains authoritative for everything else. Detect duplicate or conflicting supersession; never choose by timestamp.

Reconcile only affected requirements, design and task references; preserve stable IDs. No approval status transition, parent-hash cascade or automatic `brain-update` is required. Resume implementation after any unresolved consequential decision is answered and the updated scope is explicitly authorized. Verify the actual diff, previous user edits and existing tests instead of relying on a stale execution note.

## 8. Switch models and resume in a new session

When finishing a complex Opus brainstorming session, save a concise *authoritative decision record* if no specification exists. An optional handoff references those decisions and existing source paths, records unresolved material questions and the next requested action, and excludes copied normative text. A later Sonnet implementation session reads that record, applicable original sources and current Git state. The handoff is not verification of source behavior, plan approval or permission for additional changes.

For large multi-session changes, optional `execution.md` retains true review base, actual completed/remaining behavior, last verification evidence, blockers and relevant amendments. Avoid multiple competing progress ledgers. Follow the user-selected pair-programming authorship mode if pairing; inline/subagent execution mode is independent.
