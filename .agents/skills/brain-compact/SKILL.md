---
name: brain-compact
description: Optional manual, preview-first information-preserving compaction of Brain Markdown with authority and producer ownership intact.
---

# Compact Existing Brain Documents

Use only on explicit user request. Usage: `$brain-compact [Brain file | feature slug | .brain] [--preview-only]`. Resolve `${SKILL_DIR}` to this `SKILL.md` directory, including in references. Substitute its absolute path in commands before execution. Codex does not set this shell variable.

Reduce redundant prose in **existing** `.brain` Markdown without altering meaning, authority, or verification evidence. This explicitly invoked skill is a **preview-first coordinator**, not a new writer for other skills' files.

## Workflow

1. **Determine scope.** Use inline by default and do not dispatch subagents unless explicitly requested. Resolve the Brain and named file or feature; scan the whole Brain only on explicit request, in feature-sized batches. Exclude `.brain/.notes/` from every inventory, read, preview and write. Skip generated `board/` records and their activity history. Exclude installed `README.md` / `USAGE.md` unless specifically requested. Respect worktree authorization.
2. **Inspect without edits.** Read target documents, provenance, established decisions, exact history and the relevant parents/children; identify each file's producing skill. Use `${SKILL_DIR}/../brain-init/references/compact-writing.md`. Separate binding decisions and acceptance criteria from descriptive code facts and execution evidence. Skip material that cannot be shortened without losing relevant information.
3. **Preview changes.** Show original → proposed text or a unified diff for each proposed file, with content retained, owner, estimated savings, semantic equivalence and affected references/authority. `--preview-only` ends here. Do **not write files before explicit user approval**. If equivalence cannot be supported, identify the blocker rather than guessing.
4. **Approve the preview.** User approval of specific wording changes permits **only those editorial changes**; it does not approve revised requirements, binding design or implementation. If the rewrite changes meaning or exposes a conflict with binding authority, stop and consult on the consequential change through the appropriate owning workflow.
5. **Apply through owners.** `brain-compact` **does not write producer-owned files**. If available, invoke the owning skills with the approved diff, stable IDs, unchanged metadata and explicit documentation-only scope: `brain-brainstorm` (brief and its authored ADRs), `brain-write-plans` (specifications/components/plans/tasks and its authored ADRs), `brain-implement` (`execution.md`; **no code change or increment advancement**), `brain-update` (root knowledge, ADR, sources and index), `brain-plan` (planning), and the corresponding review/diagnosis owner. Never commit or invoke implementation on the basis of compaction. If invocation is unavailable, **stop** and give a copyable owner command and context; never claim an unrun step completed.
6. **Validate and report.** After owner edits, compare actual content with the approved preview; preserve decisions, timestamps, stable IDs, actual commands/results, distinct checkpoints, source references. Run `validate_feature_docs.py` for changed feature docs where possible. Editorial-only changes do not invalidate descendants or require parent hashes; preserve references and unrelated work. Report previewed/applied/blocked files and verified savings. Failure to validate means incomplete.

Do not combine distinct historical events or replace necessary self-contained requirements with vague links. No safe reduction → report that, without rewriting.

**Read on demand:** `${SKILL_DIR}/references/compact-details.md` for example/owner routing; `${SKILL_DIR}/../brain-init/references/compact-writing.md` for shared style; `${SKILL_DIR}/../brain-init/references/feature-document-contract.md` for authority/validation.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
