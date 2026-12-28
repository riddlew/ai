---
name: brain-review-code
description: Review a bounded Git change set for correctness, requirement fit, and repository fit, reporting only evidence-backed findings. Use when the user asks for a code review of a branch, commit range, or working-tree change, or when implementation of a substantial or consequential change is complete.
---

# Code Review

Resolve `${SKILL_DIR}` to this `SKILL.md` directory, including in references. Substitute its absolute path in commands before execution. Codex does not set this shell variable.

Review a **bounded change set** for **Correctness**, **Requirement fit**, and **Repository fit**. Report verified findings, not speculative style objections; do not silently redesign established requirements.

## Workflow

**Execution mode:** Default to inline. Independent review subagents require explicit user opt-in; large change sets alone never authorize review delegation. Automatic read-only context rehearsal may map the diff, dependencies and tests under the shared policy in `${SKILL_DIR}/../brain-init/references/context-rehearsal.md`, but must not generate findings or substitute for independent evidence checks. Inline runs all three assessments in this session and reports independent-review limitations.

1. Resolve **the actual comparison** (target base, source HEAD, merge base and working-tree scope). Never substitute the branch's own `@{upstream}` for the intended target. Include staged, unstaged and relevant untracked **contents** whenever in scope; preserve user edits.
2. Read the relevant feature's `01-brief/brief.md` when present. Use established brief requirements and success criteria wherever more detailed governing documents are absent. Read applicable governing specifications/Examples under `.brain/features/<feature-slug>/02-specifications/`, task acceptance criteria under `05-tasks/` when present, architecture/ADRs and repository guidance. If no authoritative requirement basis is available, explain why Requirement fit is limited; never invent it.
3. Complete all three assessments. Check correctness and requirement coverage thoroughly; **scope Repository fit proportionally** to changed code, affected boundaries and concrete maintenance costs, expanding only where evidence warrants deeper architectural inspection. Trace plausible defects through code/tests; try to disprove each. Evaluate observable behavior and current costs, not aesthetic preferences. Preserve one status row for each in-scope Example, governing brief success criterion, acceptance criterion and Review Focus (`RF<n>`): met, unmet or unverifiable.
   For material security, privacy, performance, resource, dependency, documentation or design risks, use **Risk-based checks and specialists** in `references/code-review-details.md`. Keep specialist work inline unless delegation is explicitly authorized.
4. Invoke `brain-test` assessment inline (or read its skill/reference if invocation is unavailable) to check actual tests, assertions, requirement/risk coverage, appropriate test levels and effectiveness. For high-risk/meaningful decision logic consider scoped mutation testing or authorized isolated negative controls; explain material exclusions, surviving mutants and evidence limits. Assessment is read-only for reviewed source/tests; no temporary production mutations in the active working tree. Include actionable test findings in the existing three assessments; preserve their evidence/status rules and distinguish static from executed evidence.
   On re-review, apply **Re-review** in `references/code-review-details.md` to prior findings and the cumulative change. Flag invalidated evidence and any need to repeat independent verification. Keep reviewed files read-only and leave fixes to the authorized implementer.
5. Consolidate findings by file/line, impact, evidence, severity and actionable correction. Distinguish verified bugs from questions and limitations; no unsupported blanket pass/fail verdict. Report comparison base, scope, assessment mode and tests actually examined.
6. Deliver findings in the conversation. Save a durable report only when requested or required: `.brain/reviews/code/<NN>-<short-slug>/review.md`. Use `${SKILL_DIR}/references/report-storage.md` with `TYPE=code`, without automatically invoking `brain-update`.

**Read when needed:** `${SKILL_DIR}/references/code-review-details.md` for delegated/inline assessment separation, full evidence packets, coverage report format or complex review. `${SKILL_DIR}/references/findings.md` for severity and validation; `${SKILL_DIR}/references/builder-review.md` for source-specific fit.

Do not change reviewed code or introduce a consequential redesign as a review finding without consulting the user. For **evidenced repeated workflow friction**, rather than ordinary defects, optionally suggest `$brain-retro <feature>` with the reason; **never invoke it** or make it a review gate.

Return findings and outstanding review checkpoints tied to the reviewed revision and diff. A read-only participant reports to the owner. Only a separately authorized coordinator updates `brain-board`. Preserve report defaults.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
