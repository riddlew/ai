---
name: brain-plan
description: Optional multi-session investigation planning for complex interdependent uncertainties.
---

# Plan feature

Use only if a multi-session research or design effort benefits from persistent prerequisite decisions; ordinary feature work may go directly from brainstorm to implementation without a plan. Inspect actual project decisions, code and scope, then create only useful `.brain/planning/<effort>/` tickets with real prerequisites and concise evidence. Research facts independently and ask the user only about consequential unresolved choices.

No document approvals or mandatory handoff to `brain-write-spec`, `brain-design-implementation`, or `brain-update`. Planning itself does not authorize production code changes. Do not automatically invoke other skills; finish with useful state and next decision. Read `references/plan-details.md` for complex multi-session dependency coordination and evidence-tracked research.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Use for substantial uncertainty requiring **multi-session decision/investigation coordination**, not for ordinary one-session brainstorming or implementation. This owns `.brain/planning/<effort>/INDEX.md` and numbered decision tickets; feature designs/tasks remain with their producing skills.

## Workflow

1. Read current decisions, active project architecture and source facts. Establish the objective, prerequisites and consequential unknowns. If all can be resolved in one session, do not create planning documents.
2. Survey the full decision space breadth-first, including dependencies, evidence to investigate and possible bounded prototypes. Define only real tickets: `decision`, `research`, `prototype`, or prerequisite `task`—never implementation of the objective.
3. Scaffold a concise index and numbered tickets via `brain-tool doc new --kind planning-index|planning-ticket` when justified. Each ticket has one actionable question, dependencies, evidence, status and final rationale. Never treat assumptions as established decisions.
4. Resolve **unblocked** tickets in prerequisite order. Research facts independently; consult user for consequential choices. Default to one non-research ticket per session unless the user requests more. Persist evidence and update the index; stop on blocked decisions.

**Read on demand:** `${CLAUDE_SKILL_DIR}/references/plan-details.md` for ticket schema, status transitions, explicit dependency grammar, planning-index format, scope exclusions and continuation/replan rules; `../brain-init/references/deterministic-tooling.md` for CLI safeguards.

**Plan, do not implement.** Planning or a prototype does not authorize product code changes or consequential architecture decisions.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.
