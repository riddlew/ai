# Scoped code review procedure (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

Default inline; subagents only on explicit opt-in. Determine true target branch/merge base, head and actual staged, unstaged and relevant untracked changes. Read authoritative requirements/ADRs/amendments where present, relevant source, callers and tests. Requirements may be established by the current user request without a formal specification or approved task.

Assess correctness, requirement fit and repository fit against observable evidence. Inspect meaningful normal, edge, failure and compatibility behavior proportionate to risk. An undemonstrated risk is a question or limitation, not a verified bug. Preserve exact changed locations, severity, impact and test evidence. Never label tests passed without running or seeing trustworthy execution results.

Routine implementation does not automatically invoke this skill as a gate. No approval statuses, per-increment checkpoints or automatic `brain-update`. Save a durable report only when requested or materially useful. Do not edit production code in review-only mode.

## Detailed evidence-driven code review (complex/high-risk)

### Resolve the true change set
Prefer an explicit user-provided base; otherwise use a previously recorded true review base, verified PR/MR target, or clear repository evidence. Do **not** assume @{upstream} means target: it often tracks the same feature branch. For committed changes inspect the merge-base-to-HEAD diff and intervening commits. When scope includes staged, unstaged and untracked files, inspect their **contents** separately (not only filenames). Distinguish preexisting user modifications; never omit changes merely because a path was previously dirty. If the base is genuinely ambiguous and materially changes the review, ask rather than invent one.

### Establish the requirement basis
Use the most authoritative applicable spec/amendment/ADR/source contract or explicit user decisions/request. A plan describes intent, not implemented evidence. If no reliable behavioral requirement exists, report the limit and do not invent one. Read affected callers, interfaces, tests, configuration and neighboring code to assess actual impact. Coverage of a narrow diff is not necessarily coverage of the relevant call chain.

### Assess three distinct dimensions
**Correctness:** trace normal, empty/null/duplicate/oversized and malformed input; failure recovery and cleanup; partial transactions and rollback; concurrency races/ordering; lifecycle; data integrity; migration/serialization compatibility; callers and contracts. For every candidate defect, trace a reachable code path and actively seek counterevidence (guards, invariants, tests); discard disproven claims.

**Requirement fit:** map every applicable specification example, acceptance criterion or clearly established requested behavior to implementation and tests. Record met, unmet, or unverifiable with code/test evidence; mark missing tests honestly. Unrelated improvements are not requirement defects. Missing or conflicting authoritative decisions are uncertainty, not licenses to invent requirements.

**Repository fit:** identify material violations of established ownership boundaries, dependency direction, existing patterns and unnecessary complexity that create demonstrable maintenance risk. Do not turn personal style preferences or speculative abstractions into findings.

Each finding needs exact file/line, trigger/conditions, impact, evidence, confidence and minimal corrective direction. Distinguish confirmed bug, credible risk requiring validation, and unknown. Recheck every finding against current code, merge duplicates only when same root cause and impact, rank by severity and separate facts from assumptions. For high-risk work explicitly state unreviewed trust boundaries, unexercised versions, unrun tests and residual risk. Do not declare a system secure or all requirements met based on partial review.

Default inline; do not claim independent assessors were used unless explicitly dispatched. Reports are conversational unless a durable report was requested/useful. Do not modify code in review-only mode, initiate approval metadata, or call brain-update automatically.
