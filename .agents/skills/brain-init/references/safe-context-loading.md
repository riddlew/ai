# Finding relevant Brain knowledge (default)

**Do not trust filenames or a maintained scope map to decide what can be skipped.**

1. Resolve the single project Brain and current branch using `CLAUDE.local.md`. Before expensive source exploration, apply the automatic reuse/skip/rehearse decision in `context-rehearsal.md`; continue these steps inline for authority checks and gaps. The optional deterministic planner can supply candidate paths to either approach, never an exclusion list.
2. Read the compact index, global constraints, relevant decisions, active feature documents and the current branch's pending notes described in the policy. Never promote another branch's pending notes into the current implementation.
3. Inspect code owners, callers, tests and configuration. Search `00_index.md`, ADRs, `sources/`, `knowledge/` and linked documents using feature names, behavior, requirement IDs, source paths, error names and integration boundaries.
4. Read matching topic documents and **follow their links to siblings and original sources**. Read exact protocol/API requirements in their authoritative source, not only in a summary.
5. When a new owner, caller, dependency or unknown constraint appears, expand the search and read more. If coverage is unclear, use a broad read of project knowledge. Rerun after losing context to compaction.

The original deterministic `brain-context` planner, map generator and three runtime fallbacks **remain available**. They are optional candidate-discovery tools, **not mandatory**, and a reviewed fingerprinted map is **not an exclusion list**. They may still return `MODE=full` for stale or incomplete maps. The separate `safe-context-map-protocol.md` documents the existing four-field `context-map.tsv` format and planner flags for projects that already use it. Do not create or maintain a map just to follow the normal skill workflow.

The same retrieval rules apply to targeted synchronization. Expand to all maintained knowledge for an audit. Exclude `board/` from topic searches. When tracking work, open only the selected item and its evidence. Never search private notes.

## Practical discovery (no scope map required)

A feature can be governed by a document whose filename does not resemble the code path. After inspecting code owners/callers/tests, search both **paths and behavior terms**, including protocol IDs, error names, configuration keys and integration boundaries. For an ignored or external Brain, search its actual filesystem contents rather than assuming `git grep` can see them. For example, use `grep -RniE 'payment|timeout|src/payments/' "$BRAIN/knowledge" "$BRAIN/sources" "$BRAIN/adrs"` for directories that exist. Follow matching documents' references and inspect the original authoritative source for exact contracts. Do not treat zero matches as proof there is no governing document; broaden to root knowledge and adjacent modules when uncertain.
