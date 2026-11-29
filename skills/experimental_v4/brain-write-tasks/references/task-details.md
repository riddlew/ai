# Optional executable tasks (v4)

Only create task documents when dependency coordination, parallelization or cross-session resumability materially justifies them. Direct implementation from a clear user request or brainstorming needs no tasks, spec or implementation plan.

If tasks are warranted, inspect actual code/tests, established behavior, applicable plans and amendments, and scope. Split into small independently verifiable behavior increments with real prerequisite links and concise acceptance evidence. Preserve qualified requirement IDs when a specification exists; don't fabricate placeholder parent plans. Use `brain-tool doc new --kind task` for optional new task files and stable TASK IDs.

Check dependencies for cycles, requirement references for validity, and user changes for scope. No document approval statuses, parent fingerprints, builder approval ceremony or automatic `brain-update`. Unresolved consequential decisions require consultation, not a task document gate.

## Complex execution decomposition and acceptance traceability

When separate tasks genuinely help multi-session or multi-owner delivery, begin with the actual code dependency graph and governing requirements/plans/amendments if present. Build coherent, independently verifiable increments; include prerequisite migration/interfaces/contracts in the same or an earlier buildable increment. For each task record its objective, in-scope files/owners, prerequisite IDs, applicable requirement/example IDs, acceptance test/observable outcome, failure-path checks and consequential blockers.

Trace each applicable requirement/example to one or more tasks and each task back to real scope. Validate dependency cycles, duplicate ownership, missing integration work, compatibility and regression cases. A task document must not silently create new architecture, decide unresolved product behavior, or imply the next task is authorized without an implementation request. Preserve stable IDs across edits. No mandatory approval, status sync or automatic brain-update.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Detailed workflow — brain-write-tasks

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Write Tasks

**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.


## 1. Gather governing evidence


## 2. Produce practical, executable increments

Each task should:

- Implement one coherent bounded technical change contributing to a meaningful verifiable outcome.
- Name intended code change(s), relevant paths/owners where verified, applicable constraints, and expected result.
- Map back to governing plan IDs, qualified requirements, and relevant example IDs.
- Fit in a fresh agent context without inventing missing decisions.
- Define independent meaningful verification (targeted tests, contract checks, or explicit alternative evidence).
- Cross architectural layers when necessary for a coherent outcome; do not automatically split by file/class/layer or individual code statement.
- Have only **genuine** prerequisites; unrelated tasks may run independently.


## 3. Draft and review the task set

Create draft task definitions with ID, title, plan parent IDs, requirements, dependencies, precise action, expected behavior, acceptance criteria, and verification. Construct a **coverage table** mapping each governing plan increment, applicable requirement, and example to one or more tasks. Report missing failure cases; add accepted criteria when a requirement resolves them, otherwise record the unresolved user choice.

## 4. Persist governing tasks

Write individual files to `.brain/features/<feature-slug>/05-tasks/TASK-<NNN>-<slug>.md` using the shared task template.

## 5. Handoff
