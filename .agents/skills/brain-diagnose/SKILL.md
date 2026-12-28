---
name: brain-diagnose
description: Investigate software failures through observable evidence and discriminating hypotheses, applying a bounded verified repair only when authorized. Use when a bug, failing test, intermittent failure, production symptom, or regression needs explaining before it is fixed.
---

# Diagnose

Resolve `${SKILL_DIR}` to this `SKILL.md` directory, including in references. Substitute its absolute path in commands before execution. Codex does not set this shell variable.

Find the cause of a real symptom with **minimal discriminating evidence**, then fix only when authorized. A diagnosis request does not itself authorize a repair.

## Workflow

1. Establish expected/observed behavior, environment, inputs, branch, `git status`, repeatable reproduction or best available baseline. Read governing specs, code, callers, tests and relevant technical knowledge.
2. Maintain a leading causal hypothesis and credible alternatives. Use the smallest safe experiment that distinguishes them; record prediction, result, limitations and confidence. Fix invalid test conditions before interpreting results.
3. Trace faulty values to their origin across component boundaries; prefer corrections at the root cause. For flaky runs use dedicated isolation methods; for deep call chains use causal tracing.
4. If fix is authorized, add a failing regression test where possible, make a minimal change, verify and inspect diff. If a fix fails, investigate new evidence and distinguish hypotheses rather than repeating equivalent patches or following a fixed attempt count. A consequential design/API/ownership change requires the user's decision.
5. Report symptom, cause/confidence, fix or proposal, tests and attempts. In diagnosis-only mode, confirm source files weren't changed. Save a durable report only when useful/required at `.brain/diagnoses/<NN>-<short-slug>.md`. With a short diagnosis slug, preview `sh "${SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --brain "$BRAIN_ROOT" --feature "$SLUG" --kind diagnosis`. After checking scope, rerun authorized writes with `--apply --authorized-root "$BRAIN_ROOT"`. Use the actual path. Do not invoke `brain-update` automatically.

**Read when needed:** `${SKILL_DIR}/references/diagnose-details.md` for complete evidence templates, flaky-failure methodology, causal tracing and defense-in-depth; also see `tracing.md`, `flaky-failures.md`, `defense-in-depth.md`.

Return reproduction evidence and unresolved causes to the assignment owner. A read-only participant reports to the owner. Only a separately authorized coordinator updates `brain-board`. Preserve report defaults.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
