---
name: brain-review-code
description: Optional scoped review of code correctness, requirements, and repository fit.
---

# Code review

Default inline; use subagents only on explicit request. Establish actual target merge base plus in-scope staged, unstaged and untracked contents. Review source, callers, tests, applicable behavior requirements/ADRs/amendments and current decisions; no formal approved-plan prerequisite. Assess correctness, requirement fit and repository fit proportionate to risk. Report verified actionable findings, locations, severity, test evidence and limitations. Do not invent a requirement when none is documented.

Reviews are optional for routine implementation, not required approval checkpoints. Save a report only when useful/explicitly requested. Never edit code in read-only review or automatically invoke `brain-update`. Read `references/code-review-details.md` and `references/findings.md` for complex/high-risk changes, ambiguous review bases, requirement traceability, or substantive findings.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Review a **bounded change set** for **Correctness**, **Requirement fit**, and **Repository fit**. Report verified findings, not speculative style objections; do not silently redesign established requirements.

## Workflow


1. Resolve **the actual comparison** (target base, source HEAD, merge base and working-tree scope). Never substitute the branch's own `@{upstream}` for the intended target. Include staged, unstaged and relevant untracked **contents** whenever in scope; preserve user edits.
2. Read applicable governing specifications/Examples under `.brain/features/<feature-slug>/02-specifications/`, task acceptance criteria under `05-tasks/` when present, architecture/ADRs and repository guidance. If no authoritative requirement basis is available, explain why Requirement fit is limited; never invent it.
3. Complete all three assessments. Check correctness and requirement coverage thoroughly; **scope Repository fit proportionally** to changed code, affected boundaries and concrete maintenance costs, expanding only where evidence warrants deeper architectural inspection. Trace plausible defects through code/tests; try to disprove each. Evaluate observable behavior and current costs, not aesthetic preferences. Preserve one status row for each in-scope Example, acceptance criterion and Review Focus (`RF<n>`): met, unmet or unverifiable.
4. Consolidate findings by file/line, impact, evidence, severity and actionable correction. Distinguish verified bugs from questions and limitations; no unsupported blanket pass/fail verdict. Report comparison base, scope, assessment mode and tests actually examined.

**Read when needed:** `${CLAUDE_SKILL_DIR}/references/code-review-details.md` for delegated/inline assessment separation, full evidence packets, coverage report format or complex review. `${CLAUDE_SKILL_DIR}/references/findings.md` for severity and validation; `${CLAUDE_SKILL_DIR}/references/builder-review.md` for source-specific fit.

Do not change reviewed code or introduce a consequential redesign as a review finding without consulting the user. For **evidenced repeated workflow friction**, rather than ordinary defects, optionally suggest `/brain-retro <feature>` with the reason; **never invoke it** or make it a review gate.
