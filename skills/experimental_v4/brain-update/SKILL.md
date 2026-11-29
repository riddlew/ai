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

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Keep the **single shared Brain** accurate and attributable to the proper main branch. This skill owns root project knowledge, `adrs/`, `sources/`, `knowledge/`, and indexes—not producer-owned feature, execution, planning, diagnosis or review files.


## 1. Resolve and protect the Brain

Locate a valid `00_index.md` Brain from user path, saved `Project brain:`, current worktree, then linked main checkout. If missing, stop and request `/brain-init`. Use the index's `Main branch:`, checking Git if missing. **Write access.** Follow `CLAUDE.local.md` §Worktrees and brain writes. If a required write is denied or outside the session's authorized boundaries, report it and **never route around the restriction**.

## 2. Keep branches isolated

- **Main:** `Last synced` must identify a verified ancestor of main `HEAD`; if it doesn't, re-verify root descriptions before syncing. Never certify uncommitted work as committed.
- **Other branch:** committed and uncommitted branch-only implementation facts go in `pending/<branch>.md`, not main-root files or main source knowledge. Separate provisional uncommitted facts. Continue recording genuine user decisions/open questions in their root homes. Do not overwrite a pending filename collision.
- **Merged/abandoned:** only reconcile/remove pending entries on main after user confirmation and verification against actual merged code; report any unsupported entries. Never infer a merge from a branch name or status.

## 3. Sync the evidence

1. Read **every project-knowledge root file**, unless already retained accurately this session; exclude the bundled `USAGE.md` and `README.md`. **Do not use selective context loading** to skip root files during main-branch sync.
2. Gather full commits/renames since `Last synced`, staged/unstaged and relevant untracked content, session decisions, changed Brain documents and external source updates. Use `brain-tool git` for inventories if helpful; **inspect actual diffs and relevant source**, not just names or messages.
4. Keep source maps and topic-specific technical knowledge traceable to source identities, versions, exact sections and coverage statuses. Verify exact protocols and conformance against originals; a summary never overrides its authority. Mark stale/unverified parts, don't invent contents or promote incidental references to requirements.
5. Update `state.md`, `00_index.md`, branch pending inventory and document statuses. Report broken feature relationships with `validate_feature_docs.py` but leave correction to producers. Update `Last synced` to full main HEAD **only after** verifying the committed facts covered. Do not claim completeness for provisional/uncommitted changes.
6. Report files updated, source provenance/coverage gaps, unresolved contradictions, and next owner actions.

## 4. Read detailed instructions only when applicable

- `${CLAUDE_SKILL_DIR}/references/update-details.md`: branch merge and rebase recovery, indexed technical document ingestion, source coverage, exact root-file destinations, size limits, ADR supersession, stale status, and full pending-entry template.
- `${CLAUDE_SKILL_DIR}/references/templates.md`: root, source, knowledge and ADR document shapes.
- `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md`: file scaffolds, factual Git inventories and authorized write scope.

**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.
