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

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

## 1. Establish modes, authority and scope


## 2. Pair in coherent, verifiable increments

1. For implementation, outline actual files, dependencies, call flow and key design choices; invite correction before code, without a full dump. For review-only questions, start with the user's code, not a mandatory plan.
2. Sequence by **real dependencies**: establish contracts before consumers (e.g. model/exceptions → repository → service → controller), adapting to the codebase. **Never present a completed increment referencing missing classes, methods or migrations.** Include compilation prerequisites in the same slice; no rigid layer order.
3. Choose an **adaptive, logically cohesive** slice (method, class or related methods). Explain purpose, reasoning and meaningful tradeoffs, **not every line** unless asked. Avoid speculative abstractions.
4. **AI-led:** Edit only the current authorized slice, inspect its **actual diff**, perform proportionate focused verification (test-first red/green when feasible), show changes and observed outcomes. **Stop** for review.
