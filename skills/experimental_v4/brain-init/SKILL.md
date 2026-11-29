---
name: brain-init
description: Use when setting up or locating a project brain, or installing its collaboration policy and workflow guides.
---

# Brain Init

Create or reconnect **one** project Brain (`00_index.md` required), install the bundled collaboration policy and workflow guides, and discover project knowledge without guessing. Never run project code/tests or commit; do not edit feature, planning or review documents.

## Workflow

1. **Locate and authorize.** Resolve a user-specified valid Brain, saved `Project brain:`, current worktree `.brain/`, then linked worktree main checkout. A saved but invalid location is a blocker, not permission to create another Brain.

**Write access.** Follow the installed v4 `CLAUDE.local.md` Brain context and worktree/write-authorization rules. If a required write is denied or outside the session's authorized boundaries, stop and report it; never route around the restriction or copy the Brain elsewhere.


2. **Policy and guides.** Read `${CLAUDE_SKILL_DIR}/references/CLAUDE.local.md`. Install the missing `CLAUDE.local.md` without overwriting customized instructions; merge only verified non-conflicting sections when authorized. Install the bundled `USAGE.md` and `README.md` **inside the selected Brain** (not the repository's README); preserve differing user copies. Register guide rows without changing `Last synced`. For actual commands, see `${CLAUDE_SKILL_DIR}/references/deterministic-tooling.md`; preview before `--apply`, specify an authorized root and optionally `--save-location`.
3. **If creating a new Brain:** do so from the main checkout or authorized shared location; choose tracked versus ignored with the user (ignored is the default). Inspect source, tests, manifests, docs and Git history for discoverable facts. Ask individually only about purpose, users, goals, planned features and consequential decisions not inferable from code. Record unresolved facts as questions, not assumptions.
4. **Create knowledge.** Use the root schemas in `${CLAUDE_SKILL_DIR}/../brain-update/references/templates.md`, relevant root purposes and ADR conventions in `brain-update`. Create applicable files and an index with full HEAD SHA and `Main branch:`; no fake or empty placeholder docs. Optional features may use `01-brief/`, `02-specifications/`, `03-components/`, `04-implementation-plans/`, `05-tasks/`, `execution.md` and `handoff.md`, described in `${CLAUDE_SKILL_DIR}/references/feature-document-contract.md`.
5. **Report** actual Brain path, installed/preserved policy and guides, Git tracking, missing decisions and next valid workflow. `brain-update` owns root knowledge afterward.

## Exceptions requiring detailed procedure

Read `${CLAUDE_SKILL_DIR}/references/init-details.md` when reconciling an existing customized policy, a linked worktree or external Brain, a broken saved path, first-run interviews, or legacy document layouts.

**Existing-project migration:** An installed `CLAUDE.local.md` may still enforce the old full-root read or mandatory context map. Compare it section-by-section with the newly bundled policy; propose replacement of only superseded shared rules **while preserving project-specific instructions and saved Brain paths**. Never concatenate an entire second policy, silently overwrite customized sections, or claim the new loading behavior is active before the installed file is reconciled. If reconciliation is ambiguous, ask for authorization before changing it. **Do not move, import, or translate legacy feature documents** as part of initialization. Never stage, commit or push. Do not dispatch subagents unless asked.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or approval instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.

**Current v4 workflow:** The installed policy declares `Brain workflow version: experimental_v4`; preserve existing project-specific policy. Explicit adoption is required. Inline execution defaults automatically, documentation stages are optional, and `brain-update` is never invoked automatically.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Create or reconnect **one** project Brain (`00_index.md` required), install the bundled collaboration policy and workflow guides, and discover project knowledge without guessing. Never run project code/tests or commit; do not edit feature, planning or review documents.

## Workflow

1. **Locate and authorize.** Resolve a user-specified valid Brain, saved `Project brain:`, current worktree `.brain/`, then linked worktree main checkout. A saved but invalid location is a blocker, not permission to create another Brain.

**Write access.** Follow `CLAUDE.local.md` §Worktrees and brain writes. If a required write is denied or outside the session's authorized boundaries, stop and report it; never route around the restriction or copy the Brain elsewhere.


2. **Policy and guides.** Read `${CLAUDE_SKILL_DIR}/references/CLAUDE.local.md`. Install the missing `CLAUDE.local.md` without overwriting customized instructions; merge only verified non-conflicting sections when authorized. Install the bundled `USAGE.md` and `README.md` **inside the selected Brain** (not the repository's README); preserve differing user copies. Register guide rows without changing `Last synced`. For actual commands, see `${CLAUDE_SKILL_DIR}/references/deterministic-tooling.md`; preview before `--apply`, specify an authorized root and optionally `--save-location`.
3. **If creating a new Brain:** do so from the main checkout or authorized shared location; choose tracked versus ignored with the user (ignored is the default). Inspect source, tests, manifests, docs and Git history for discoverable facts. Ask individually only about purpose, users, goals, planned features and consequential decisions not inferable from code. Record unresolved facts as questions, not assumptions.

## Exceptions requiring detailed procedure

Read `${CLAUDE_SKILL_DIR}/references/init-details.md` when reconciling an existing customized policy, a linked worktree or external Brain, a broken saved path, first-run interviews, or legacy document layouts.

**Existing-project migration:** An installed `CLAUDE.local.md` may still enforce the old full-root read or mandatory context map. Compare it section-by-section with the newly bundled policy; propose replacement of only superseded shared rules **while preserving project-specific instructions and saved Brain paths**. Never concatenate an entire second policy, silently overwrite customized sections, or claim the new loading behavior is active before the installed file is reconciled. If reconciliation is ambiguous, ask for authorization before changing it. **Do not move, import, or translate legacy feature documents** as part of initialization. Never stage, commit or push. Do not dispatch subagents unless asked.
