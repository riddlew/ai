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

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Pair programming — pacing, review and continuity


| Choice | Modes | Controls |
|---|---|---|
| Pair programming | **AI-led (recommended)**, **developer-led**, or **Learning Mode** | Who edits code and whether Claude proposes implementation first |
| Execution | **Inline (recommended)** or **subagents** | Who carries out Claude's research/review |


## Informal coding and review without a plan


- **AI-led:** Only an explicit implementation request authorizes Claude to edit. Feedback or review requests alone are read-only. For authorized edits, keep the existing bounded changes, diff/test evidence and user checkpoints.
- **Developer-led:** Claude suggests code, while the user writes it. Review the user's real work and preserve the usual implementation checkpoints.
- **Learning Mode:** The user proposes, implements and debugs first. Claude mentors and reviews, without automatically revealing solution code or editing files.


## Dependency-aware Spring Boot example


**Overview:** Show the planned responsibility and request flow, concrete class structure, and missing dependencies. Explain why a cancellation service is warranted by actual complexity, not hypothetical future patterns.

**Possible sequence (adapt to repository and governing plan):**

1. **Prerequisites:** Check existing entity and repository contracts. Introduce missing `OrderNotFoundException`, `OrderCannotBeCancelledException` and any agreed status eligibility behavior **before** the service calls them. Verify the slice, pause for review.
2. **Service:** Explain the outline, constructor injection and cancellation orchestration, then present a coherent implementation and focused unit tests. Explain transactions, idempotency, `@Transactional`, and JPA dirty checking rather than calling `save()` unnecessarily. Verify, review and wait.
4. **HTTP:** Prefer an existing central exception handler over another competing one. Add a controller endpoint only when its service contract exists; verify response codes. Pause at coherent boundaries.
5. **Integration:** Verify persistence, rollback, endpoint errors and conflicting updates. Use the production database engine/Testcontainers where necessary, and distinguish executed tests from proposed coverage.

A test-first red stage is normal **during** an increment; finish with a buildable, verified boundary (or mark blocked) before treating it as complete. A conceptual overview may name future types, but **ready-to-paste code cannot depend on missing types** at a checkpoint. Group connected dependencies rather than inventing one-method-per-turn bureaucracy.

## Shared checkpoint dialogue

**Start:** `Next: add the two exceptions that the cancellation service will use. They're domain exceptions, not HTTP handlers. Verify compilation and the related failure-path tests.`

## Reuse existing execution history

## Verification and handoff

- For AI-led, tests may follow test-first red/green; do not fabricate a red result where a test already passes.
- For developer-led, source review and tests may reveal deviations; discuss the user's actual implementation rather than overwrite it.
- For final review, follow proportionate `brain-review-code` rules and the confirmed inline/subagent selection. Committing requires separate explicit authorization.
