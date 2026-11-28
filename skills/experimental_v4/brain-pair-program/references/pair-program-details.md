# Pair-programming details (v4)

Pair programming supports informal code review/debugging and larger features with or without documentation. Select AI-led (default), developer-led or Learning Mode when not already chosen. Inline is automatic; subagents are explicitly opt-in and cannot violate code authorship rules.

AI-led implements only after explicit user authorization; explain meaningful choices and run proportionate tests. Developer-led supplies ready-to-copy code and reasons but developer edits; inspect actual resulting files rather than assuming suggestions were applied. Learning Mode supports the developer's independent ideas and debugging before direct code is requested; Claude never edits application code or tests.

An existing order cancellation feature, for example, might involve repository state, service eligibility, HTTP adapters and optimistic locking. Inspect real owners and tests; adapt order to actual dependencies rather than inventing a mandatory layered sequence. Discuss material new design decisions with the user. No approval pause after each increment; natural review and question pauses remain.

Keep optional execution/handoff files concise; do not require them for standalone review. Do not invoke `brain-update` automatically. Finish when user's requested pairing scope is complete.

## Adaptive collaboration and real-code review

A pair request without a selected pair mode requires one question: AI-led, Developer-led or Learning Mode? This is separate from inline/subagents; the latter defaults inline without asking. Informal coding/review needs no spec, plan, task IDs or progress file.

AI-led: edit only after an explicit implementation request. Follow existing owners/dependencies, implement coherent buildable slices, run focused tests, inspect actual diffs and explain meaningful decisions. No routine approval after every slice; pause for consequential unresolved decisions or natural requested review.

Developer-led: provide specific copyable code and file locations but do not edit production code/tests. Wait for the developer's changes and then review the actual files/diff and observed tests, never assuming a proposed snippet was copied unchanged.

Learning Mode: developer designs, codes and debugs; offer progressive mentoring and full solutions on request, without editing application files. Read learning-mode.md for deep cases.

Across modes, establish contracts before dependent consumers, never present code referencing missing classes as a completed slice, honor Git/worktree/dirty-file boundaries and differentiate executed tests from suggestions. Reuse optional execution.md (shared with brain-implement) for true review base, verified completed/remaining behavior, blockers and explicit mode changes; do not create a parallel pair ledger or per-slice approval log. No automatic brain-update.
