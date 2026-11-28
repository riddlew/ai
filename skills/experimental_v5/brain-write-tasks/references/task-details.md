# Optional executable tasks (v5)

Only create task documents when dependency coordination, parallelization or cross-session resumability materially justifies them. Direct implementation from a clear user request or brainstorming needs no tasks, spec or implementation plan.

If tasks are warranted, inspect actual code/tests, established behavior, applicable plans and amendments, and scope. Split into small independently verifiable behavior increments with real prerequisite links and concise acceptance evidence. Preserve qualified requirement IDs when a specification exists; don't fabricate placeholder parent plans. Use `brain-tool doc new --kind task` for optional new task files and stable TASK IDs.

Check dependencies for cycles, requirement references for validity, and user changes for scope. No document approval statuses, parent fingerprints, builder approval ceremony or automatic `brain-update`. Unresolved consequential decisions require consultation, not a task document gate.

## Complex execution decomposition and acceptance traceability

When separate tasks genuinely help multi-session or multi-owner delivery, begin with the actual code dependency graph and governing requirements/plans/amendments if present. Build coherent, independently verifiable increments; include prerequisite migration/interfaces/contracts in the same or an earlier buildable increment. For each task record its objective, in-scope files/owners, prerequisite IDs, applicable requirement/example IDs, acceptance test/observable outcome, failure-path checks and consequential blockers.

Trace each applicable requirement/example to one or more tasks and each task back to real scope. Validate dependency cycles, duplicate ownership, missing integration work, compatibility and regression cases. A task document must not silently create new architecture, decide unresolved product behavior, or imply the next task is authorized without an implementation request. Preserve stable IDs across edits. No mandatory approval, status sync or automatic brain-update.
