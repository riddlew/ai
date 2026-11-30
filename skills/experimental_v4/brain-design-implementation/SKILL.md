---
name: brain-design-implementation
description: Write code-specific implementation plans from established decisions and current repository evidence when useful for substantial or design-sensitive work.
---

# Blueprint — Implementation Plans

Turn established behavior into a **code-specific implementation design** when the task is substantial or design-sensitive. A small settled change needs no blueprint; a complex plan remains thorough when requested.

## Workflow

1. Read governing specs, components when used, binding user decisions, relevant code owners/callers/tests and ADRs. Inspect actual implementation and record the inspected Git SHA.
2. Present the smallest viable design: ownership, data/control flow, significant signatures/patterns, failure handling, important negative constraints and verification approach. Clearly distinguish **binding** decisions from illustrative pseudocode/private helpers.
3. Consult before consequential new ownership, API/protocol/persistence/security changes or departures from established decisions. Invite the user to review binding structure before code is edited.
4. Write the design under `.brain/features/<feature-slug>/04-implementation-plans/` using `brain-tool doc new --kind plan` for new files; **fill the document** with inspected code owners, affected interfaces, control/data flow, preserved contracts, risks and test boundaries. Preserve IDs and real governing parents; do not generate status or parent fingerprints.
5. Validate structural references and review the written design against actual code and requirement examples; report file paths, established constraints, open decisions and optional handoff to tasks, `brain-implement` or chosen `brain-pair-program`. No separate approval of the document or automatic `brain-update`.

Use `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`. **Read on demand:** `${CLAUDE_SKILL_DIR}/references/blueprint-details.md` and `${CLAUDE_SKILL_DIR}/references/blueprint-template.md` for collaborative design iterations and full document shape; CLI details live in `../brain-init/references/deterministic-tooling.md`.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
