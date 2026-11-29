---
name: brain-review-architecture
description: Read-only evidence-based review of architecture and ownership boundaries.
---

# Architecture review

Review the requested architecture scope, or investigate bounded candidate issues when no area is specified. Default inline. Inspect actual code, dependencies, ADRs, current decisions and relevant prior reports. Identify observable tradeoffs and limitations; separate established decisions from recommendations. Consult the user before consequential redesign or implementation. Save a review only if requested or necessary for durable cross-session work, not automatically. No approval/status gates or automatic `brain-update`. See `references/architecture-review-details.md` when complex.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Investigate architecture as **evidence-backed proposals**, not permission to redesign or implement. Choose **Discovery** if the user has not selected an area; otherwise use **Focused review**. Do not automatically perform both.

## Workflow

1. Establish current branch/HEAD, dirty changes, applicable decisions and the review scope. Inspect code, dependencies, callers, tests, configuration and ADRs sufficiently to trace responsibility/lifecycle and important boundaries.
2. Read the **relevant previous** architecture reports, including legacy flat reviews. State a compact **coverage summary** and note what was not inspected. Distinguish findings **still supported**, **resolved**, **no longer applicable**, and **unverified**. Do not reissue stale findings uncritically.
3. **Discovery:** identify evidence-based candidate issues, smallest plausible corrections, tradeoffs and open choices, without designing a migration. Let the user select a candidate before a detailed focused review.
5. Report findings, code evidence, prior-review continuity, constraints and limitations. **For a standalone architecture review, save a report by default when a writable Brain exists**, at `.brain/reviews/architecture/<NN>-<short-slug>/review.md`; when invoked solely as a specialist, don't save unless requested. Use `${CLAUDE_SKILL_DIR}/../brain-review-code/references/report-storage.md` and `brain-tool doc new --kind review --report-type architecture`.
