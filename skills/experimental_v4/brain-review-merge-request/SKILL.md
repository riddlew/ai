---
name: brain-review-merge-request
description: Read-only PR/MR review against actual changes and applicable requirements.
disable-model-invocation: true
---

# PR / MR review

Read-only. Inspect exact target/source SHAs, merge base, changes, relevant tests, CI and authoritative decisions/requirements/amendments. Verify prior comments against current code, distinguish findings from unanswered questions, and report material bugs with evidence, severity, locations and merge-blocking rationale. Do not edit, approve, comment, merge, or invoke `brain-update`. Save a report only when requested/useful. Default inline; see `references/mr-review-details.md` for remote-platform edge cases.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

## Workflow

1. Resolve the actual target/source revisions and Git comparison base, head SHA, changes and PR/MR context. Never assume `@{upstream}` is the target. Include uncommitted files only if scope explicitly requires them.
3. Inspect correctness, intended behavior, security/repository fit and regressions across changed code plus the necessary callers/tests. Verify concerns against current head and mark stale/review-resolved comments accordingly.
4. Report evidence-based findings with severity, locations and `Merge blocking: Yes | No` rationale. Distinguish open questions from supported defects. If none, say `No material issues found within the reviewed scope and available evidence.` Never claim comprehensive safety.
5. Deliver in the conversation. Save a durable report only when requested or needed at `.brain/reviews/merge-request/<NN>-<short-slug>/review.md`, using `${CLAUDE_SKILL_DIR}/../brain-review-code/references/report-storage.md` and the deterministic `doc new --kind review --report-type merge-request` scaffold.

**Read when needed:** `${CLAUDE_SKILL_DIR}/references/mr-review-details.md` for remote CI/review thread evidence, specialized subreviews, local temporary worktree cleanup, coverage and complete report structure. A temporary worktree must be cleaned up; reviewed files remain unchanged.
