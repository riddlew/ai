---
name: brain-decompose-feature
description: Decompose established specifications into coherent functional components with complete, traceable requirement coverage before code-level design.
---

# Decompose

Create **functional components** only when a feature benefits from explicit responsibility and requirement-coverage boundaries. Do not invent new services, architectures or extra levels to satisfy a ceremony.

## Workflow

1. Read confirmed specifications, requirements/examples, decisions, current owners, callers, tests and relevant source/ADRs.
2. Partition functionality into the smallest coherent responsibility groups. Preserve existing ownership unless the user established a change; identify interfaces and cross-component coverage without prescribing unapproved implementation architecture.
3. When useful, scaffold drafts under `.brain/features/<feature-slug>/03-components/` with `brain-tool doc new --kind component`; supply actual governing parents, requirement references, dependencies and evidence. Skip this level when unnecessary.
4. Verify participating specification requirement coverage and missing/overlapping ownership. Validate structural references and actual component content; consult for unresolved consequential ownership changes, not for document approval.
5. Write each component's complete Markdown content and validate its IDs and requirement coverage, then report the written component paths/IDs, exclusions and optional next design or implementation step. Do not invoke `brain-update` automatically.

Use `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`. **Read on demand:** `${CLAUDE_SKILL_DIR}/references/decompose-details.md` for multi-parent/split features, overlap analysis and detailed review procedure; `../brain-init/references/deterministic-tooling.md` for CLI.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
