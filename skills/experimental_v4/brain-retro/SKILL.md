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

2. **Collect actual evidence.** Use relevant user-provided observations, currently available conversation context, a feature's `execution.md`, completed review findings, Git/diffs, and available test or tool outcomes. Read governing instructions only when needed to understand a plausible cause. **Never assume old chat transcripts, hidden agent logs, token counts, or tool timings are accessible.** Distinguish observed facts, user reports, inferences and missing evidence. Ask for a missing log or example only if it would materially change the conclusion.
