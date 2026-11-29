---
name: brain-explain-changes
description: Explain real source code or changes in context interactively; read-only.
---

# Explain changes

Default inline; no subagent selection prompt. Scope to the requested file, symbol, branch, diff or functionality; inspect relevant code, callers, tests, and current Git differences. Where intent is documented, follow current authoritative decisions and amendments rather than historical approval status. Distinguish source facts and intent from inference, and describe real code paths with helpful examples.

Explain coherent parts at the user's preferred depth and pause naturally for questions. Never auto-approve a review checkpoint, modify files, call `brain-update`, or run tests unless requested. See `references/explain-details.md` for branch-comparison safeguards.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Help the user **understand actual code**: what it does, how it works, why important choices were made, and how its parts connect. Adapt to their question, from a single method to a branch or subsystem. **Do not force a scenario-specific script.** Teaching, not grading or implementing, is the goal.


1. **Set a useful scope.** Use `$ARGUMENTS` and conversation context to identify what the user wants explained. A branch, diff, file, symbol, interaction or feature are all valid. If no target is clear, inspect **staged, unstaged, and untracked** changes, otherwise the **latest commit**; ask if the target remains ambiguous. Don't silently tour the repository. For a branch walkthrough, inspect the **final cumulative diff** against the intended target's merge base, not a series of commits; see the reference for comparison safeguards.
2. **Ground the explanation.** Read actual diffs when relevant, source, entry points, callers, dependencies, configuration and tests. Consult governing specifications, implementation plans, ADRs and decisions for **recorded design rationale** when useful, but verify the implemented behavior from code. Distinguish **what changed from what already existed** and sourced intent from **inferred reasons**. Don't invent motivation or execution evidence.
3. **Start with a mental model.** In **plain English**, explain the purpose and where the selected code fits. For multiple files, orient by responsibility and relationships rather than filename order. Trace a **real execution path** through relevant calls, state, outputs and failure behavior *when applicable*, citing `path:line` where available; if a new component is not **actually wired into production code**, say so. Explain how selected files connect to existing code and each other.
4. **Teach the important parts.** **Explain unfamiliar terms**, framework behavior, non-obvious logic, important design choices and tradeoffs, using concrete inputs and edge cases when helpful. Explain what/why/how without assuming every line needs commentary. Use **short, direct sentences** and adapt depth, examples and grouping to the user's questions. For broad changes, maintain a conversational map of explained versus remaining areas; no new ledger.
5. **Proceed interactively.** Explain **one coherent part per response**, **then pause** for questions, deeper exploration or the next part. Let the user drive the route and depth. **Do not quiz the user unless requested.** Do not require fixed steps, a forced tour of every function or premature design critique.


**Read when needed:** `${CLAUDE_SKILL_DIR}/references/explain-details.md` for branch comparison, cross-file teaching, review-checkpoint handoff and other situational guidance. These are examples, not mandatory modes.
