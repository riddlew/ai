# Targeted and safe context loading (v4)

Treat the context size as a **soft budget**, not a hard cap. Start with request, installed version policy, active feature decisions and amendments, relevant Brain root index/ADRs/technical source, actual code owners/callers/tests and current Git changes. Do not read unrelated root docs as ceremony. Broaden automatically when the task crosses boundaries, evidence is incomplete, or authoritative sources conflict.

Do not rely solely on a search result, static path map, hash or handoff as proof. Verify exact protocol/technical contracts against original source sections; check actual code when current behavior matters. Never traverse `.brain/.notes/` by default. Reuse context already accurately retained in the session, rather than rereading unchanged long documents.

`brain-update` is manually invoked. During synchronization it uses verified Git deltas, affected root files and dependencies, expanding as necessary rather than blindly rereading the entire root. Keep main/worktree branch provenance correct.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Finding relevant Brain knowledge (default)

**Do not trust filenames or a maintained scope map to decide what can be skipped.**

1. Resolve the single project Brain and current branch using `CLAUDE.local.md`.
2. Read the core root project context, active feature documents and the current branch's pending notes described in the policy. Never promote another branch's pending notes into the current implementation.
3. Inspect code owners, callers, tests and configuration. Search `00_index.md`, ADRs, `sources/`, `knowledge/` and linked documents using feature names, behavior, requirement IDs, source paths, error names and integration boundaries.
4. Read matching topic documents and **follow their links to siblings and original sources**. Read exact protocol/API requirements in their authoritative source, not only in a summary.
5. When a new owner, caller, dependency or unknown constraint appears, expand the search and read more. If coverage is unclear, use a broad read of project knowledge. Rerun after losing context to compaction.

## Practical discovery (no scope map required)

A feature can be governed by a document whose filename does not resemble the code path. After inspecting code owners/callers/tests, search both **paths and behavior terms**, including protocol IDs, error names, configuration keys and integration boundaries. For an ignored or external Brain, search its actual filesystem contents rather than assuming `git grep` can see them. For example, use `grep -RniE 'payment|timeout|src/payments/' "$BRAIN/knowledge" "$BRAIN/sources" "$BRAIN/adrs"` for directories that exist. Follow matching documents' references and inspect the original authoritative source for exact contracts. Do not treat zero matches as proof there is no governing document; broaden to root knowledge and adjacent modules when uncertain.
