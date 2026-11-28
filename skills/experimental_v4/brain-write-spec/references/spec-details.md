# Optional specification details (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

Use when a durable behavioral contract helps implementation, verification or session continuity; direct `brain-implement` is valid without it. Read established user decisions, authoritative technical sources, relevant current behavior, callers and tests. Separate required observable results from existing implementation facts and optional technical choices.

Define compact, stable `REQ-001`, `REQ-002`, etc., and concrete `E1`, `E2` examples for normal, edge, failure, compatibility and unchanged behavior. Each example identifies given state/input, action and expected observable output. Specify exclusions and meaningful verification, not unnecessary code architecture. Preserve stable IDs in edits.

Write new `02-specifications/` files through `brain-tool doc new --kind specification` when useful. No approval-state metadata or parent hashes. For established changes to an existing feature before implementation, update only affected sections. For a material mid-implementation change, prefer a focused amendment with `amends` and `supersedes` pointing to the exact original requirement anchor. Do not require reapproval of unrelated documents.

Never automatically invoke `brain-update`. Ask the user only for unresolved consequential behavioral decisions, not for administrative approval of the document.

## Evidence-to-requirement method (substantial and high-risk specifications)

Classify each input as **established decision**, **verified repository fact**, **open consequential decision**, or **implementation discretion**. Current code establishes present behavior, not necessarily desired behavior. Reuse the canonical terms, existing user decisions, applicable ADRs and authoritative source documents; preserve stable IDs when editing and do not fabricate a new service/ownership boundary. When the user moves from brainstorming into specification writing, the *settled decisions* carry forward without separate status approval; unresolved choices do not.

Write general rules/invariants before examples. Give every normative behavior, limit, ordering rule, failure guarantee, permission boundary or compatibility obligation a stable REQ ID. Use concrete E-numbered examples with given starting state/input, action and exact observable outcome, including relevant normal, empty/limit/duplicate, invalid/unauthorized, conflict/partial failure and unchanged behavior cases. The examples are not a substitute for general invariants; derive expected results from decisions and authoritative contracts, not simply the current implementation. Do not invent an expected result when it depends on an open user decision.

**Verification mapping:** map each applicable requirement and each example to a meaningful existing test boundary (unit/integration/protocol/compatibility/system). State what is observable and what remains unverified. For high-risk contracts, include relevant negative and regression cases: authorization isolation, concurrency ordering/idempotency, persistence/migration behavior, exact wire bytes/field formats, error semantics, version interoperability and resource cleanup. Avoid creating a new testing layer merely to satisfy a document convention.

**Quality check before finishing:**
1. Every required behavior and material failure path has a testable example or an explicit unresolved decision.
2. Every example has a traceable governing requirement and a proposed verification boundary; identifiers are unique and stable.
3. Current implementation facts are separated from desired rules, and any authoritative source/version/section is identified.
4. Exclusions reflect only actual user choices. Explicitly preserved surrounding behavior is visible.
5. No example silently settles an unresolved decision, and no requirement conflicts with a governing source or amendment.

For a complex specification, review it from the perspective of a future implementer: could they implement and test without inventing behavior? Use a builder-style self-review or an explicitly requested reviewer, never a mandatory approval step or default subagent. Write to the owning specification file, update relevant references without unrelated rewrites, and never call brain-update automatically. If an implementation-stage change replaces a specific established behavior, use a focused, anchored amendment only when the durable information warrants one.
