---
name: brain-write-spec
description: Write optional testable behavioral specifications from settled decisions and source evidence, without approval gates.
---

# Write specification

Use only when a specification will materially help. Inspect active decisions, authoritative contracts, relevant source and existing feature documents. Define observable scope, `REQ-###` requirements, concrete `E#` examples (normal, edge, failure, unchanged behavior), exclusions and proportionate verification; do not invent requirements. Write a concise specification in `.brain/features/<feature>/02-specifications/` using `brain-tool doc new --kind specification` if new, or modify an existing specification without renumbering requirements.

No `status: draft/approved/needs-revision`, user approval, parent fingerprint or descendant reapproval cycle. For material changes after implementation begins, prefer a focused new specification amendment explicitly identifying `amends` and `supersedes`, leaving unaffected original decisions in force. Do not create documentation merely because a stage exists. Record unresolved consequential choices instead of silently deciding.

Never invoke `brain-update` automatically. See `../brain-init/references/feature-document-contract.md`; read `references/spec-details.md` for complex, high-risk or protocol/security/persistence-sensitive specifications, coverage uncertainty, or legacy-document conversion. Default inline; concise final summary.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

## Workflow

1. Inspect established decisions, relevant source, existing code/tests, and active feature documents. Resolve consequential behavior questions with the user before treating them as settled.
2. Declare uniquely numbered requirements (`REQ-001`, etc.) and concrete examples (`E1`, etc.): normal, edge, failure, compatibility and unchanged behavior. Make observable expected results and exclusions testable, independent of the implementation.
3. Specify verification at stable boundaries, including required tests/evidence, known limitations and links to authoritative technical contracts. Preserve confirmed user-directed code constraints as binding requirements where applicable.
4. Write or revise a document in `.brain/features/<feature-slug>/02-specifications/` via `brain-tool doc new --kind specification` for new drafts only. Use `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`, its templates, and the deterministic validator for metadata, parent IDs, traceability and coverage. Existing IDs survive revisions.


**Read on demand:** `${CLAUDE_SKILL_DIR}/references/spec-details.md` for full example template, technical decisions, verification strategy and nuanced revision handling. For safe CLI invocation see `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md`.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.
