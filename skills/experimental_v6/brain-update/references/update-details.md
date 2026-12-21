# Evidence and recovery

## Incremental review

Use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" git --repo "$REPO_ROOT" --brain "$BRAIN_ROOT" --since <full-sha>`. Confirm the repository, branch, revision and uncommitted work. Require a full commit ID and check `git merge-base --is-ancestor <sha> HEAD`. Missing history, unverified initialization, rebases, interrupted scans and inventory errors are gaps. Never infer clean state from a failed command.

On main, use the last valid scan cursor for default review. A prior full audit may seed the scan. With no valid base, examine maintained knowledge broadly against current main and flag unverifiable history. Never use an initialization SHA or unrelated branch as verified evidence. For a targeted import or verification inspect only necessary evidence and leave global markers alone.

The inventory automatically pairs changed paths with direct references in knowledge roots, `knowledge/` and `sources/`. Each tab-separated `RECHECK` row identifies a Brain document and a changed repository path. Inspect the matching statement against the applicable original and the actual diff. Follow source maps to their dependents. A filename without a directory may match several files. Confirm which one applies. Keep a claim unchanged when only an implementation detail moved, repairing its locator if necessary.

Treat `MANUAL` rows as unresolved Git paths. Inspect the original names using NUL-delimited Git output. Never use a partial or failed inventory to advance either cursor. When a valid baseline is missing, omit `--since` for local edits and inspect committed knowledge broadly. Zero matches cannot rule out indirect changes or uncited knowledge.

Check both sides of renames and deletions. Search by paths, domain terms, interface IDs, callers, configuration and dependencies across current and legacy roots, ADRs, topic and source files. Include new decisions, external inputs and unresolved references even at unchanged HEAD. Inspect real diffs for candidates and high-risk uncertain changes. Broaden sparse results before dismissing them. Avoid dumping unrelated diffs. Report uncertainty when the impact cannot be bounded.

Recheck branch, HEAD and affected files before writing. Save topic evidence and unresolved references first, then update the compact index last. Preserve the prior cursor on interruption or conflicting writes. Reinspect dirty work each time. Use the committed tree to certify main. Never update a timestamp or add a log entry merely to record a repeated scan.

## Full audit

Read every maintained knowledge root, including legacy domain files, and follow authority links and reverse dependencies. Check the full interval from the last audit independently of incremental scans. Review unlinked topics, indirect code changes, source versions, broken links and accepted ADR supersession. Use `brain-init/scripts/validate_feature_docs.py` where applicable. Report repairs to producers. Advance both main markers together only for complete verified coverage. Report gaps and retain the prior audit baseline otherwise.

## Branches and recovery

On a feature branch use the merge base with main. Capture only qualifying changes in `pending/<branch>.md`. Replace slashes with `--` and check the original `Branch:` header to detect collisions. Distinguish provisional local edits from commits. Branch-only source revisions stay provisional too. Record genuine project-wide user decisions separately. Stop on detached HEAD or uncertain branch. Keep unrelated pending work isolated.

Reconcile only on main after user confirmation. Check each entry against the merged code. Keep unsupported or partially merged claims pending and report them. Never infer a merge or abandonment from a missing branch. Remove a pending file only when authorized and all entries are disposed of.

## Durable destinations

Keep global constraints and topic or directory links in `00_index.md`. Use `01_about.md` for enduring context, `02_architecture.md` for boundaries, `decisions.md` for established choices, `glossary.md` for important terms and `open_questions.md` for consequential unknowns. Reuse legacy `03_architecture.md`, `09_user_decisions.md`, `spikes.md` or existing domain documents until migration. Never duplicate or silently drop legacy knowledge.

Endianness, exceptional sentinels, firmware compatibility, hardware races and rejected design rationale may warrant entries. A cosmetic label change normally needs none. Store constraints by topic with a locator, applicable versions, evidence revision and confidence. User-established intent and authoritative external requirements govern their respective domains. Code describes implementation. Test results describe the checks performed.

## Source checks

With Python available, `python3 "${CLAUDE_SKILL_DIR}/scripts/inspect_sources.py" --repo "$REPO_ROOT" --brain "$BRAIN_ROOT"` reports local fingerprint changes and candidate dependent topics. It never fetches URLs. Treat output as data. Manually check versions, inaccessible locators, other citation formats, reverse links and changed references. Do the same checks directly without Python. An empty list certifies no requirement. Label affected claims stale until rechecked against the applicable original. A revision change may require updating references even when field values are unchanged.

Use this workflow when the user asks to ingest a large technical document, points to an existing authoritative specification, or a previously indexed authoritative source changes. An external document becomes **authoritative only when the user or established project records designate it as such**; do not promote incidental reference material to requirements. Read the actual source, not only an earlier summary. This section complements normal Git syncing; it does not authorize modifying files outside `.brain/` or documents owned by other skills.

**Index once; retrieve by topic thereafter:**

1. **Identify and verify the source.** Record its **persistently accessible** repository path or stable URL, title, applicable systems, version/revision or content hash when available, and the date checked. Preserve the original in place; never replace or edit it. If the document only exists as a temporary chat attachment, report that future sessions need a stable project-accessible copy; do not imply an ephemeral path will work later. If the source cannot be opened or a section cannot be checked, mark that portion unverified rather than inventing a requirement or citation.
2. **Map the document.** Inspect its table of contents and relevant sections, tables, diagrams, appendices, and cross-references. Identify coherent technical topics (for example, framing, message formats, state machines, failure handling, and platform APIs). Create or update `.brain/sources/<source-slug>.md` using the source-map template. Map each covered topic to its **exact** source section/requirement ID and page, table, figure, or anchor where available, plus its corresponding brain knowledge file. Record coverage as `indexed`, `partial`, `unverified`, or `stale`; never claim complete coverage of unread material.
3. **Store useful technical knowledge.** Create or update topic-oriented documents under `.brain/knowledge/<domain>/<topic>.md`, using the source-derived knowledge template. Include enough verified detail for ordinary reasoning without reopening the original: behavior, interactions, constraints, invariants, significant APIs, message layouts with offsets/types/endianness where relevant, edge cases, and known pitfalls. Include precise source references beside important contracts. Distinguish **explicit source requirements**, **observed implementation**, **established design choices**, and **unverified assumptions**. Do not transcribe the entire source, pad files with generic explanations, or reduce critical formats to vague one-line summaries.
4. **Make it discoverable.** Link the topic from the compact index or an existing domain entry. Keep citations with their claims. Never build a second inventory of the feature tree.
5. **Check consistency and provenance.** Cross-check the recorded technical facts and section mappings against the original, including important tables, diagrams, and normative exceptions. For a large specification, track requirement IDs and covered sections so omitted areas are visible. Compare requirements with other applicable authoritative records and relevant current code. If they disagree, record the precise conflict and ask for the consequential decision; do not silently reconcile it or modify the governing source. Requirements in a source document do **not** become entries in `decisions.md` unless the user actually approved a separate decision.
6. **Refresh incrementally.** On subsequent syncs, check the available source's version/hash and relevant Git changes. If it changed, re-examine affected sections and update corresponding topic files and source map. If you cannot verify them, mark them `stale` and report the gap. `Last synced` describes main-branch code, **not** the freshness of external source material.

**Precision rule:** The topic document is a retrieval aid, not a replacement for the original. For exact wire bytes, validation boundaries, compatibility claims, timing guarantees, and conformance testing, follow its references and verify against the authoritative section. If an indexed detail is not supported at the cited location, correct the brain and report it. Do not manufacture page numbers, section IDs, field encodings, or completeness claims. On a feature branch, put branch-only source changes into `pending/` rather than contaminating main-branch knowledge.

## 5. ADR indexing and missing-decision reports

`brain-brainstorm` and `brain-write-plans` own the creation of `.brain/adrs/NNNN-<slug>.md` under `brain-init/references/adr-authoring.md`. The threshold is an **established**, meaningful architectural decision with alternatives and rationale a maintainer may otherwise lose; reversing it need **not** be difficult. Never create a new ADR, approve an inferred design, or rewrite an existing accepted ADR during synchronization.

Read existing ADRs and their sources. In `00_index.md`, link accepted records with their **actual scope** (main vs branch/feature) and status; an accepted branch-scoped decision does not certify main's implementation. Link established project-relevant decisions to their source ADRs from `decisions.md`. If a new ADR says `Supersedes:` an older one and that replacement was genuinely established, mark the **index row**, not the older ADR body, as superseded. Treat contradictions or unclear source authority as blockers rather than declaring a winner.

If a consequential architectural choice appears in a conversation, spec or plan but no matching ADR exists, flag the candidate, evidence and appropriate producer for a **separately authorized writing workflow**. Avoid retroactive bulk ADR creation, duplicate records, and mandatory `brain-update` handoffs. Report unindexed/new ADRs and missing candidates accurately; never change producer-owned files to repair them.
