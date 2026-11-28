# Optional subagent execution (v4)

This reference applies **only with explicit user opt-in to subagents**; default inline is sufficient for every Brain skill. Before delegation, inspect Git/worktree state and current requirements, preserve user edits and select narrowly bounded tasks with dependencies. Give each agent authorized files/ownership, code and test references, applicable decisions and verification requirements.

The coordinator should inspect returned files, actual diffs and test results. Do not treat subagent claims as verification. Parallelize only safely independent work; avoid duplicate context and needless extra reviews. No mandatory builder/final multi-agent approval ceremony. Material unresolved architecture or behavior goes to user consultation; no automatic `brain-update`.

If subagent tooling is unavailable, report the limitation and continue inline only when the user has not prohibited it. Never infer delegation authority from task size.

## Explicit delegation with source-grounded verification

Only use when the user expressly opts into subagents. Work size/file count never constitutes delegation consent. Pair-programming authorship constraints still apply: Developer-led and Learning Mode cannot dispatch application-code edits.

Prepare bounded task packets containing objective, authoritative requirements/decisions/source contracts, existing code ownership, dependencies, target branch/worktree, authorized files/write boundaries, dirty/untracked changes to preserve, exact verification expectations, exclusions and explicit no-commit constraint unless authorized. Do not copy a shared Brain into an isolated worktree or bypass denied writes.

Partition genuinely independent files/owners; avoid simultaneous edits to the same file or shared mutable state. Verify upstream classes/contracts actually exist before delegating consumers. On results inspect actual patches, tests and Git state; agents' claims do not prove completion. For high-risk changes trace negative paths, concurrency, persistence, authorization, protocols and backward compatibility, including source evidence. Invoke independent review only when requested or justified, not as a default administrative gate. Ask the user when a consequential new decision or inaccessible workspace blocks safe continuation.
