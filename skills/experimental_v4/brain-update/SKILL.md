---
name: brain-update
description: Manually synchronize verified durable Brain project knowledge, sources and ADRs with code and established user decisions.
disable-model-invocation: true
---

# Brain update — manual only

Run **only when the user explicitly invokes this skill**. No other Brain skill may automatically invoke it. Before/after implementation sync is optional; no approval-only sync or document-status maintenance.

Own root knowledge, `adrs/`, `sources/`, `knowledge/` and indexes. Do not silently rewrite producer-owned feature docs, plans, execution or handoffs. Exclude `.brain/.notes/` from all discovery and operations. Follow the installed v4 project policy and authorized shared Brain/worktree boundaries; never bypass denied writes.

Resolve `.brain/00_index.md`, main branch and last verified sync. Inspect committed changes, relevant actual diffs, pending/uncommitted work, new authoritative sources, and changed decisions. Prefer verified delta-based reading of affected root knowledge and dependencies rather than rereading every root document; expand when history, renames or relationships are uncertain. Keep source-section attribution, version/coverage and original authoritative document semantics.

Main-branch knowledge reflects verified main commits; branch-only changes remain provisional in `pending/<branch>.md` until confirmed on main. Record durable decisions once in their canonical location and refer to them elsewhere. Maintain source maps/ADRs/root index, stale flags and provenance. Never infer approval from historical metadata or promote suggestions to decisions. Do not run project builds/tests, dispatch subagents without explicit request, or stage/commit/push.

Report verified changes and source gaps concisely. Read `references/update-details.md` for authoritative long-document ingestion or refresh, complex merges, conflicting provenance, difficult branch reconciliation, or history recovery.

## Resolve authoritative scope and Git provenance

1. Locate one valid `.brain/00_index.md` via explicit path, saved project location, current worktree or linked main checkout. Follow the installed policy for authorization and privacy. Never traverse `.brain/.notes/`.
2. Read `Main branch:` and `Last synced:` from the index, then verify the relevant commit ancestry and current branch. Examine actual changed files, renames, staged/unstaged work and relevant untracked sources; file names and commit messages alone are insufficient evidence.
3. On main, only record facts verified against main commits. Advance `Last synced` to full main HEAD only when the claimed committed coverage is verified; do not certify provisional edits as committed. If the anchor is stale or invalid, widen inspection and disclose what cannot be reconciled.
4. On another branch, store branch-only implementation facts in `pending/<branch>.md`, identifying provisional uncommitted evidence separately. Do not contaminate main-root project facts. Reconcile pending entries only after verified merge/abandonment and user direction; branch names are not merge evidence.
5. Prefer targeted reads of affected root documents, technical knowledge, source maps and their dependencies, expanding if changes cross ownership boundaries or the last sync cannot be trusted. Never use selective context as an exclusion rule.

## Update only durable, verified knowledge

- Keep the single authoritative owner per decision and the original source's precedence. Inspect applicable code, configuration, tests, requirements and decisions before recording implementation or architectural claims. Never promote an assistant recommendation or unspecified document claim into user authority.
- Maintain `00_index.md`, `state.md`, and affected project-knowledge files; preserve unrelated facts and terminology. Put established user choices in `09_user_decisions.md`, significant enduring architectural alternatives in ADRs, uncertain material claims in `spikes.md`, and unanswered choices in `open_questions.md`.
- Use `sources/<source>.md` as a map to exact source revisions, sections, tables and figures. Store topic-oriented technical guidance under `knowledge/<domain>/<topic>.md`. Include invariants, field widths, offsets, endianness, message layouts, errors, state transitions and compatibility only when verified against the authoritative original.
- Mark `indexed`, `partial`, `unverified` and `stale` accurately. A summary is a retrieval aid, not a substitute for source conformance. If a large document exists only as a temporary attachment, report the need for a stable future-session source.
- When refreshing sources, identify version/hash changes, recheck affected sections and neighboring dependencies, and update only verified topics. Record mismatches between code, governing requirements and source documents without silently resolving consequential conflicts.
- Do not edit specifications, plans, execution records, handoffs or other producer-owned artifacts. Validate structural links and report issues to the owning workflow. No status transitions or `parent_hashes` management.

## Finish without synchronization overhead

Run only on explicit user invocation. Never run project builds or tests, dispatch unrequested subagents, or stage/commit/push. Report files changed, commit/source provenance, coverage gaps and unresolved contradictions. No sync is required merely because brainstorming, a spec or a plan was written. Read `references/update-details.md` for deep source ingestion, merge/rebase history and ADR reconciliation.
