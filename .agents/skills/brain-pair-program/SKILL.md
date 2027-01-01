---
name: brain-pair-program
description: Pair-program planned or informal coding in adaptive increments. Choose AI-led (recommended), developer-led, or Learning Mode; explain and review each increment.
---

# Pair Program

Resolve `${SKILL_DIR}` to this `SKILL.md` directory, including in references. Substitute its absolute path in commands before execution. Codex does not set this shell variable.

Use as an **alternative** to `brain-implement` when the user wants to shape the code while building it. All three modes use coherent, verifiable increments with deliberate user code-review checkpoints; these are distinct from feature-document acceptance. **AI-led** (recommended): Codex writes code. **Developer-led**: user writes code, Codex designs, teaches and reviews. **Learning Mode**: user designs and codes first, with Codex mentoring and reviewing.

## 1. Establish modes, authority and scope

1. **At the beginning**, ask: "Pair mode: **AI-led (recommended)**, **developer-led**, or **Learning Mode**?" **Wait** if unspecified; don't infer choice from a stale record. Switch only with user consent. **Developer-led and Learning Mode forbid Codex editing production code, tests or migrations.**
2. **Independently**, default to `inline` execution without asking; implementation and review subagents require explicit user request; automatic read-only context rehearsal is separate and must respect the selected authorship and Learning Mode. Pair mode controls authorship and guidance; execution mode controls delegation. Subagents cannot bypass user authorship or consequential decisions.
3. Inspect actual code/tests, Git and existing Brain decisions; read specs, plans, tasks and `execution.md` **when present**. A **spec or implementation plan is not required** for informal coding, review or small settled changes; use the user's goal and edits. **Do not invent plans or task IDs.** Respect established requirements, original review base and worktree authority. For substantial/design-sensitive implementation inspect relevant contracts and risks; an optional implementation design can help but is not a prerequisite. Discussion or review **does not authorize AI-led code edits**.

## 2. Pair in coherent, verifiable increments

1. For implementation, outline actual files, dependencies, call flow and key design choices; invite correction on consequential unsettled choices before code, without a full dump. For review-only questions, start with the user's code, not a mandatory plan.
2. Sequence by **real dependencies**: establish contracts before consumers (e.g. model/exceptions → repository → service → controller), adapting to the codebase. **Never present a completed increment referencing missing classes, methods or migrations.** Include compilation prerequisites in the same slice; no rigid layer order.
3. Choose an **adaptive, logically cohesive** slice (method, class or related methods). Explain purpose, reasoning and meaningful tradeoffs, **not every line** unless asked. Avoid speculative abstractions.
4. **AI-led:** Edit only the authorized slice, inspect its **actual diff**, perform proportionate focused verification (test-first red/green when feasible), and show the actual diff and executed test results, then **wait for user review/approval or revisions** before the next increment.
5. **Developer-led:** Show focused copyable code and file locations but **do not edit code/tests**. Wait for the user's implementation; then inspect **their real files and diff**, including deviations, and run or inspect authorized checks. Never assume they copied the example. Discuss findings and **wait for user review or revisions** before advancing the pairing exercise.
6. **Learning Mode:** Present the next established or user-chosen increment's objective **without revealing code**. Invite the user's design first. Proactively flag possible knowledge gaps without giving away the solution. Discuss tradeoffs, offer adaptive hints and debugging help, and give code or direct answers **on request**. Review real edits; occasionally check understanding without quizzes. **Read `${SKILL_DIR}/references/learning-mode.md` whenever selected.**
7. Test throughout, not only at the end. Invoke `brain-test` inline (or read its skill/reference if invocation is unavailable) to reuse or jointly plan risk-proportionate coverage, execute authorized checks, and assess test quality/mutation effectiveness where warranted. Discuss consequential gaps and test types with the user before affected substantial work. Developer-led and Learning Mode still forbid Codex editing tests or production code; propose or mentor only as the selected mode allows. No extra approval cadence. Intentional red tests may exist during work, but **do not mark an incomplete/non-buildable increment done**. Resolve missing dependencies or report a precise blocker. Never invent test results.

## 3. Review and revisions

- **After each coherent increment in all three pair-programming modes**, show the real diff or observed user edits, relevant explanation, tests and limitations, then **ask for user review/approval or revisions and wait** before the next increment. A "continue" response accepts only that reviewed increment; it does not authorize Codex to edit in developer-led/Learning Mode. These are meaningful code-review checkpoints, never document approval-state transitions.
- Welcome feedback and small reversible corrections. Changes to **established requirements or binding design** (behavior, API, persistence, concurrency, ownership) require a user decision if not already settled; preserve unaffected work. Update governing documents directly through their owners or use a focused amendment when useful, without reapproval cascades.
- For tracked feature work, use **the existing** `.brain/features/NNN-<stub>/execution.md` for review base, plans/tasks if any, mode and verification evidence. This skill **shares execution-record ownership with `brain-implement`**. For informal work with no feature record, **no `execution.md` is required**: keep context in conversation; don't invent a progress file. Preserve history. Only when recording evidence, use `../brain-implement/references/execution-commands.md`. Verified changes awaiting user code review remain pending until accepted; no document status or parent hash is required.
- **Review-only:** Inspect and critique current code without writing files or inventing work items. On resume, reconcile any `execution.md` with Git/code and verified evidence; don't reset review base, skip pending reviews or switch authorship silently. Stage/commit only by explicit user instruction.
- Finish with proportionate final verification/review and a concise evidence-based status. `brain-update` is an optional separately invoked knowledge sync, never automatic.

**Read on demand:** `${SKILL_DIR}/references/pair-program-details.md` for Spring Boot example, mode switches and checkpoint patterns; `${SKILL_DIR}/../brain-implement/references/todo-template.md` and `implement-details.md` for shared history; `${SKILL_DIR}/../brain-init/references/feature-document-contract.md` for optional document structure and ownership.

Use `brain-board` for authorized shared assignments only. Keep the selected pair mode and original review base across handoffs. Never treat an assignment as consent to switch authorship.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
