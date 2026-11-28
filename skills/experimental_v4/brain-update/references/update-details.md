# Manual Brain update — detailed cases (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

**Only explicitly invoked by the user.** Own root project knowledge, `adrs/`, `sources/`, `knowledge/` and indexes. Do not edit other producer-owned feature, plan, execution, handoff, diagnosis, planning or review documents. Never access `.brain/.notes/` by default.

## Evidence and branch safety

Find the shared Brain and its `Main branch`/`Last synced` anchors. Use Git committed changes, relevant actual diffs, uncommitted state and new or changed source documents to identify affected areas. Prefer targeted root reads and source references; broaden when a changed dependency, rebase, rename or conflict makes it necessary. Verify exact source identities, versions, sections and original normative contracts. Keep unverifiable statements marked as such.

On main, advance `Last synced` only after coverage of verified committed main facts; do not silently certify uncommitted work. On non-main worktrees, keep branch-only implementation details provisional in `pending/<branch>.md`. Never mix unrelated branches or treat matching names as proof of merge. Reconcile after verified main merge/confirmation, preserving unrelated root content and user history.

## Content destinations

- `00_index.md`: location, main branch, last verified sync, index and project version marker where applicable.
- `state.md`, feature lists and core architecture: verified project state and canonical references.
- `09_user_decisions.md`: durable established user choices without duplicate full specs.
- `open_questions.md` / `spikes.md`: unresolved significant choices and unverified source questions.
- `adrs/`: enduring architecture decisions with explicit supersession and evidence.
- `sources/`: authoritative document maps by exact source sections and versions; linked `knowledge/` topics summarize verified details without overriding originals.
- `pending/`: branch-only/uncommitted implementation facts clearly labeled provisional.

Preserve factual provenance and avoid unnecessary updates to unchanged documents. Do not promote speculation or historical v4 approval status into new decisions. Never automatically create new feature stages, invoke project code/build/tests, dispatch subagents, stage or commit. Validate structural feature links and report broken references to their owners rather than rewriting them.

## Authoritative technical-source ingestion and refresh

Load this when the user explicitly invokes brain-update to incorporate a large specification, protocol document, vendor manual or changed source. An external document becomes authoritative only when designated by the user or an established project record. A temporary chat attachment is not a persistent source: record a stable accessible repository path/URL or disclose the continuity gap. Do not edit the source or claim unread sections were verified.

1. Identify title, canonical location, version/revision/hash, applicable systems and date checked. Confirm current and future access.
2. Map precise sections using the TOC, headings, numbered requirements, tables, diagrams, appendices and cross references. Create/update one source map with exact section/page/table/figure/anchor identifiers and topic-oriented knowledge references. Mark each section indexed, partial, unverified or stale and track missing areas. A map is not a substitute for the original.
3. Extract topic-oriented knowledge: formats and offsets/types/endianness, state-machine transitions, ordering, APIs, errors, invariants, limits, version differences, pitfalls and operations. Record enough verified detail for ordinary reasoning without reloading the whole original. Cite exact normative sections beside consequential claims. Distinguish source-required behavior, observed code, user-decided design and unresolved assumptions. Never transcribe the whole document or reduce a protocol to vague summaries.
4. Register concise pointers in the project index and relevant root files. Subsequent skills load source maps/knowledge by topic, expanding to the original for exact wire bytes, validation, timing, interoperability or conformance. No mandatory full-document loading.
5. Cross-check every consequential mapped claim against the original, including tables, diagrams and normative exceptions. Track uncovered requirement IDs and source-code or contract conflicts. Do not promote source statements into user decisions. Report unresolved consequential conflicts rather than guessing.
6. Refresh incrementally from source version/hash, Git history and actual changed sections; reread affected original passages and dependent knowledge. Mark unverifiable changes stale, and never advance source coverage without evidence. Last synced refers to verified main code, not external document freshness.

## Exact Git/provenance and branch synchronization

Find the one shared Brain, its main branch and last verified sync SHA. Inspect actual HEAD, ancestry, committed diffs/renames, staged/unstaged and relevant untracked changes and new user decisions. Use affected dependencies to select root/ADR/source files; broaden when history or relationships are unclear. Filenames or Git messages alone cannot establish source truth.

On main, advance Last synced only after checking verified committed main facts. If the sync anchor is not a verified ancestor, reconcile the divergent history rather than declaring a new baseline. Never certify uncommitted behavior as merged or committed.

In another branch/worktree, keep branch-only implementation facts in the branch-specific pending record; explicitly label provisional uncommitted facts. Durable user decisions can remain in their canonical homes with provenance. Do not overwrite colliding pending paths. Reconcile pending content only after verifying the actual merge on main, preserving unrelated history and confirming before destructive cleanup. A branch name or PR status is not proof of integration.

Root, ADR, source and knowledge files are update-owned. Do not edit producer-owned docs or reviews, run project builds/tests, stage/commit, dispatch subagents without explicit request or evade a denied write. Exclude private .brain/.notes/ from discovery absent explicit request for a specific read. Preserve source identities, coverage, conflicts and historical v4 metadata without reactivating approval gates. Report changed files, evidence, stale parts and blockers. Never invoke brain-update implicitly.
