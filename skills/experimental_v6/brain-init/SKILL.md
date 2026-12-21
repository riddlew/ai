---
name: brain-init
description: Use when setting up or locating a project brain, or installing its collaboration policy and workflow guides.
---

# Brain Init

Create or reconnect **one** project Brain (`00_index.md` required), install the bundled collaboration policy and workflow guides, and discover project knowledge without guessing. Never run project code/tests or commit; do not edit feature, planning or review documents.

## Version migration

Only on an explicit `/brain-init migrate-v6` request, follow `references/migration-v6.md`. Preview first. Never infer permission to migrate a store from setup, policy reconciliation or ordinary startup.

## Workflow

1. **Locate and authorize.** Use `brain-tool resolve` as defined in the bundled collaboration policy; distinguish no Brain (exit 2) from invalid/conflicting locations (error). Resolve `BRAIN_ROOT` separately from `REPO_ROOT`. For a new Brain, recommend the shared parent layout for sibling worktrees, or repository-local for ordinary checkouts; use `resolve --layout shared|local` after the user's choice. A saved but invalid location is a blocker, not permission to create another Brain. An explicitly authorized migration follows `init-details.md`; never move automatically.

**Write access.** Follow `CLAUDE.local.md` §Worktrees and brain writes. If a required write is denied or outside the session's authorized boundaries, stop and report it; never route around the restriction or copy the Brain elsewhere.


2. **Policy and guides.** Read `${CLAUDE_SKILL_DIR}/references/CLAUDE.local.md`. Install the bundled policy if missing. **If an existing `CLAUDE.local.md` has the older Brain-managed policy, replace those managed rules with the entire current bundled Brain policy**, rather than merging new statements beside old approval/context instructions. Preserve the existing `Project brain:` path, **preserving project-specific instructions** and unrelated project customization verbatim. Preview the replacement, inspect its diff and apply only inside authorized write boundaries. For **unmodified historical v4/v5 policies (including the pre-rehearsal and pre-shared-layout policies)**, the optional `python3 "${CLAUDE_SKILL_DIR}/scripts/reconcile_policy.py" --policy CLAUDE.local.md` previews and `--apply --authorized-root <checkout>` performs a safe replacement; it refuses ambiguous modifications. Otherwise reconcile the policy sections manually with explicit user review. A customized rule that cannot be safely distinguished from old Brain-managed content requires the user's decision before editing. Install the bundled `USAGE.md` and `README.md` **inside the selected Brain** (not the repository's README); preserve differing user copies. Register guide rows without changing `Last synced`. For actual commands, see `${CLAUDE_SKILL_DIR}/references/deterministic-tooling.md`; preview before `--apply`, specify an authorized root and optionally `--save-location`.
3. **If creating a new Brain:** do so from the main checkout or authorized shared location; choose tracked versus ignored with the user for repository-local storage (ignored is the default). For an external Brain use `--tracking external --save-location`; no Brain Git exclusion is needed. Persist the shared path in the primary checkout policy, which the resolver reads even from sibling worktrees. Install or reconcile the current checkout policy when initializing there. Never assume an external directory is writable. Inspect source, tests, manifests, docs and Git history for discoverable facts. Group questions about consequential unknowns that affect future work. Record unresolved facts as questions, not assumptions.
4. **Create knowledge.** Use the root schemas in `${CLAUDE_SKILL_DIR}/../brain-update/references/templates.md`, relevant root purposes and ADR conventions in `brain-update`. Create a compact index with `Initialized at:`, `Last synced: unverified` and `Main branch:`. Apply the six conditions and duplication check in “Selecting durable knowledge” in `references/compact-writing.md`. Create only useful project context, decisions and topic files. Omit inventories and empty categories. Features use `01-brief/`, `02-specifications/`, `03-components/`, `04-implementation-plans/`, `05-tasks/` and separate `execution.md`, described in `${CLAUDE_SKILL_DIR}/references/feature-document-contract.md`.
5. **Report** actual Brain path, installed/preserved policy and guides, Git tracking, missing decisions and next valid workflow. `brain-update` owns root knowledge afterward.

## Exceptions requiring detailed procedure

Read `${CLAUDE_SKILL_DIR}/references/init-details.md` when reconciling an existing customized policy, a linked worktree or external Brain, a broken saved path, first-run interviews, or legacy document layouts.

**Existing-project migration:** Treat the bundled `CLAUDE.local.md` as the complete canonical Brain-managed policy. If the installed file still uses old Brain rules (approval states, parent fingerprints, mandatory context-map gate or old execution-mode prompts), **replace the old Brain-managed policy as a unit**, preserving the exact valid `Project brain:` line and separately identifiable non-Brain project customizations. Never append a second policy or leave conflicting historical sections in place. If a custom instruction is interleaved with the managed policy and its ownership is uncertain, show the proposed diff and ask the user before changing it. Re-run and verify idempotence; no silent removal of project-specific instructions. **Do not move, import, or translate legacy feature documents** as part of initialization. Never stage, commit or push. Do not dispatch subagents unless asked.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
