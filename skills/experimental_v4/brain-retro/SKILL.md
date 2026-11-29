---
name: brain-retro
description: Optional manual and read-only review of observed workflow friction.
disable-model-invocation: true
---

# Brain retrospective

Only on explicit request. Default inline; never require execution-mode selection. Review concrete evidence of repeated cost, missing context, failed fixes or confusing workflow rules; distinguish actual measured tokens from estimates. Recommend up to three maintainable changes with evidence, tradeoffs and verification, not additional administrative stages. Do not edit files, create tasks or PRs, dispatch agents, or invoke `brain-update` automatically. Refer to `references/retro-details.md` for edge cases.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

## Workflow

1. Establish the particular workflow friction from the user request: excess document interactions, repeated context loading, review loops, unclear decisions or failed implementation attempts. Define what was expected and what was actually observed.
2. Collect actual evidence from available session context, relevant `execution.md`, review findings, Git diffs, test outcomes and user-provided examples. Do not imply access to missing past chats, hidden agent logs, billing or unrecorded tool activity. Mark assumptions and unmeasured costs explicitly.
3. Separate root causes: obsolete approval machinery, avoidable repeated work, missing authoritative facts, unclear ownership, or genuine technical complexity. Do not misclassify an essential security check as mere bureaucracy.
4. Recommend at most three targeted, maintainable changes, each supported by concrete evidence, expected benefit, cost or tradeoff, and a feasible check that could show improvement.
5. Keep this diagnostic and read-only. Do not create tasks, reconfigure skills, modify code or documents, dispatch subagents, or invoke `brain-update` without explicit separate authorization. If evidence supports no process change, say so.
