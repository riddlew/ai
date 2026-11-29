---
name: brain-diagnose
description: Diagnose bugs and test failures with evidence; apply focused fixes only on explicit authorization.
---

# Diagnose

Investigate expected versus observed behavior, actual code and tests, Git state, relevant project contracts and reproducible failures. Form and discriminate causal hypotheses before modifying code. Do not repeat equivalent fixes or rerun unchanged failing tests without new evidence. Make a focused root-cause repair and regression test only when the user authorized a fix; risk-sensitive decisions require user consultation.

Stop when the cause is supported and the repair verified, or when no materially new diagnostic approach remains. Report symptoms, evidence, changed files, tests and uncertainty concisely. A persistent multi-session problem may warrant an optional diagnosis report; do not automatically call `brain-update`. Detailed techniques in `references/diagnose-details.md`, `flaky-failures.md` and `tracing.md`.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Find the cause of a real symptom with **minimal discriminating evidence**, then fix only when authorized. A diagnosis request does not itself authorize a repair.

## Workflow

1. Establish expected/observed behavior, environment, inputs, branch, `git status`, repeatable reproduction or best available baseline. Read governing specs, code, callers, tests and relevant technical knowledge.
2. Maintain a leading causal hypothesis and credible alternatives. Use the smallest safe experiment that distinguishes them; record prediction, result, limitations and confidence. Fix invalid test conditions before interpreting results.
3. Trace faulty values to their origin across component boundaries; prefer corrections at the root cause. For flaky runs use dedicated isolation methods; for deep call chains use causal tracing.

**Read when needed:** `${CLAUDE_SKILL_DIR}/references/diagnose-details.md` for complete evidence templates, flaky-failure methodology, causal tracing and defense-in-depth; also see `tracing.md`, `flaky-failures.md`, `defense-in-depth.md`.
