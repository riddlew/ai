---
name: brain-write-tasks
description: Write coherent verifiable implementation tasks from established requirements or plans when task breakdown is useful.
---

# Write Tasks

Translate established requirements and binding implementation plans into the **smallest independently verifiable behavioral increments**. Do not invent a new architecture or require tasks for trivial direct changes.

## Workflow

1. Read established specs/examples, applicable components/plans, explicit exclusions and dependencies. Resolve material contradictions or unresolved consequential decisions, not historical document status.
2. Divide work by observable behavior and real prerequisites, not arbitrary code layers or one-line edits. Each task cites relevant `SPEC-...#REQ-...` requirements, examples and governing plan parents.
3. Write clear actions, acceptance evidence, expected tests and negative constraints. Use `brain-tool doc new --kind task` for new drafts in `.brain/features/<feature-slug>/05-tasks/`; preserve stable task IDs on revision.
4. Validate dependency ordering, cycles, stable IDs, requirement coverage and the **actual written tasks** against their examples and design constraints. Do not create status or parent hashes; leave genuinely unresolved design choices explicit.
5. Report written task paths/IDs, executable order, skipped optional levels and possible handoff to `brain-implement`. Do not invoke `brain-update` automatically.

Use `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`. **Read on demand:** `${CLAUDE_SKILL_DIR}/references/task-details.md` for nuanced decomposition, dependency checks and full task examples, or `../brain-init/references/deterministic-tooling.md` for CLI.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
