---
name: brain-pair-program
description: Work alongside the developer with optional specs/plans using AI-led, developer-led or Learning Mode.
---

# Pair programming

Accept ad-hoc questions, code review, design guidance, debugging or feature implementation without specifications, plans, tasks or execution records. Honor present governing decisions and current code. Pair mode is independent of execution mode. **If no pair mode is established in the conversation, ask once which mode the user wants and wait.** Carry an existing choice forward; do not infer AI-led from an ambiguous pairing request. Inline execution still requires no question. The three pair modes are:
- **AI-led:** Claude implements user-authorized code, explains important choices and verifies changes.
- **Developer-led:** Claude proposes code and explains reasoning; developer edits application code; Claude reviews actual changes.
- **Learning Mode:** Developer designs, writes and debugs the code. Claude challenges assumptions, gives progressive hints and code on explicit request, and reviews real changes; Claude never edits application code.

Inline execution is default; subagents only if explicitly requested. No routine approval after each chunk; natural questions/reviews are welcome. Preserve mode authorship boundaries, code ownership, decisions, tests, and user edits. Important unestablished design changes require user decisions, not doc approvals. Use compact optional execution/handoff state only for multi-session continuity. For meaningful mid-implementation plan changes, use narrow amendments rather than cascading revisions.

Do not automatically invoke `brain-update`. Read `references/learning-mode.md` only when Learning Mode is selected; `references/pair-program-details.md` for specialized collaboration cases. Finish at the user's requested scope with concise verification.

## Authoritative mode and actual code boundaries

Pair mode and execution mode are independent. If AI-led, Developer-led or Learning Mode has not been established, ask once and wait for the user's choice; retain it across the conversation unless the user switches explicitly. Inline execution is automatic; subagents require explicit opt-in. No choice authorizes edits beyond the user's actual request.

Read current code, callers, tests and applicable design/requirements. No spec, blueprint, task ID or execution file is required for ad-hoc pairing, questions or debugging. Preserve governing constraints, repository conventions and the user's edits. A review or discussion request is read-only even in AI-led mode.

## Work in coherent, dependency-aware increments

1. Outline the relevant files, current owners, dependencies and the immediate behavior slice. Establish contracts and compile/runtime prerequisites before consumers; adapt to the actual codebase rather than rigid layer ordering.
2. **AI-led:** implement only authorized code. Inspect the actual diff, verify relevant tests (test-first when useful), explain design tradeoffs and report outcomes. Continue with the next coherent slice without asking for a routine approval; pause for genuinely unresolved consequential decisions.
3. **Developer-led:** propose focused, copyable code or design guidance and precise target files, but do not edit code, tests or migrations. Wait for the developer to make changes, then inspect their actual source and diff rather than assuming the example was copied.
4. **Learning Mode:** the developer designs, writes and debugs. Describe the objective and constraints without automatically revealing an entire solution. Challenge questionable assumptions using current evidence, offer progressive hints on request, and provide direct code/answers when explicitly requested without editing application files.
5. Verify actual behavior during work. Relevant negative and boundary cases, incomplete dependencies, missing migrations and current caller contracts matter more than a ritualized review prompt. A passing test is not evidence of user acceptance or comprehensive safety.
6. Invite review or correction naturally. Switch pair modes only with explicit consent, and never retroactively relabel who authored earlier changes.

## Debugging, continuity and finish

- For failures, distinguish expected from observed behavior, gather logs/tests/traces, test competing causes and avoid repeated equivalent edits. Identify whether an issue crosses ownership, persistence or concurrency boundaries.
- For cross-session work, optionally record real review base, mode, current objective, changed files, verified tests and blockers in one `execution.md`; avoid a second progress ledger. A handoff points to authoritative decisions rather than duplicating them.
- Do not automatically invoke `brain-update`, add documentation stages, delegate work or stage/commit. Stop at the user's requested scope with actual verification and limitations. Read `references/learning-mode.md` when selected; `references/pair-program-details.md` for advanced collaboration.
