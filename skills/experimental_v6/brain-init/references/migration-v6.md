# V5 to v6 migration

Use this procedure only on explicit request. The first pass is read-only. Keep v5 installed separately for recovery. Never let old and new writers operate on the same work concurrently. A v5 client cannot enforce a v6 retirement marker.

## Preview

1. Resolve the Brain once with `brain-tool resolve` and confirm every participating checkout sees it. Check ignored, tracked or external storage, primary checkout policy, other installed policies and any standalone Orca project root. Treat an invalid path or competing Brain as a blocker. Never enter `.notes/`, follow symlinks or copy entire directories.
2. Inventory only managed paths and references. For every proposed change list source, destination, checksum, reason, dependent links, affected writer and unresolved conflicts. Include existing decision files, active tasks, unresolved questions, baseline changes and pending reviews. Check current Git evidence. Never infer a committed state from task names, historical status, branch names or a checkbox.
3. Preview each policy with `python3 <brain-init>/scripts/reconcile_policy.py --policy <checkout>/CLAUDE.local.md`. Preserve saved locations and local additions. Interleaved customization needs manual review. Preview any replacements of the two installed guides separately.
4. Produce a disposition for each material legacy fact. Keep original paths by default when links or ownership are uncertain. Never edit a producer's document for migration. Propose the smallest link repairs to the owner. Resolve competing definitions before moving anything.

| Legacy data | Disposition |
|---|---|
| `00_index.md` and `01_about.md` | Preserve tracking mode, main branch and global constraints. Retain the original sync SHA as historical evidence. Start full audit coverage unverified unless a complete audit is established. Link topic entry points and directories. |
| `03_architecture.md` and `09_user_decisions.md` | Use `02_architecture.md` and `decisions.md` only after checking collisions and all inbound links. No parallel copies. |
| `02_features.md` and roots numbered 04–08 | Keep non-obvious constraints, rationale and open risks under the relevant existing topic or propose a focused topic. Preserve unclassified material. Never purge by filename or file age. |
| `spikes.md` and open questions | Retain unresolved investigations, dependent decisions and source locators. |
| Features, plans, ADRs, reviews, diagnoses, sources, knowledge and pending work | Preserve authorship, branch scope, coverage and IDs. Flag broken relationships and stale source versions. |
| `state.md` and `execution.md` | Check active work against the actual revision, review base, dirty changes, approvals and evidence. Retain historical records. Stop maintaining legacy status. Use a single item for each verified shared assignment. |

## Optional standalone Orca cutover

Skip this section when there is no standalone store. The board helper needs Python 3.10+ on Linux or macOS. It imports original tickets and history without changing versions. Completed items remain retrievable and stay out of the open overview. A planning decision or task definition remains in the original document.

Use absolute resolved paths. `PROJECT_ROOT` contains `.orca/tasks/`. `BRAIN_ROOT` contains `00_index.md`. Choose a new private backup directory outside both stores on the same filesystem as the Brain. Its parent must exist. Replace the example ID and link, repeating `--link` only for verified matches. Omit links for genuinely standalone assignments.

```sh
python3 "$BOARD_SKILL/scripts/migrate.py" \
  --project "$PROJECT_ROOT" --brain "$BRAIN_ROOT" --backup "$BACKUP" \
  --link wire=features/001-wire/05-tasks/TASK-001-decode.md
```

Verify the preview's IDs, owners, revisions and links against the legacy tickets and feature evidence. Do not import ambiguous or disputed work. An existing destination requires manual reconciliation. Never create a second store to work around conflicts.

## Apply and verify

After explicit authorization of each destination, pause all writers. Verify the preview checksums again. Save verified copies and checksums of the affected policies, guides and knowledge files outside the Brain in a separate authorized location. Do not include the private notes directory. The board helper saves only legacy ticket inputs and a manifest.

- Apply recognized policy replacements with `--apply --authorized-root <checkout>`. Execute only the reviewed changes through their respective owners. Obtain a separate explicit `brain-update` invocation for changes to existing project knowledge. Keep all unresolved or ambiguous material in place.
- For Orca repeat the preview command with `--apply <preview-token>`. The helper rejects changed inputs, freezes the adapter with `.orca/MIGRATED` and publishes the generated store atomically. After interruption correct the cause and repeat the identical command with the original token. An unchanged completed cutover reports `current`.
- With no legacy store, create items only for verified work that warrants tracking. Link the original records. An older `state.md` remains a historical snapshot. Never generate assignments from every feature file.
- Compare item counts and links, unresolved decisions, policy additions, revision evidence, current review gates and source citations. Run feature validation, `show ID` and a read-only `brain-next` rehearsal in each worktree. Repeat the preview. Require no unreviewed changes before switching participants to the same resolved root.

## Rollback

Pause writers again. Preserve and reconcile post-cutover edits separately. For an unchanged imported board repeat the same command with `--rollback` to preview, then add `--apply <original-token>`. The helper refuses modified work, preserves the retired board under the backup and reopens the original adapter. Never force a rollback over newer edits. Restore only verified files from the separate policy and knowledge backup after comparing checksums. Recheck links, original owners and outstanding reviews before resuming v5.
