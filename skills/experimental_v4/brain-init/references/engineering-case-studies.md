# Optional engineering case studies — Brain v5

These are **task examples**, not mandatory workflow stages or documents. Load only a case relevant to the actual request. Technical contracts and user decisions come from the real repository and authoritative source, not these illustrative details.

## Binary protocol with compatibility and partial failure

A substantial change adds a packet type to an existing transport. In brain-brainstorm, inspect packet encoders/decoders and existing tests first, then resolve transport ownership, version compatibility, acknowledgement/retry semantics, unknown-field behavior, maximum payloads, timeout and partial-send recovery. Treat bytes, endianness and reserved fields as sourced requirements, not implementation guesses. For a complex protocol, optionally write a spec with normative REQ IDs and exact packet examples, then a plan naming current writers/readers and test boundaries. In brain-implement, verify literal byte-level golden fixtures, malformed/truncated packets, old/new consumer compatibility, idempotency and error paths. Do not mandate approval metadata or an automatic update between stages.

## ZPL label library with YAML and TCP printing

The user wants rendered labels from YAML with optional TCP/USB output. Locate a persistent authoritative ZPL command reference; use manual brain-update when the user wants its section-level source map and topic knowledge, not on each planning document write. Brainstorm exact label elements, encoding and unsupported formats, YAML validation, preview vs direct printing, connection failure and retry semantics. Keep exact ZPL command bytes (rather than generic summaries) traceable to original sections; avoid guessing printer capabilities from a sample. Implement in coherent units: configuration validation, independent ZPL rendering, then transport, including negative cases and exact bytes. The user may go directly from brainstorming to implementation for the next small feature, or use optional spec/plan for the protocol-heavy part.

## Concurrent state and persistence migration

A cancellation or order-processing change crosses transactions and worker state. Discover actual database ownership and existing migration path, then decide consequential semantics: concurrency conflict, idempotency, rollback after partial failure, schema compatibility with older workers and recovery after restart. If the user chooses a new strategy during implementation, create one focused amendment referencing the specific superseded plan anchor only when warranted. Implement with transaction/locking and integration tests, including simultaneous operations, duplicate requests, stale readers and rollback. A green happy-path test is not evidence that these invariants hold.

## Security-sensitive API change

Trace identity through middleware, service checks, persistence queries and outbound responses; include resource-level authorization/tenant isolation, malformed inputs, negative access paths and secret/error disclosure. A user-approved endpoint shape does not authorize silently weakening an existing policy. For high-risk work load detailed security/code-review procedures and obtain source-grounded evidence. The absence of a formal review gate does **not** remove the need for rigorous verification or consultation on consequential security choices.

## Cross-session Opus to Sonnet continuation

Brainstorm established decisions in Opus, store a short authoritative decision record if no spec exists, and create a handoff pointing to it only when a new session requires continuity. Sonnet reads that record, applicable sources and actual current code; never treat the handoff as verified implementation. On a feature branch, manual brain-update keeps branch-only implementation facts pending until verified in main. Use one optional execution record for multi-session progress, not a parallel approval ledger.
