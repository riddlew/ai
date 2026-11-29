---
name: brain-design-implementation
description: Write optional code-specific technical plans for complex work; no document approval or implementation prerequisite.
---

# Implementation design

Create a technical plan when scope, risk or cross-session coordination justifies it; `brain-implement` does not require one. Inspect actual current code, owners, callers, tests, relevant specs, amendments and ADRs; record inspected revision when useful. Distinguish binding user-established decisions from illustrative helper details. Describe the smallest viable ownership, data/control flow, interfaces, errors, preserved behavior and verification.

Ask only unresolved consequential architecture or behavior questions. Write a concise plan under `04-implementation-plans/` using `brain-tool doc new --kind plan` for new files or edit an existing plan. Never require document approval, parent hashes, or status transitions. For significant design changes after implementation begins, prefer a focused amendment identifying precise prior decisions superseded.

Do not edit application code or invoke `brain-update` automatically. See the feature document contract. Read `references/blueprint-details.md` for multi-component/high-risk design, compatibility, persistence, concurrency, security or important source contracts; default inline.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

## Workflow

2. Present the smallest viable design: ownership, data/control flow, significant signatures/patterns, failure handling, important negative constraints and verification approach. Clearly distinguish **binding** decisions from illustrative pseudocode/private helpers.
3. Consult before consequential new ownership, API/protocol/persistence/security changes or departures from established decisions. Invite the user to review binding structure before code is edited.

Use `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`. **Read on demand:** `${CLAUDE_SKILL_DIR}/references/blueprint-details.md` and `${CLAUDE_SKILL_DIR}/references/blueprint-template.md` for collaborative design iterations and full document shape; CLI details live in `../brain-init/references/deterministic-tooling.md`.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.
