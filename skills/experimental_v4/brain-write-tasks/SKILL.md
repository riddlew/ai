---
name: brain-write-tasks
description: Optionally break complex work into verifiable tasks when coordination benefits outweigh document costs.
---

# Write tasks

Use only when complex dependencies or multi-session coordination justify persistent tasks. Based on actual requirements, applicable plans/amendments, code and tests, write small coherent tasks with real dependencies, outcomes and checks. No spec/plan is required; tasks may be independent if no governing document exists. Use `brain-tool doc new --kind task` only for requested/useful new docs; preserve IDs and validate real references.

Do not ask to approve task documents or change `status` and parent hashes. No automatic `brain-update`. Default inline. If work is sufficiently clear, recommend direct `brain-implement` instead. Read `references/task-details.md` for complex dependency graphs, requirement/acceptance coverage or cross-session coordination.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Translate established requirements and binding implementation plans into the **smallest independently verifiable behavioral increments**. Do not invent a new architecture or require tasks for trivial direct changes.

## Workflow

2. Divide work by observable behavior and real prerequisites, not arbitrary code layers or one-line edits. Each task cites relevant `SPEC-...#REQ-...` requirements, examples and governing plan parents.
3. Write clear actions, acceptance evidence, expected tests and negative constraints. Use `brain-tool doc new --kind task` for new drafts in `.brain/features/<feature-slug>/05-tasks/`; preserve stable task IDs on revision.

**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.
