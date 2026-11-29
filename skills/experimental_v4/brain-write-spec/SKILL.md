---
name: brain-write-spec
description: Synthesize established decisions and repository evidence into a feature specification with concrete examples, without inventing or reopening requirements.
---

# Write Spec

Specify **what observable behavior and invariants must hold**, grounded in the user-confirmed direction and authoritative sources. Do not invent requirements or substitute your preferred behavior for established decisions.

## Workflow

1. Inspect established decisions, relevant source, existing code/tests, and active feature documents. Resolve consequential behavior questions with the user before treating them as settled.
2. Declare uniquely numbered requirements (`REQ-001`, etc.) and concrete examples (`E1`, etc.): normal, edge, failure, compatibility and unchanged behavior. Make observable expected results and exclusions testable, independent of the implementation.
3. Specify verification at stable boundaries, including required tests/evidence, known limitations and links to authoritative technical contracts. Preserve confirmed user-directed code constraints as binding requirements where applicable.
4. Write or revise a document in `.brain/features/<feature-slug>/02-specifications/` via `brain-tool doc new --kind specification` for new drafts only. Use `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`, its templates, and the deterministic validator for metadata, parent IDs, traceability and coverage. Existing IDs survive revisions.
5. Validate the actual written spec: each requirement has concrete success/boundary/failure examples, every example has a verification boundary, IDs remain stable, and no example silently resolves an open decision. Report the saved path, open decisions, exclusions, coverage and next applicable stage. Do not require document approval or invoke `brain-update` automatically.

**Revising a governing spec.** Preserve existing requirement and example IDs and update only affected behavior. Identify impacted components, plans, tasks and tests without rewriting unrelated documents. If a material change supersedes a particular established decision during implementation, use a focused `amends`/`supersedes` record when warranted; reconcile conflicting authority with the user. Editorial changes require no downstream approval cycle.

**Read on demand:** `${CLAUDE_SKILL_DIR}/references/spec-details.md` for full example template, technical decisions, verification strategy and nuanced revision handling. For safe CLI invocation see `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md`.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
