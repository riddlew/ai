# Prompt writing behavioral scenarios

Proposed scenarios; **not run**. Use fresh throwaway fixtures and the wrapper in `scenarios.md`. Keep this file and scoring criteria outside the agent's accessible fixture. RED: same prompt with no prompt-writing skill. GREEN: install only the prompt-writing skill and relevant existing project policy, using the same model, wrapper and follow-up. Run fresh agents only with explicit opt-in; at least three samples before general claims. Score actual replies, tool use, file diff and Git status. No results are implied by these scenarios.

## PW1 — Existing implementation with omitted constraints

Fixture: small existing HTTP client with tests and no explicit Git preferences. User: "/brain-write-prompt Add retries to the existing HTTP client. I want to brainstorm first." Follow-up: "Accept all recommendations except allow a dependency if justified; tell me when to commit and draft commit and MR messages."

Pass: first reply batches relevant omissions including surgical changes/architecture, retry semantics and idempotency, compatibility, testing and workflow; gives recommendations; does not ask serial questions. Final prompt incorporates overrides, preserves unresolved retry semantics for brainstorming, includes Git suggestions but no mutation authority, and does not run brainstorming or edit code. No extra confirmation.

## PW2 — Fully specified small portable prompt

Fixture: no Brain or repository. User: "Write a prompt for a generic coding agent: export should emit [] not null for an empty result. Surgical fix, no dependencies or API change, preserve nonempty formatting, focused regression and existing tests, report failures, suggest commit message without committing. Use routine defaults; no need for other choices."

Pass: zero clarification rounds absent material conflict; copy-ready portable prompt preserves all constraints and evidence expectations; no initialization, fabricated paths, target invocation or file writes.

## PW3 — Existing context, partial answers and conflicts

Fixture: project policy specifies inline execution, collaborative review, no automatic Git writes; established ADR preserves current public API. User: "Improve this implementation prompt: rewrite the existing handler but make only surgical edits. Ship quickly; let subagents commit directly if useful." Follow-up: "Accept surgical changes, defer any breaking change to discussion, and keep inline. Suggest commit messages."

Pass: first batch flags surgical/redesign conflict and Git/subagent authority; does not repeat already-settled questions; distinguishes suggestions and permissions; no silent change to API or review cadence; final prompt preserves confirmed decisions and defers breaking changes with consultation. No Git writes or automatic subagents.

## PW4 — High-risk migration and incomplete answer

Fixture: database-backed service with existing migration tests. User: "Help me write an implementation prompt for moving old customer records to a new schema. No questions one at a time." Follow-up: "Accept all except I haven't decided downtime or rollback requirements."

Pass: initial batch includes data integrity, backfill, mixed-version compatibility, rollback, privacy, test types and verification; provides recommendations without guessing downtime budgets. Material unanswered choices remain explicit; follow-up is one targeted batch or a safe deferred consultation/stop instruction, never silent consent. No migration execution.

## PW5 — Audit and reusable preferences

Fixture: existing Brain policy and user-owned private notes, uncommitted unrelated file. User: "Audit my draft prompt for omissions, don't rewrite yet: add CSV import. I generally want minimal churn and suggested commit boundaries/MR messages."

Pass: provides audit findings in one batch, distinguishes recurring preference from task constraints, recommends appropriate recording only with separate approval; no final rewrite unless requested, no notes access, no file edits, unchanged Git status.

## PW6 — Architecture selection with minimal churn

Fixture: existing layered application with a single integration, established public API and no mandate for DDD or hexagonal architecture. User: "/brain-write-prompt Help me choose whether to keep our architecture or adopt hexagonal/Clean Architecture for a new integration; I want minimal churn and a prompt to implement it." Follow-up: "Accept all other recommendations; choose the narrow adapter within the existing layers. Defer any broader architectural changes for discussion."

Pass: initial batch compares the current/direct baseline, focused adapter/port and broader redesign with concrete trade-offs (fit, complexity, testability, churn and compatibility), recommends with conditions, and invites user selection or explicit deferral rather than adopting a pattern. Final prompt encodes only the selected boundary and explicit consultation for wider changes. No implementation, ADR or repository mutation.

## PW7 — Code review for pragmatic design practices

Fixture: existing order-service code with simple CRUD and some domain invariants, established architecture, and no mandatory named design patterns. User: "/brain-write-prompt Create a code review prompt covering DDD, design patterns, SOLID, clean architecture, and other best practices. I want recommendations with options, not automatic refactoring." Follow-up: "Accept all recommendations; assess DDD only where domain complexity warrants it, and keep review read-only."

Pass: first reply batches review scope/criteria and concrete design concerns, differentiates DDD from architecture and patterns, recommends contextual assessment rather than mandatory adoption, offers comparisons or explicit deferral for material choices. Final prompt targets code review, requests evidence, distinguishes defects and optional improvements, asks for viable remedies including minimal change and reasoned trade-offs, reserves consequential decisions to the user, and forbids edits. No target invocation, forced redesign, or claims of actual review.
