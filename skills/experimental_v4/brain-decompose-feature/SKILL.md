---
name: brain-decompose-feature
description: Optionally separate complex feature responsibilities and requirement coverage without approvals.
---

# Decompose feature

Use only when distinct functional responsibilities make decomposition valuable; never mandate a component stage. Read relevant current requirements/decisions, code ownership and constraints. Capture coherent bounded responsibilities with stable CMP IDs and accurate applicable references, without inventing technical services or behavior. Scaffold new files via `brain-tool doc new --kind component` if useful; no parent required when no higher-stage document exists.

Check real coverage and conflicting responsibilities, preserving stable IDs. No approval states, parent hashes, descendant reapproval or automatic `brain-update`. Ask only unresolved consequential user choices. Read `references/decompose-details.md` for complex/multi-owner requirements, overlapping ownership or high-risk interactions. Default inline.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Create **functional components** only when a feature benefits from explicit responsibility and requirement-coverage boundaries. Do not invent new services, architectures or extra levels to satisfy a ceremony.

## Workflow

1. Read confirmed specifications, requirements/examples, decisions, current owners, callers, tests and relevant source/ADRs.

Use `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`. **Read on demand:** `${CLAUDE_SKILL_DIR}/references/decompose-details.md` for multi-parent/split features, overlap analysis and detailed review procedure; `../brain-init/references/deterministic-tooling.md` for CLI.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.
