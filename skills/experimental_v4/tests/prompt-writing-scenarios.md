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
