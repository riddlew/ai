# Detailed workflow — brain-init

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Brain Init

**Mechanical setup:** After resolving the authorized brain location and tracking choice, preview and use `sh "${CLAUDE_SKILL_DIR}/scripts/brain-tool" init` for directory/index creation, bundled guide copying, an absent policy, and local Git exclusions. Pass `--save-location` when the selected Brain path should be recorded in `CLAUDE.local.md`; the script preserves existing project-specific instructions and refuses a conflicting saved location. Do not widen authorized write scope for an external Brain; if an existing index or customized policy needs reconciliation, preserve it and follow this skill's review rules. See `${CLAUDE_SKILL_DIR}/references/deterministic-tooling.md`.


Sets up a project's `.brain/`, or connects the project to an existing one. For new feature work, use the five-level structure described in `${CLAUDE_SKILL_DIR}/references/feature-document-contract.md` and the matching templates in `${CLAUDE_SKILL_DIR}/references/feature-document-templates.md`. No legacy feature-document migration or compatibility is required. Installs the shared `CLAUDE.local.md` policy and the bundled workflow guides (`USAGE.md` and `README.md`) without replacing project-specific instructions. `brain-update` maintains the brain afterward. For what goes where, read §4 (root files) and §5 (ADRs) of `${CLAUDE_SKILL_DIR}/../brain-update/SKILL.md`; read the file, don't invoke that skill. The templates are in `${CLAUDE_SKILL_DIR}/../brain-update/references/templates.md`. Follow `CLAUDE.local.md` for decision authority.

**Always:**

- Write only inside `.brain/`, plus the repository's `CLAUDE.local.md` and Git `info/exclude` (§0–1), without moving or rewriting existing feature-document layouts. Learn facts by reading code and git history. Never run the project's code, tests, or build; a fact that needs an experiment goes in `spikes.md`.
- Never edit producer-owned documents under `features/`, or documents in `planning/`, `diagnoses/`, or `reviews/`. Feature producers own their respective numbered levels and `execution.md`; `brain-init` only establishes the project brain and its shared policy.
- Never stage, commit, or push.
- Never dispatch subagents unless the user asks.
- Ask the user one question per message.

## 0. Install or reconcile the collaboration policy

The distributable source of the shared policy is **`${CLAUDE_SKILL_DIR}/references/CLAUDE.local.md`**. Use that file, not a policy reconstructed from memory or one already present in the project. The destination is `CLAUDE.local.md` at the checkout root (`git rev-parse --show-toplevel`), including when the skill is installed globally. Do not edit `CLAUDE.md`.

Perform this step **once per invocation that has a valid existing brain or is allowed to create one**, before reporting success or running the first-run investigation. Skip it if the supplied brain location is invalid, the saved location is broken, or branch/worktree safety checks forbid initialization. Run it even when `/brain-init` discovers that a valid brain already exists.

1. Read the **entire** current bundled policy. If the destination is absent, install it verbatim and add only an explicitly chosen `Project brain:` location. If an existing file has the Brain-managed heading `# Engineering Collaboration Policy` and older Brain rules, **replace its Brain-managed sections with the current bundled policy**, not a line-by-line additive merge. Treat the new bundled policy as the authoritative complete Brain workflow: obsolete approval, parent hash, context-map gates and execution-mode selection prompts must not survive the replacement.
2. **Preserve user data:** Read the destination fully and identify the existing exact `Project brain:` line (one valid location; conflicting/multiple lines are blockers). Identify unrelated project-specific headings, comments and instructions outside Brain-managed sections. Preserve these verbatim in a clearly separate project-specific section after the new policy, without duplicating headings or creating a second policy title. Never treat arbitrary unknown text inside a Brain-owned section as disposable. If it may be a user customization, **show a focused replacement diff and ask for explicit confirmation** before applying.
3. **Preview and verify:** Before modifying an existing file, compare the full candidate with the original. Confirm (a) new bundled policy content is complete and in order; (b) old Brain-managed sections are **replaced**, not appended; (c) `Project brain:` remains correct; (d) unrelated custom instructions survive; (e) no historical approval/context instructions conflict with the new policy. If safe distinction is impossible, leave the existing policy untouched and report the conflict instead of overwriting it. Apply only with authorized write access. Re-read the saved file and repeat the classification on a second run: if already current, make **no change**.
   - For recognized, unchanged historical policies use `python3 "${CLAUDE_SKILL_DIR}/scripts/reconcile_policy.py" --policy CLAUDE.local.md` to preview the *entire* proposed replacement. After inspecting the diff and verifying authorized scope, run again with `--apply --authorized-root <checkout>`. The helper preserves the saved `Project brain:` line and separate project-specific addenda; it **refuses** unknown interleaved customizations and does not modify them. If Python is unavailable, perform the same safe replacement by direct authorized file editing with the same review checks.
   - The deterministic `brain-tool init` command intentionally **preserves** an existing `CLAUDE.local.md` and may append only an authorized missing `Project brain:` location. **It does not perform this policy replacement.** `brain-init` must carry out the reviewed file reconciliation separately; a successful CLI init alone does not mean that the policy was upgraded.
4. Keep this personal file out of Git when possible. If it is untracked and `git check-ignore -q CLAUDE.local.md` fails, add exactly one `CLAUDE.local.md` entry to `info/exclude` under `git rev-parse --git-common-dir`. If it is already tracked, **do not stage or commit it** and report that the change will be visible in Git; `info/exclude` cannot hide tracked files.

After this step, continue with §1 or §2, and report whether the policy was installed, merged, or already complete. A valid brain's saved `Project brain:` line is handled separately in §1; never remove it during the policy merge.

## 0a. Install the bundled workflow guides

The distributable sources are `${CLAUDE_SKILL_DIR}/references/USAGE.md` and `${CLAUDE_SKILL_DIR}/references/README.md`. Install them as `USAGE.md` and `README.md` **at the root of the selected brain**, not at the repository root and not beside the installed skills. Always use the bundled copies; never copy the project's own `README.md` in their place. A brain stored outside the checkout gets the guides in that external brain.

Run this step whenever §1 finds a **valid, writable brain** and after §2 step 5 creates a new one. Obey the same write-safety rules as other brain operations (`${CLAUDE_SKILL_DIR}/references/CLAUDE.local.md` §Worktrees and brain writes); if the selected brain isn't writable, report that and ask how to proceed rather than writing to another location.

1. Confirm both bundled source files exist and can be read. If either is unavailable, report which one is missing; do not fabricate or substitute documentation.
2. For each destination, **copy** the bundled content if the file is absent. If its content is identical, leave it untouched. If a different file already exists, preserve it and report the difference; ask before replacing or reconciling it. Never silently overwrite a user-edited guide. Do not remove or move the bundled source.
3. Ensure `00_index.md` lists both guides under **Documents**, with purpose and status `reference`. This is the only exception allowing `brain-init` to modify an existing brain index after initial creation: add or correct **only these two inventory rows**; preserve the index header lines, all other rows, and `Last synced:`. Don't treat the guides as implementation knowledge or a new sync event.
4. Report each guide as installed, already current, or different and preserved. If either guide couldn't be copied, do not report the documentation installation as complete.

These are **workflow reference documents, not project-knowledge root files**. They are excluded from ordinary project-knowledge loading; consult relevant guide sections only, following the current collaboration policy for applicable project documents. The policy in §0 references `.brain/USAGE.md` and `.brain/README.md` for the normal in-repository layout; when `Project brain:` points elsewhere, resolve both guide paths inside that selected brain.

## 1. Start

A brain is a folder that has `00_index.md`: the folder a `Project brain:` line or the user names, or a `.brain/` folder in the repository.

**The user gave a path.** If that folder, or the `.brain/` inside it, has `00_index.md`, apply §0, save its location as below, install the guides (§0a) in that selected brain, tell the user `/brain-update` syncs it, and stop. If a different Brain also exists at a detected location, report the conflict; explicitly migrate or resolve it before automatic discovery can succeed. Otherwise stop unless the user explicitly requested first-run initialization at that location; use the external creation procedure below. To save a shared location, update the primary checkout policy and the active checkout policy if distinct, each within its own authorized scope:

1. In the `CLAUDE.local.md` prepared in §0, put the line `Project brain: <absolute path of the .brain folder>`. Replace an existing `Project brain:` line and keep all other content. A tracked file can be edited but must not be staged or committed; report that status.
2. If the file is untracked, ensure the Git exclusion from §0 is still in place (without adding duplicate entries).
3. Tell the user where you saved it. Claude Code loads `CLAUDE.local.md` from the working directory and every folder above it, so a line saved in the main checkout covers the worktrees inside it, such as `.claude/worktrees/`; a line saved in a linked worktree covers only that worktree.

**No path.** Run the central resolver defined in the collaboration policy. A valid selection is reused; errors stop the invocation. Exit 2 permits first-run setup only after checking the index's intended main branch (origin/HEAD, then local main/master, otherwise ask). First-run knowledge must come from a checkout of that branch, not detached HEAD or feature code.

**Where the first run creates it.** Recommend shared storage for sibling worktrees; ask before creating it. Use `brain-tool resolve --repo <checkout> --layout shared|local` to propose the location. For a new external Brain, use `brain-tool init --repo <primary checkout> --brain <chosen path> --tracking external --save-location`, after confirming the main branch and the actual write boundaries. No need to create a repository-local Brain first.

**Write access.** Follow `${CLAUDE_SKILL_DIR}/references/CLAUDE.local.md` §Worktrees and brain writes. If creating or writing the brain is denied or outside the session's authorized boundaries, stop, say what could not be written, and ask how to proceed; never route around the restriction or create the brain anywhere else.

A `.brain/` folder without `00_index.md` (for example, one holding a spec another skill saved) is not a brain; keep its files and index them during the first run.

## 2. First run

Take these steps in order.

1. **Investigate.** Read the README and docs, manifests and dependencies, entry points, module layout, tests, configuration, and recent `git log`. Never ask the user what the repository answers: language, frameworks, commands, settings, schema.
2. **Confirm storage layout, then tracking.** For an external Brain use `Git: external` and skip Brain tracking/exclusion. For a repository-local Brain ask whether `.brain` should be tracked in git, saying the default is **not tracked**: local to this machine. Recommend the default unless told otherwise. If the answer is no or no preference, ensure `.brain/` appears once in `info/exclude` under `git rev-parse --git-common-dir`. If yes, leave `.brain` visible to git. Either way, you never commit.
3. **Establish the canonical feature-document structure.** New features use `.brain/features/NNN-<stub>/01-brief/` through `05-tasks/`, with a separate `execution.md`, according to `${CLAUDE_SKILL_DIR}/references/feature-document-contract.md`. Do not generate empty feature folders as placeholders. The contract, templates, and structural validator at `${CLAUDE_SKILL_DIR}/scripts/validate_feature_docs.py` ship with this skill and are referenced by producer skills. The validator must remain installed alongside `brain-init`. Do not move, import, or translate legacy feature documents: this revision is a clean break. Keep existing general project knowledge and applicable ADRs in their established root locations.

4. **Interview the user. This step is required.** Never fill it from defaults, recommendations, or guesses. Ask one question per message about what the code cannot show:
   - purpose;
   - users;
   - goals, non-goals, and priorities;
   - planned features;
   - domain terms the code doesn't define;
   - decisions already made.

   Keep asking until every applicable root file can be written without guessing. When the user doesn't know, record the question in `open_questions.md` and move on. Never ask process questions this skill answers: the file layout, where something is recorded, or how `.brain` is ignored.
5. **Write the brain.** Create the applicable root files (`brain-update` §4) from the templates. Register `features/` in the index when feature documents exist; create feature subdirectories lazily when a producer first writes one. Leave out a root file that doesn't apply, and list it in `00_index.md` as "not applicable: <reason>"; never write a placeholder file. Record decisions the user already made in `09_user_decisions.md`, with an ADR only when one qualifies (`brain-update` §5). Planned integrations whose behavior is unverified (file formats, SDKs, OS APIs) go in `spikes.md`. Set `Last synced` to the full 40-character `HEAD` sha, and `Main branch:` to the main branch.
5a. **Install the workflow guides (§0a).** Copy the bundled `USAGE.md` and `README.md` into the brain and register them in `00_index.md`. The guides are not part of the root project-knowledge read.
6. **Report** what you created and the canonical feature-document conventions, then list the open questions and unverified assumptions.

## Explicit storage migration and shared policies

Migration is a storage move only, not a feature-document conversion. On explicit request, resolve the existing Brain and destination, enumerate Git worktrees, check tracked files (never stage/remove tracked files automatically), saved paths and independent repository/Brain write authorizations. Stop for any destination content, symlink ambiguity, concurrent writer, differing saved path or tracked Brain until resolved. Pause all Brain writers. Preview the source, destination, policy changes, index `Git:` change to `external`, and verification/rollback steps. After authorization, move the entire directory (including private `.notes/` without reading their contents), preserving all files and metadata; use a same-filesystem rename where possible, otherwise a verified copy before removing the source. Verify every file, index and all affected policy references before declaring success; if a step fails, retain the original or restore it and report partial changes. Preserve `Last synced:` and all producer-owned content. Update exact `Project brain:` lines in primary and linked checkout policies, retaining unrelated instructions. Re-run the resolver from each checkout and ensure it returns one Brain. Never move a Brain automatically or leave a second live copy. External Brain backups are the user's responsibility.

Optional parent policy: install the bundled policy in the workspace root only with explicit authorization and confirmation that the agent loads parent instructions and that the workspace is dedicated to this repository. Keep per-checkout custom instructions intact, reconcile conflicting managed sections with user review, and persist the canonical path in the primary checkout so the resolver does not depend on parent-policy loading. Never assume a parent directory is authorized.
