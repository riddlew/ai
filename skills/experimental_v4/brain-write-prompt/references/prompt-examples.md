# Illustrative prompt examples

Examples are not project facts, mandatory templates or authorization to run anything.

## Existing HTTP client: one clarification batch

Initial request: "Add retry support to the existing HTTP client."

| # | Decision | Recommended answer and rationale |
|---|---|---|
| 1 | Change strategy | Surgical edits preserving current ownership, APIs and structure; avoid broad refactoring. |
| 2 | Behavior | Have brainstorming resolve retryable failures, attempt limits, backoff and idempotency; don't assume safe retries for non-idempotent requests. |
| 3 | Compatibility | Preserve current behavior when retries are disabled. |
| 4 | Dependencies | Reuse existing infrastructure; consult before new libraries. |
| 5 | Tests | Collaboratively plan success, exhaustion, non-retryable failures, cancellation and regression cases; select test levels and independent expected results. |
| 6 | Git workflow | Identify coherent commit boundaries and draft messages and a final MR description; do not commit or push. |

Reply: "Accept all except #4; a new dependency can be considered if justified."

Copy-ready result:

```text
/brain-brainstorm

Explore how to add configurable retries to the existing HTTP client.
Inspect the current implementation and callers first. Prefer surgical
changes preserving existing ownership, public APIs, structure and naming.
Avoid unrelated refactoring. Compare any necessary new dependency with
reuse of existing infrastructure before recommending it.

Resolve retry eligibility, attempt limits, backoff, cancellation and
idempotency with me; do not assume non-idempotent operations can be
retried. Preserve current behavior when retries are disabled.

Collaboratively propose test cases and suitable test levels covering
successful retries, exhaustion, non-retryable failures, cancellation and
regression of existing behavior. Identify independent expected outcomes.

Recommend implementation increments and logical commit boundaries.
During later authorized implementation, tell me when each boundary is
ready, draft a Git commit message, and provide a final MR description.
Do not stage, commit or push. Do not edit production code now.
```

The output defers actual retry semantics to brainstorming rather than inventing them. If the implementation workflow later uses these decisions, the user explicitly authorizes implementation and existing policy still applies.

## Small settled fix: zero clarification rounds

Input includes a specific reproduction, expected behavior, existing constraints, test expectations and Git workflow. Example portable output:

```text
Fix the export command so an empty result is emitted as [] rather than
null. Preserve the existing public interface, architecture and formatting
for nonempty results. Make the smallest necessary change; do not introduce
dependencies or refactor unrelated code. Add a focused regression test
and run relevant existing tests. Report actual results and any checks
you could not run. Suggest a commit message but do not commit.
```

## Audit an existing prompt

Input: "Implement the new API. Don't change any existing code. Redesign the existing API handler for better separation."

Raise the conflict between prohibiting edits and redesigning the handler in the same numbered batch as compatibility, acceptance and workflow omissions. Recommend preserving the current handler and extending it surgically unless redesign is explicitly selected. If the user selects redesign, clarify affected scope and migration constraints without reopening settled decisions. Output the revised complete prompt only when requested; an audit-only request receives findings.

## Read-only review or diagnosis

Input: "Find why message delivery occasionally duplicates." Do not turn diagnosis into implementation. Consider ordering, retries, idempotency, concurrency, actual logs and reproducible evidence, then produce a scoped investigation prompt with authorized experiments, competing hypotheses, and a report of the root cause or unresolved evidence. No automatic fixes or Git mutations.

## Recurring preference

When a user repeatedly asks for logical commit boundaries and draft MR messages, suggest storing that preference in the appropriate personal or project instructions separately from the generated prompt. Do not write those instructions or assume the preference is universal.
