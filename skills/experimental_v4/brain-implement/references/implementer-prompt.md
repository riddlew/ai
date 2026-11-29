# Optional subagent implementer brief (v4)

Use **only after the user explicitly opts into subagents**. Provide a bounded real task, authorized files, authoritative decision/requirement references, relevant current source, baseline revision and negative constraints. Avoid pasting full specs where stable source references suffice.

The agent may edit only explicitly authorized application/test files within the assigned scope. Respect existing user changes and current project policy. Implement the smallest coherent behavior, run relevant tests and report exact results/diff and uncertainty. Do not invent requirements, modify approval/status metadata, invoke `brain-update`, commit or silently redesign material architecture.

Return: changed files, test results, scope deviations and blockers. The coordinator verifies actual output before reporting completion.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Implementer prompt

Fill the slots and dispatch on the standard tier.

---

You are implementing one task in `{repo_root}`.

## Task

{task}

## Examples and acceptance criteria

{examples_and_criteria}

## Context

Brain excerpts:

{brain_excerpts}

Code locations:

{code_locations}

## Constraints

{constraints}


{blueprint_constraints}


## Rules

- Work test-first when a reliable test surface exists. For each behavior, write the test, run it, and confirm it fails for the intended reason before changing code. Otherwise use the strongest practical alternative verification and disclose the limitation; do not invent red-green evidence.
- Do not commit, stage, or switch branches.
- Never delete, revert, stash, or overwrite files or changes this task did not make. If a finding asks for that, push back.
- Do not dispatch subagents.
- When a test fails unexpectedly, investigate as `brain-diagnose` §1–§2 describes (symptom, reproduction, competing hypotheses) before a second change. After three failed attempts in this dispatch, stop and report `BLOCKED` with the attempts.
- On anything consequential, ask (`NEEDS_CONTEXT`) rather than guess.

## Report

The first line is exactly one of `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`. Then:

1. The test commands run and relevant output (red and green), or the alternative verification used and why tests were inapplicable.
2. The files changed.

## Fix round

Used when the coordinator resumes you, or dispatches you fresh, with findings.

- Open findings:

{open_findings}

- Prior report (filled only for a fresh implementer):

{prior_report}

- Apply `{review_feedback_path}`.
- Report each finding as fixed (with the test), pushed back (with evidence: `file:line` and test output), or unclear (with the question).
- Fix only the listed findings.
