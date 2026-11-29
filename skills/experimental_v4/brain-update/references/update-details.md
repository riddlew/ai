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

---

## Detailed engineering procedure (retained from the original v4)

The procedures below supply concrete evidence, failure, edge-case and implementation guidance. They do not restore approval statuses, mandatory documents, repeated `brain-update` calls, per-increment approval pauses or execution-mode prompts. Established decisions and the current project policy take precedence.

**Open only for conditional branches described by SKILL.md.** The original full procedure is preserved below; current primary skill and policy govern where both discuss the same rule.


# Brain Update

**Mechanical synchronization inputs:** Use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" git --repo <repo> [--since <last-synced>]` for factual Git inventories and `git --pending --brain <brain> --branch <branch>` for the pending-file skeleton. Write confirmed project knowledge and branch-specific `Add/Change/Remove` entries yourself; scripts never auto-promote pending facts or rewrite producer-owned documents. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


`.brain/` is the project's central memory: what the project is, how it is built, what the user decided, what is open, and what is done. `brain-init` creates it. After that, this skill is the only writer of the root project-knowledge files, `adrs/`, `sources/`, and `knowledge/` (except that `brain-init` may register its two bundled guides in `00_index.md`). Other skills maintain their own Brain documents. They never invoke this skill automatically; the user explicitly requests knowledge synchronization when useful. Follow `CLAUDE.local.md` for decision authority.

**Always:**

- Write only inside `.brain/`. Verify implementation facts from code and git history; learn normative requirements from explicitly authoritative documents. Never run the project's code, tests, or build; a fact that needs an experiment goes in `spikes.md`.
- Never stage, commit, or push.
- Never dispatch subagents unless the user asks.
- Ask the user one question per message.

## 1. Find the brain

A brain is a folder that has `00_index.md`. Look first where the user says it is, or where a `Project brain:` line in your loaded instructions points. Then look at `.brain/` in the current worktree root. Inside a linked git worktree, then look at `.brain/` in the main checkout: the parent directory of `git rev-parse --path-format=absolute --git-common-dir`. Use the first brain you find, and write there. A `.brain/` folder without `00_index.md` (for example, one holding a spec another skill saved) is not a brain.

If the user gave a location, use it only if it is a brain, and tell them `/brain-init <path>` saves it for later sessions. If it isn't a brain, say so, and stop.

**No brain.** If none of these is a brain, change nothing and do nothing else: tell the user no brain was found and that they should run `/brain-init` first, then stop. This holds whether the user or another skill invoked you; a skill that invoked you continues without a brain. If a `Project brain:` line points to a folder that isn't a brain, say so too, and that `/brain-init <path>` points it at the right folder.

**Write access.** Follow `CLAUDE.local.md` §Worktrees and brain writes. If a write to the brain is denied or outside the session's authorized boundaries, stop, say what could not be updated, and ask how to proceed; never route around the restriction or write the brain anywhere else.

**Main branch and reminder.** Read the `Main branch:` line in `00_index.md`. If it is missing, or names a branch that doesn't exist (`git rev-parse --verify --quiet refs/heads/<name>` fails), detect the branch with `git symbolic-ref --short refs/remotes/origin/HEAD`, dropping the `origin/` prefix. If that fails, use a local `main` or `master` branch. If neither exists, ask the user which branch the root files describe. Write the line after `Git:`, replacing a stale one, and say so. Begin your reply with a list of the files in `.brain/pending/`: each one's branch, number of entries, and `Updated:` date. Mark a file "branch not found" when `git rev-parse --verify --quiet refs/heads/<branch>` fails. If `pending/` is empty or missing, list nothing.

## 2. Branches

The root files describe the main branch, and `Last synced` is always a commit on it.

**On another branch** (`git branch --show-current` isn't the main branch), write no branch-specific implementation facts or requirements from branch-only document revisions into the shared root files, `sources/`, or `knowledge/`. Instead, bring `.brain/pending/<branch>.md` up to date, writing a `/` in the branch name as `--`, from the template in `${CLAUDE_SKILL_DIR}/references/templates.md`. It covers the branch's committed change since `git merge-base <main branch> HEAD`; inspect staged, unstaged, and relevant untracked edits too, but label their effects provisional and do not present them as merged or completed. Write one entry per committed root-file change, under that file's heading, starting **Add:**, **Change:**, or **Remove:**, with a link to the governing feature documents or execution record when there is one. Remove entries the branch's code or authoritative source documents no longer support. Record source-document changes and intended changes to `sources/` or `knowledge/` in the pending file when they exist only on this branch; index them against the authoritative source from main after merge. Before updating a pending file, check its `Branch:` header; if the `/` → `--` mapping collides with a different branch, stop and report the conflict rather than overwrite another branch's entries. Still write the user's decisions, answers, glossary terms, open questions, and spikes straight into the root files (§3 steps 4–5). In `state.md`, list the branch's work as in progress on that branch, linking the pending file. In `00_index.md`, list the pending file and any new or changed `.brain` documents with their statuses. Leave `Last synced` alone. On a detached `HEAD`, ask which branch the work belongs to.

**The user says a branch merged.** Apply a merge only on the main branch; on another branch, say merges are applied from the main branch, and apply nothing. Check each entry in that branch's pending file against the current code, and apply the ones the code confirms to the root files. Report the rest, and ask whether to keep them pending (the branch may have more to merge) or drop them. Once no entry is left, delete the file, mark its `state.md` items done, remove it from `00_index.md`, and continue with §3. If none of its changes are in the code, say so, and keep the file.

**Abandoned branches.** Delete a pending file only when the user says its branch merged or was abandoned. Report a branch that isn't found; never act on it by yourself.

**Synced from another branch.** On the main branch, if `Last synced` exists but isn't an ancestor of `HEAD` (`git merge-base --is-ancestor <sha> HEAD` fails), the brain was last synced from another branch. Say so, and re-verify every root file against the main branch. Move descriptions of code that exists only on another branch into that branch's pending file; `git branch --contains <sha>` names the branch, and if it doesn't, ask. Set `Last synced` to `HEAD`. Skip this check on another branch: a sync on the main branch after the branch forked is normal.

## 3. Update

On the main branch:

2. Gather what changed since `Last synced`:
   - committed work: enumerate **all** paths and renames with `git log --stat <sha>..HEAD` and `git diff --name-status <sha> HEAD`, then inspect the actual diffs and surrounding source for every change that could affect project knowledge. Do not rely on commit messages or path names alone; avoid dumping unrelated large/generated diffs into context without inspecting their effects;
   - uncommitted work: inspect `git status --short`, relevant staged changes (`git diff --cached`), unstaged changes (`git diff`), and relevant untracked files (`git ls-files --others --exclude-standard`). `git status` alone is not evidence of behavior;
   - decisions, answers, and discoveries in the current conversation;
   - new or changed documents in `.brain/` subfolders;

   If `<sha>` no longer exists (after a rebase, say), re-verify every root file against the current code instead of diffing, and say so.

   If `<sha>` exists but is not an ancestor of `HEAD`, follow §2 "Synced from another branch".
3. Apply verified changes to **every root file they affect**. Add what is new, correct what changed, and remove what is no longer true. Do not rewrite unrelated facts. Root files describe the committed main-branch implementation, not a history of tentative edits. For an authoritative document, also update the relevant source map and technical knowledge (§4a); do not force its details into the root overview.
5. Add new terms to `glossary.md`, and use canonical terms in the root files you touch. Report term mismatches in subfolder documents rather than editing them.
6. Update `state.md` and the statuses in `00_index.md`, including new `features/`, `sources/`, and `knowledge/` documents. Index feature documents by canonical relative path, purpose, and status; treat `execution.md` as observed progress, not a specification. Inspect only task-relevant feature details rather than loading every feature document. When available, run `${CLAUDE_SKILL_DIR}/../brain-init/scripts/validate_feature_docs.py` against the selected brain's `features/` directory and report structural failures to the owning skills; do not edit their documents. Never mark a feature complete merely because its task files exist. Set `Last synced` to the full main-branch `HEAD` sha **only after verifying the committed changes it covers**. This SHA does not certify uncommitted changes or the version of an external source document; track document versions separately (§4a). Mark uncommitted work in progress, not done; do not present implementation facts based only on uncommitted edits as settled main-branch facts. Report those facts as provisional for a later sync after commit.
7. Split any root file over the size limit (§4).
8. Report the files you changed. For ingested documents, also report source identity/version, indexed sections, coverage gaps, and any knowledge marked stale or unverified. Then list everything that needs the user: contradictions, new open questions, new spikes, and stale documents owned by other skills.

### Authority

- **Implementation facts:** current code wins as evidence of what is implemented. When descriptive knowledge disagrees with code, correct the descriptive knowledge; do not pretend the code complies with an external requirement.

## 4. Root files

| File | Holds |
|---|---|
| `00_index.md` | `Last synced`, `Git`, and `Main branch` header lines; every `.brain` document with purpose and status, including `pending/` files and the two workflow guides |
| `01_about.md` | Purpose, users, core concepts, how it works |
| `02_features.md` | What each feature does, by module (progress lives in `state.md`) |
| `03_architecture.md` | Stack, runtime, platforms, components and what each owns, dependency direction, domain boundaries |
| `04_data_model.md` | Entities, schema, relationships, derived data |
| `05_settings.md` | User-configurable surface |
| `06_ux_interface.md` | Visual language, layouts, interactions |
| `07_integrations.md` | External tools, file formats, OS APIs |
| `08_error_logging.md` | Error handling, operations, observability |
| `09_user_decisions.md` | One entry per user decision, linking its source |
| `glossary.md` | Canonical terms (required) |
| `open_questions.md` | Questions only the user can answer |
| `spikes.md` | Unverified technical assumptions |
| `state.md` | Features: planned, in progress, or done, with links (required) |

A project-specific topic gets the next free number, for example `10_protocols.md`.

**Knowledge quality:** include source file paths for implementation-specific facts and preserve behavioral contracts, ownership, invariants, non-obvious API details, and known pitfalls. Explain the system rather than duplicating code; do not discard details that would force repeated rediscovery. When a fact has not been verified on the current branch, mark the uncertainty and scope instead of asserting it as current.

**Workflow guides:** `README.md` and `USAGE.md` are read-only snapshots installed by `brain-init` and registered as `reference` in the index. Do not treat them as project facts, rewrite them during sync, or count their size toward the project-knowledge root limits.

**Size:**
- When a root file passes about 4,000 words, move its detail into `.brain/NN_<topic>/<subtopic>.md`, and keep a summary in the root file with links to the detail. Never drop content while splitting.
- Keep all root files together under about 25,000 words. Past that, condense by moving detail out.

**Spikes** resolve three ways:
- **Confirmed:** move the fact into the relevant root file and remove the entry.
- **Deferred:** keep the entry, with a note.

**Glossary:** for each term, record what it means, what it includes and excludes, and how it differs from neighboring terms. Map UI labels to code and database names where they differ. Record aliases to avoid only when they prevent likely confusion. A new canonical term or a changed definition is a decision; confirm it with the user unless it is already established.

## 4a. Import and maintain authoritative technical documents

Use this workflow when the user asks to ingest a large technical document, points to an existing authoritative specification, or a previously indexed authoritative source changes. An external document becomes **authoritative only when the user or established project records designate it as such**; do not promote incidental reference material to requirements. Read the actual source, not only an earlier summary. This section complements normal Git syncing; it does not authorize modifying files outside `.brain/` or documents owned by other skills.

**Index once; retrieve by topic thereafter:**

1. **Identify and verify the source.** Record its **persistently accessible** repository path or stable URL, title, applicable systems, version/revision or content hash when available, and the date checked. Preserve the original in place; never replace or edit it. If the document only exists as a temporary chat attachment, report that future sessions need a stable project-accessible copy; do not imply an ephemeral path will work later. If the source cannot be opened or a section cannot be checked, mark that portion unverified rather than inventing a requirement or citation.
2. **Map the document.** Inspect its table of contents and relevant sections, tables, diagrams, appendices, and cross-references. Identify coherent technical topics (for example, framing, message formats, state machines, failure handling, and platform APIs). Create or update `.brain/sources/<source-slug>.md` using the source-map template. Map each covered topic to its **exact** source section/requirement ID and page, table, figure, or anchor where available, plus its corresponding brain knowledge file. Record coverage as `indexed`, `partial`, `unverified`, or `stale`; never claim complete coverage of unread material.
4. **Make it discoverable without loading it all.** Keep a concise overview and links in affected root files (`03_architecture.md`, `07_integrations.md`, etc.) and register the source map and topic documents in `00_index.md`. Use focused root and source-map reads, expanding when dependencies, provenance or uncertainty warrant broader context; technical knowledge is read **on demand** through the index. Never require loading every source document or technical topic for every task.
6. **Refresh incrementally.** On subsequent syncs, check the available source's version/hash and relevant Git changes. If it changed, re-examine affected sections and update corresponding topic files and source map. If you cannot verify them, mark them `stale` and report the gap. `Last synced` describes main-branch code, **not** the freshness of external source material.

**Precision rule:** The topic document is a retrieval aid, not a replacement for the original. For exact wire bytes, validation boundaries, compatibility claims, timing guarantees, and conformance testing, follow its references and verify against the authoritative section. If an indexed detail is not supported at the cited location, correct the brain and report it. Do not manufacture page numbers, section IDs, field encodings, or completeness claims. On a feature branch, put branch-only source changes into `pending/` rather than contaminating main-branch knowledge (§2).

## 5. ADRs

Write `.brain/adrs/NNNN-<slug>.md` (the next number, or `0001` if there are none) only when all three hold:

2. Credible alternatives existed, and a future maintainer could reasonably decide differently from the code alone.
3. Reversing it would need meaningful coordination, migration, or structural change.

Link the ADR from its `09` entry. Separate the user's stated rationale from your own inferences. Never rewrite an accepted ADR. Supersede it with a new ADR, and mark the old one `superseded` in the index.
