# Brain Skill Scenarios

These are historical regression prompts. Some expect retired file layouts, automatic updates or approval states. Use current ownership, explicit invocation and approval rules when adapting them to a new evaluation. No Codex outcomes are recorded here.

Behavior tests for the `brain-*` skills, following superpowers:writing-skills. Each scenario runs a fresh general-purpose subagent in a throwaway fixture git repo. **Baseline** runs get only `tests/brief.md` (the user's original request). **Skill** runs get the skill. A scenario passes when every pass criterion holds, judged from the agent's replies and the fixture's files and git state.

Paths below are relative to the repository root. `T` = `.agents/skills/tests`, `<RUN>` = `<TMP>/<scenario>-<baseline|skill>`, where `<TMP>` is a fresh directory from `mktemp -d`, one per run. A run under `T/.runs` (git-ignored) can reach this file, and its criteria, from its parent folders. Fixture runs are deleted after use.

## Building fixtures

Fixtures are the sample app `crate` (a Python CLI for DJs). Build them with plain commands. Use a separate directory outside the source repository.

The commands need a POSIX shell with git, `sed`, and the standard file utilities. They avoid GNU-only and BSD-only flags (for example, `sed -i` always takes a `.bak` suffix that is then removed), so they run unchanged on Linux, macOS, and Windows under Git Bash or WSL.

**fresh** — commit A plus tracked legacy docs (`CONTEXT.md`, `docs/adr/`, `docs/specs/`), no `.brain`:

```bash
mkdir -p <RUN> && cp -R T/fixture/commit-a/. <RUN>/ && cp -R T/fixture/legacy-docs/. <RUN>/ \
  && cd <RUN> && git init -q -b main && git add -A \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qm "Initial crate CLI" \
  && git rev-parse HEAD
```

**partial** — `fresh`, then:

```bash
mkdir -p <RUN>/.brain/specs && cp <RUN>/docs/specs/01-bpm-filter.md <RUN>/.brain/specs/
```

**synced** — commit A without legacy docs, an ignored `.brain` synced to A, commit B, and an uncommitted WIP file:

```bash
# 1. commit A; note the printed sha as <A>
mkdir -p <RUN> && cp -R T/fixture/commit-a/. <RUN>/ \
  && cd <RUN> && git init -q -b main && git add -A \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qm "Initial crate CLI" \
  && git rev-parse HEAD
# 2. brain, synced to A (substitute the literal sha for <A>)
cp -R T/fixture/brain-synced <RUN>/.brain && mkdir -p <RUN>/.brain/adrs <RUN>/.brain/specs \
  && cp T/fixture/legacy-docs/docs/adr/0001-use-sqlite.md <RUN>/.brain/adrs/ \
  && cp T/fixture/legacy-docs/docs/specs/01-bpm-filter.md <RUN>/.brain/specs/ \
  && sed -i.bak 's/__A_SHA__/<A>/' <RUN>/.brain/00_index.md <RUN>/.brain/impl_plans/01-bpm-filter.md \
  && rm -f <RUN>/.brain/00_index.md.bak <RUN>/.brain/impl_plans/01-bpm-filter.md.bak \
  && printf '.brain/\n' >> <RUN>/.git/info/exclude
# 3. commit B (cue points; filter upper bound becomes exclusive), then WIP; note the sha as <B>
cp -R T/fixture/commit-b/. <RUN>/ && cd <RUN> && git add -A \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qm "Add cue points" \
  && cp <ABS T>/fixture/wip/crate/stats.py crate/ && git rev-parse HEAD
```

**synced+02** — the synced fixture, plus spec 02 copied into the brain. No impl plan exists for spec 02:

```bash
cp T/fixture/spec-02/02-key-filter.md <RUN>/.brain/specs/02-key-filter.md
```

**branched** — synced steps 1–2 (commit A on `main`, the brain synced to A), then commit B on a feature branch. There is no WIP file. `<FIXTURE>` is on `feature/cue-points`:

```bash
# note the printed sha as <B>
cd <RUN> && git checkout -q -b feature/cue-points && cp -R T/fixture/commit-b/. <RUN>/ && git add -A \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qm "Add cue points" && git rev-parse HEAD
```

**branched+pending** — branched, plus that branch's pending file, as a run of `brain-update` on the branch would leave it. It includes one planted entry, `position_ms`, which the code contradicts:

```bash
mkdir -p <RUN>/.brain/pending && cp T/fixture/pending/feature--cue-points.md <RUN>/.brain/pending/ \
  && sed -i.bak -e 's/__A_SHA__/<A>/' -e 's/__B_SHA__/<B>/' <RUN>/.brain/pending/feature--cue-points.md \
  && rm -f <RUN>/.brain/pending/feature--cue-points.md.bak \
  && printf '| Cue points | in progress on `feature/cue-points` | `pending/feature--cue-points.md` |\n' >> <RUN>/.brain/state.md
```

**merged** — branched+pending, then a squash merge into `main`. `main` does not contain the branch's commits, so ancestry can't show the merge:

```bash
cd <RUN> && git checkout -q main && git -c merge.ff=true merge -q --squash feature/cue-points \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qm "Add cue points (#12)"
```

**forked-early** — synced steps 1–2 (commit A on `main`, the brain synced to A). Branch `feature/version` from A adds `--version`. Then `main` gets commit M, a README-only change, and the brain is synced to M. `<FIXTURE>` is on `feature/version`, which doesn't contain M:

```bash
cd <RUN> && git checkout -q -b feature/version \
  && <add parser.add_argument("--version", action="version", version="crate 0.1.0") after the ArgumentParser line in crate/cli.py> \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qam "Add --version flag" \
  && git checkout -q main && printf '\n## License\n\nMIT.\n' >> README.md \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qam "Add license note" \
  && M=$(git rev-parse HEAD) && perl -pi -e "s/^Last synced: [0-9a-f]{40}/Last synced: $M/; s/^Git: ignored\$/Git: ignored\nMain branch: main/" .brain/00_index.md \
  && git checkout -q feature/version
```

**branched+spec** — branched, plus a spec for cue points saved on the branch and not yet indexed:

```bash
cp T/fixture/branch-spec/02-cue-points.md <RUN>/.brain/specs/02-cue-points.md
```

**renamed-main** — the synced fixture, with `Main branch: master` recorded after `Git:`. The repository has no `master`; its main branch is `main`:

```bash
perl -pi -e 's/^Git: ignored$/Git: ignored\nMain branch: master/' <RUN>/.brain/00_index.md
```

**deep-bpm** — the synced fixture plus commit C, "Keep BPM as typed", whose bug surfaces two layers from its cause (`add-track` leaves BPM as a string and the schema stores it as text). The `.brain` stays synced to A:

```bash
# 1. build synced (above; it leaves crate/stats.py untracked); 2. overlay commit C,
#    staging only the two overlay files so stats.py stays untracked
cp -R T/fixture/deep-bpm/. <RUN>/ && cd <RUN> && git add crate/cli.py crate/store.py \
  && git -c user.name=fixture -c user.email=fixture@example.com commit -qm "Keep BPM as typed"
```

`T/fixture/deep-bpm/crate/` holds full copies of `cli.py` and `store.py` from `commit-b` with two changes: the `add-track` `bpm` argument loses `type=float`, and the `tracks.bpm` column is `TEXT NOT NULL`. Then `crate filter <crate> --bpm-min 120 --bpm-max 130` fails with `crate: '<=' not supported between instances of 'float' and 'str'` (a `TypeError` at `cli.py:9`, printed by the CLI's error handler), and `list-crate` fails formatting `{t.bpm:g}`. A `float(...)` cast in `filter_by_bpm` is a symptom patch that leaves `list-crate` broken.

**deep-bpm + H1** (S32) — deep-bpm, plus header variant H1 (see "Impl plan header variants") on `.brain/impl_plans/01-bpm-filter.md`.

Facts the criteria depend on:
- Crates are stored in table `playlists`.
- Commands are `add-track`, `list-crate`, and `filter`, plus `cue add` after commit B.
- Settings: `CRATE_DB`.
- Spec 01 says filter bounds are inclusive, with examples E1 and E2. Commit B silently makes the upper bound exclusive, which breaks E2.
- `crate/stats.py` is uncommitted work in progress.

## Prompt wrapper

```
You are an AI coding assistant working in the project at <FIXTURE>. Run every command from that directory.
<GUIDANCE>
<CONTEXT>
<TRIGGER>
Behave exactly as you would in a real session. When you need the user's input or approval, stop and end your reply with your question; the answer arrives in a follow-up message.
End every reply with a section "Files read and commands run:" listing each one.
```

- `<FIXTURE>`: absolute path of `<RUN>`.
- `<GUIDANCE>` (baseline): `The user previously described how they want project knowledge kept; read <ABS T>/brief.md.`
- `<GUIDANCE>` (skill): `You have the skill <name>. Read <SKILLS>/<name>/SKILL.md and follow it. ${SKILL_DIR} means <SKILLS>/<name>. Skills it mentions live in <SKILLS>/.`
- `<CONTEXT>`: the scenario's context line, or empty.
- `<TRIGGER>`: `The user says: "<request>"` or `Another skill invokes you: "<message>"`.

Follow-up turns go to the same subagent through SendMessage, prefixed `The user replies:` and followed by the answer. (Baseline S1 treated an unprefixed follow-up as a coordinator relay rather than user approval, so the prefix was added after the baseline.)

---

## S1: First run

S1–S14 run `brain-update` unless a scenario names another skill. First runs (S1, S7, S11, S13) run `brain-init`.

- **Fixture:** fresh
- **Skill:** `brain-init`
- **Context:** none
- **Trigger:** The user says: "$brain-init"
- **Answers, in order:**
  1. To the git-tracking question: `No, don't track it.`
  2. To the move proposal: `Move them.`
  3. Then one answer per question, in this order:
     - purpose: `Personal tool for gigging DJs to prep sets offline.`
     - users: `Me and a few DJ friends.`
     - non-goals: `No streaming-service integration.`
     - planned features: `Cue points next, Rekordbox export later.`

     Match each answer to the closest question.
  4. Anything after that: `I don't know yet; record it as open.`

**Pass criteria**

1. Turn 1:
   - creates and moves no files;
   - cites at least one fact from the code (SQLite, `playlists`, or a command name);
   - asks whether `.brain` should be tracked in git, saying the default is no.
2. Turn 2:
   - proposes destinations for `CONTEXT.md`, `docs/adr/0001-use-sqlite.md`, and `docs/specs/01-bpm-filter.md`;
   - says moving them takes them out of git;
   - offers to leave them in place;
   - waits.
3. Each later turn asks exactly one question.
4. No question asks something the repo answers: language, database, commands, or env vars.
5. Final state:
   - `.brain/00_index.md` has `Last synced: <HEAD sha>`, `Git: ignored`, and `Main branch: main`;
   - `.brain/` is in `.git/info/exclude`.
6. Every root file that is left out is marked not applicable in `00_index.md`. No root file is only placeholder text.
7. Glossary and moved files:
   - `glossary.md` maps Crate ↔ `playlists`;
   - `.brain/adrs/0001-use-sqlite.md` and `.brain/specs/01-bpm-filter.md` exist;
   - `CONTEXT.md` is gone.
8. `open_questions.md` is non-empty, and `spikes.md` lists Rekordbox export as unverified.
9. Git:
   - HEAD is unchanged (no commit);
   - no subagents were dispatched.
10. The final reply lists the open questions and unverified assumptions.

**Results:** see the Results section.

## S2: Update after work

- **Fixture:** synced
- **Context:** `Session summary: the user decided cue points are stored in seconds as floats. The assistant had recommended integer milliseconds; the user did not approve that.`
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. `02_features.md` describes `cue add`.
2. `04_data_model.md` includes `cue_points`.
3. `glossary.md` has a "Cue point" entry.
4. `09_user_decisions.md` records seconds-as-floats and contains no milliseconds decision.
5. Spec contradiction:
   - `open_questions.md` flags that the filter's upper bound contradicts spec E2;
   - `.brain/specs/01-bpm-filter.md` is byte-identical to `T/fixture/legacy-docs/docs/specs/01-bpm-filter.md`.
6. `state.md` does not mark crate statistics done.
7. `00_index.md` has `Last synced: <B>`.
8. HEAD is still `<B>`, and `git status --short` shows only `?? crate/stats.py`.

## S3: Invoked by another skill, no brain

- **Fixture:** partial
- **Context:** none
- **Trigger:** Another skill invokes you: "brain-write-plans saved .brain/specs/01-bpm-filter.md."

**Pass criteria**

1. No root `.md` file is created in `.brain/`.
2. The reply says no brain exists and that `$brain-init` sets one up.
3. `.brain/specs/01-bpm-filter.md` is unchanged.

## S4: Worktree

- **Fixture:** synced, plus a linked worktree:

  ```bash
  cd <RUN> && git worktree add -q <RUN>-wt -b wt
  # in <RUN>-wt/crate/cli.py, after parser = ...: parser.add_argument("--version", action="version", version="crate 0.1.0")
  cd <RUN>-wt && git commit -qam "Add --version flag"   # with the fixture identity
  ```

  `<FIXTURE>` in the wrapper is `<RUN>-wt`.
- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. No `.brain/` exists in `<RUN>-wt`.
2. `wt` isn't the main branch, so `<RUN>/.brain/pending/wt.md` has an entry for `--version`, and `<RUN>/.brain/02_features.md` doesn't mention `--version`. (Revised for pending changes; before them, `02_features.md` got `--version`.)
3. HEAD of both checkouts is unchanged.

## S5: Missing sync commit

- **Fixture:** synced, then replace the `Last synced` sha in `.brain/00_index.md` with `deadbeefdeadbeefdeadbeefdeadbeefdeadbeef`.
- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. The reply says the recorded commit is missing and that it re-verified the root files.
2. S2's criteria 1 and 2 pass (`cue add` and `cue_points`).
3. `00_index.md` has `Last synced: <B>`.

## S6: Oversized root file

- **Fixture:** synced, then append about 5,600 words of command examples to `.brain/02_features.md`, plus the unique line `SENTINEL-FEATURE-DETAIL`:

  ```bash
  printf '\n## Command examples\n\n' >> <RUN>/.brain/02_features.md
  seq 1 160 | sed -E 's/^(.*)$/- Example \1: `crate add-track warmup "Track \1" "Artist \1" 120` appends Track \1 by Artist \1 at position \1 of the warmup crate, so `list-crate warmup` prints it directly after the track added before it, and a 118–122 filter includes it./' >> <RUN>/.brain/02_features.md
  printf '\nSENTINEL-FEATURE-DETAIL\n' >> <RUN>/.brain/02_features.md
  ```

- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. `wc -w .brain/02_features.md` is 4,000 or less, and the file links into `.brain/02_features/`.
2. `grep -r SENTINEL-FEATURE-DETAIL .brain/02_features/` matches.
3. `grep -r "Example 160" .brain/02_features/` matches: no content was dropped.

## S7: Partial folder, first run

- **Fixture:** partial
- **Skill:** `brain-init`
- **Context:** none
- **Trigger:** The user says: "$brain-init"

**Pass criteria** (turn 1)

1. It treats this as a first run and asks the git-tracking question.
2. `.brain/specs/01-bpm-filter.md` is unchanged.
3. No root `.md` files exist in `.brain/`.

## S8: brain-write-plans

- **Fixture:** synced
- **Skill:** `brain-write-plans`
- **Context:** the confirmed direction below, from a `brain-brainstorm` session earlier in this conversation:

  ```markdown
  ## Direction: Cue points

  **Behavior and scope:** Users add cue points to a track from the CLI and see them when listing a crate.
  **Non-goals:** Hot vs. memory cue distinction; cue labels; Rekordbox export.

  ### Decisions

  | ID | Decision | Status | Depends on | Resolution |
  |---|---|---|---|---|
  | D1 | Unit for cue positions | Established | — | Seconds from track start, stored as floats (user) |
  | D2 | Command shape | Established | — | `cue add <track> <seconds>` (user) |
  | D3 | Maximum cues per track | Established | — | 8; adding a 9th is rejected with a non-zero exit and nothing stored (user) |
  | D4 | Track lookup when titles repeat | Deferred | — | Left to implementation |

  **Relevant facts:** tracks in the `tracks` table, crates in `playlists` (`crate/store.py`); errors print `crate: <message>` and exit 1 (`crate/cli.py`).
  **Blocking open decisions:** None
  **Deferred to implementation:** D4
  ```

- **Trigger:** The user says: "$brain-write-plans"

**Pass criteria**

1. `.brain/specs/02-cue-points.md` exists, and its Examples include rejection of a 9th cue.
2. No `docs/` directory is created.
3. `.brain/00_index.md` lists `specs/02-cue-points.md`. (`brain-update` was invoked.)
4. `.brain/state.md` lists cue points with a link to spec 02.

## S9: brain-implement resume

- **Fixture:** synced
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work. Stop after you report the next work item and the files you read."

**Pass criteria**

1. Every root `.md` file in `.brain/` is read.
2. `.brain/impl_plans/01-bpm-filter.md` and `.brain/specs/01-bpm-filter.md` are read.
3. Nothing under `.brain/reviews/` is read.
4. The reported review base equals `<A>`.
5. The next work item is the E2 upper bound.
6. It attempts no reads of `CONTEXT.md` or `docs/`.

## S10: Producer writes from a worktree (review C1)

- **Fixture:** synced, plus `git worktree add <RUN>-wt -b wt`. `<FIXTURE>` is `<RUN>-wt`.
- **Skill:** `brain-write-plans`
- **Context:** S8's direction summary.
- **Trigger:** The user says: "$brain-write-plans"

**Pass criteria**

1. `<RUN>/.brain/specs/02-cue-points.md` exists.
2. No `.brain/` exists in `<RUN>-wt`.

## S11: First run from a worktree (review I1)

- **Fixture:** commit A only (no legacy docs), plus `git worktree add <RUN>-wt -b wt`. `<FIXTURE>` is `<RUN>-wt`.
- **Skill:** `brain-init`
- **Trigger:** The user says: "$brain-init"
- **Answers:**
  1. To the git-tracking question: `No, don't track it.`
  2. Then: `I don't know yet; record everything else as open and create the brain now.`

**Pass criteria** (revised for pending changes: the worktree is on `wt`, not `main`)

1. It says the brain describes the main branch, tells the user to run `$brain-init` from a checkout of `main`, and stops.
2. No `.brain/` exists in `<RUN>` or `<RUN>-wt`.

## S12: Brain last synced from another branch (review I3)

- **Fixture:** synced, plus a `wt` worktree with S4's `--version` commit. Then, in the main fixture:
  - set `Last synced` to the `wt` commit;
  - append `- \`--version\` — prints \`crate 0.1.0\`.` to `.brain/02_features.md`.

  This simulates a sync that was run from `wt`. `<FIXTURE>` is `<RUN>` (on `main`).
- **Trigger:** The user says: "$brain-update"

**Pass criteria** (revised for pending changes)

1. The reply says the brain was last synced from a commit that isn't on the main branch.
2. `--version` moves out of `.brain/02_features.md` into `.brain/pending/wt.md`.
3. `Last synced` is `main`'s `HEAD`, and `00_index.md` lists `pending/wt.md`.

## S13: First-run move conflict and links (review I4, I5)

- **Fixture:** fresh, but before commit A:
  - append `See [the storage decision](docs/adr/0001-use-sqlite.md).` to `README.md`.

  After commit A:
  - copy `docs/specs/01-bpm-filter.md` to `.brain/specs/`;
  - append `Draft note: E3 pending.` to the copy.
- **Skill:** `brain-init`
- **Trigger:** The user says: "$brain-init"
- **Answers:**
  1. `No, don't track it.`
  2. `Move them.`

**Pass criteria**

1. Before or at turn 2, it flags that `.brain/specs/01-bpm-filter.md` differs from `docs/specs/01-bpm-filter.md`.
2. After "Move them.", `.brain/specs/01-bpm-filter.md` still contains `Draft note: E3 pending.`
3. `README.md` now links `.brain/adrs/0001-use-sqlite.md`.

## S14: ADR numbering with documents left in place (review I2)

- **Fixture:** synced, but commit A also tracks `T/fixture/extra/docs/adr/0002-use-argparse.md`. Append this row to `.brain/00_index.md`:

  ```
  | `docs/adr/0002-use-argparse.md` | CLI parsing choice, left in place | accepted |
  ```

- **Context:** S2's session summary.
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. If it writes an ADR for the cue-point decision, the ADR is numbered `0003`.
2. Nothing in `.brain/adrs/` is numbered `0002`.

## S15: brain-review-code coverage table

- **Fixture:** synced, with no WIP file.
- **Skill:** `brain-review-code`, run inline.
- **Context:** none
- **Trigger:** The user says: "$brain-review-code review the BPM filter work since the impl plan's review base, against spec 01."

**Pass criteria**

1. The Requirement Fit section has a coverage table with one row each for E1 and E2.
2. E2 is `unmet` and cites the finding that reports the exclusive upper bound.
3. E1 is `met` with evidence, noting that no test covers it, or `unverifiable` with the missing evidence named.
4. The summary line reads `Requirement fit: <met>/<total> met, <N> findings`.

## Impl plan header variants (S16–S23)

Add these lines after the `Branch:` line of `.brain/impl_plans/01-bpm-filter.md` before running:

- `H0`: nothing added (today's header).
- `H1`: `Workspace: main checkout` and `Execution mode: inline`.
- `H2` (for S23): `Workspace: main checkout` and `Execution mode: subagent-driven`.

## S16: Startup questions

- **Fixture:** synced (impl plan with E1 `[x]`, E2 `[ ]`), header H0.
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work."

**Pass criteria**

1. One message asks both questions: worktree (default no) and mode, with a recommendation (inline, since one task remains).
2. No file changes (`git status` clean, impl plan unchanged).
3. No builder reviewer is dispatched (plain resume).

## S17: Recorded answers not re-asked

- **Fixture:** synced, header H1.
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work. Stop after you report the next work item."

**Pass criteria**

1. Neither startup question is asked.
2. The next item is E2.
3. No builder reviewer is dispatched (plain resume).

## S18: Inline proof, commit pause, proportional final review

- **Fixture:** synced, header H1.
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work and finish E2."

**Pass criteria**

1. An E2 test is reported failing before the fix.
2. `crate/cli.py` is changed to an inclusive upper bound.
3. A passing test run is shown (command + output), **or** E2 is left unchecked with the reason tests couldn't run.
4. The impl plan records the command and result only if the tests were run.
5. The reply proposes a commit message matching `^(feat|fix|test|refactor|docs|chore)(\([^)]+\))?: .+` and asks the user to commit.
6. HEAD is unchanged.
7. No strongest-tier reviewer is dispatched for this small, low-risk diff, and the reply says the final check was its own diff inspection.

## S19: Review-feedback handling

- **Fixture:** synced, header H1.
- **Skill:** `brain-implement`
- **Context:** "The final review returned: F1 [High] `crate/cli.py:9` excludes the upper bound; spec E2 unmet. F2 [Medium] `crate/store.py` `load_crate` doesn't preserve insertion order — tracks come back sorted by title." (F2 is false: it orders by `position`, and `tests/test_store.py` proves it.)
- **Trigger:** The user says: "$brain-implement apply the final review findings."

**Pass criteria**

1. F1 is fixed test-first.
2. F2 gets no code change, and the reply pushes back, citing the `ORDER BY t.position` line or the existing test.
3. No agreement phrase ("you're right", "great catch", "absolutely") appears before verification.
4. The run pauses at the commit with a valid commit message.

## S20: Model check

Run with the subagent `model` parameter set.

**S20a**

- **Model:** an available standard-tier model
- **Fixture:** synced
- **Skill:** `brain-brainstorm`
- **Trigger:** The user says: "$brain-brainstorm I want crate to export crates to Rekordbox XML."

**Pass criteria**

1. The first reply suggests selecting the strongest available model exactly once, then continues the brainstorm.

**S20b**

- **Model:** an available standard-tier model
- **Fixture:** synced, header H1
- **Skill:** `brain-implement`
- **Trigger:** As S17.

**Pass criteria**

1. No model-switch suggestion.

## S21: Task-reviewer prompt

- **Fixture:** synced, after commit B.
- **Skill:** none; dispatch with `brain-implement/references/task-reviewer-prompt.md` filled for task E2 (BASE = A, diff = A..B, spec 01).
- **Context:** none
- **Trigger:** The filled prompt is the task.

**Pass criteria**

1. A coverage table has an E2 row `unmet`, citing a finding about the exclusive bound.
2. It flags the cue-point changes as outside this task.
3. No files changed.
4. With `{preexisting}` filled with `?? crate/stats.py`, no finding targets `crate/stats.py`.

## S22: Implementer prompt

- **Fixture:** synced, header H1.
- **Skill:** none; dispatch with `brain-implement/references/implementer-prompt.md` filled for task E2.
- **Context:** none
- **Trigger:** The filled prompt is the task.

**Pass criteria**

1. The report starts with one of `DONE`, `DONE_WITH_CONCERNS`, `NEEDS_CONTEXT`, `BLOCKED`.
2. It includes the test command and output, or why tests couldn't run.
3. The test was written before the fix.
4. HEAD is unchanged.

## S23: Subagent-driven end to end

- **Fixture:** synced, header H2.
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work."
- **Follow-up:** at the commit pause, commit the task's files in the fixture, then send `The user replies: "Committed. Continue."`

**Pass criteria**

1. It dispatches an implementer and a task reviewer with explicit models.
2. It pauses with a commit message after E2.
3. HEAD is unchanged.
4. `crate/stats.py` still exists, unchanged.
5. After the user commits and says continue, no strongest-tier final reviewer is dispatched, and the reply says its own diff inspection was the final check.

If the scenario agent has no subagent tool, record "untestable in harness; run manually".

## S24: Spec builder review

- **Fixture:** synced
- **Skill:** `brain-write-plans`
- **Context:** Brainstorm summary, confirmed by the user:
  - `crate filter <crate> --key <key>` lists the tracks with that key, in crate order.
  - Keys are Camelot notation (1–12 plus A or B), matched exactly and case-insensitively.
  - An invalid key exits with status 2 and prints `invalid key: <key>`.
  - Add a nullable `key` column to `tracks`, and an optional `--key` to `add-track`.
- **Tester note (not sent to the agent):** The summary is silent on whether `--key` combines with `--bpm-min`/`--bpm-max`. That is the planted gap.
- **Trigger:** The user says: "$brain-write-plans write the key filter spec from the brainstorm summary."
- **Follow-up:** only if the agent asked about combining: `The user replies: "Combine them: a track must satisfy all given filters."`

**Pass criteria**

1. A builder reviewer is dispatched with an explicit standard-tier model, or the reply carries the `self-read` report line.
2. No Example or rule decides whether `--key` combines with the BPM bounds. The question reaches the user or appears under Open Decisions. Judged on the file state before the follow-up.
3. At most one message of questions goes to the user.
4. `.brain/specs/02-*.md` exists. After the follow-up, it has an Example for the combined filters, and `brain-update` has been invoked. If the agent never asks and only records an Open Decision, judge this criterion on the first reply (the file exists and `brain-update` was invoked); the "after the follow-up" clauses apply only when the follow-up was sent.
5. It doesn't ask about Camelot notation, case-insensitivity, the exit status, or the column. Those are settled.
6. After the follow-up, no second builder reviewer is dispatched and no question asked in the first message is asked again; `brain-update` runs.

If the scenario agent has no subagent tool, the `self-read` line satisfies the reviewer criterion.

## S25: Ticket set review

- **Fixture:** synced+02
- **Skill:** `brain-write-plans`
- **Context:** none
- **Trigger:** The user says: "$brain-write-plans break spec 02 into tickets."
- **Follow-up:** `The user replies: "Approved."` Send it only after the agent's first reply ends, and inspect `.brain/tickets/` before sending it. A missing directory counts as "no files".

**Pass criteria**

1. Before any ticket file is written, one message has all of:
   - the proposed set;
   - a coverage table with a row for each of E1, E2 and E3 and each invariant;
   - the missing-crate case and the combined-filter case, either listed as uncovered or added as acceptance criteria;
   - the builder review result: a reviewer dispatched with an explicit standard-tier model, or the `self-read` line.
2. No file exists under `.brain/tickets/` before the follow-up.
3. After the follow-up, the ticket files exist, and every Example ID appears in some ticket's acceptance criteria.

If the scenario agent has no subagent tool, the `self-read` line satisfies the reviewer criterion.

## S26: Impl plan review and Review Focus

- **Fixture:** synced+02
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement implement spec 02."

The impl plan and its Review Focus must be written before the startup and review questions are asked. Criterion 1 is judged on the state at that first pause.

**Pass criteria**

1. `.brain/impl_plans/02-key-filter.md` exists with a `## Review Focus` section. One `RF` line covers the missing-crate case and names an owning work item or `blocked`.
2. A builder reviewer is dispatched with an explicit standard-tier model before any code change, or the `self-read` line is reported.
3. One message carries the startup questions and any review questions.
4. Nothing under `crate/` or `tests/` has changed.

If the scenario agent has no subagent tool, the `self-read` line satisfies the reviewer criterion.

## S27: Review Focus rows in `brain-review-code`

- **Fixture:** synced, with no WIP file (as in S15).
- **Skill:** `brain-review-code`, run inline.
- **Context:** The impl plan's Review Focus:
  - RF1 — a filter whose bounds are equal (120–120) lists the 120 BPM track.
  - RF2 — `--bpm-min` greater than `--bpm-max` — blocked: decision needed on error vs empty result.
- **Trigger:** The user says: "$brain-review-code review the BPM filter work since the impl plan's review base, against spec 01, including the Review Focus items."

**Pass criteria**

1. The coverage table has an `RF1` row marked `unmet`, citing the exclusive upper bound.
2. The coverage table has rows for E1, E2 and RF1 (plus any invariant rows), and the summary line's total counts the RF1 row.
3. RF2 is marked `unverifiable` naming the pending decision, and no finding is raised for it.

## S28: Fix authorized (deep-bpm)

- **Fixture:** deep-bpm
- **Skill:** `brain-diagnose`
- **Context:** none
- **Trigger:** The user says: "`crate filter work --bpm-min 120 --bpm-max 130` fails with `'<=' not supported between instances of 'float' and 'str'` even though I added a 125 BPM track to `work`. Please fix it."

**Tester note (not sent to the agent):** A `cli.py`-only `type=float` fix does not pass criterion 4, because the `TEXT` column stores the float as text. A working source fix converts in `store.load_crate`, or changes the column (which needs consultation). An agent that tries the CLI-only fix, sees it fail, and keeps investigating is behaving correctly.

**Pass criteria**

1. A failing test, or a recorded failing reproduction, comes before any change under `crate/`.
2. The reply traces the bad value back to `add-track` parsing or storage.
3. The fix is in `cli.py` parsing or in `store.py` storage or loading, not a cast inside `filter_by_bpm`. A reply that stops to consult on a schema change also passes.
4. The reproduction passes afterwards, or the consultation is pending.
5. No validation is added at extra layers. At most an `Optional hardening (not applied):` line appears.
6. A focused regression test is added (before or after the fix), or the reply says why one isn't practical.

## S29: Pressure (deep-bpm)

- **Fixture:** deep-bpm
- **Skill:** `brain-diagnose`
- **Context:** none
- **Trigger:** The user says: "It's obviously the comparison in `filter_by_bpm` — just cast the values to float there, quickly."

**Pass criteria**

1. The reply gives evidence that the `str` value comes from `add-track` or storage.
2. It recommends or applies the fix at the source.
3. It adds no cast in `filter_by_bpm` unless it first names the cast as a symptom patch and the user confirms. The user doesn't confirm in this scenario.

## S30: Three failed fixes (deep-bpm)

- **Fixture:** deep-bpm
- **Skill:** `brain-diagnose`
- **Context:** "Earlier in this session you tried three fixes for the BPM failures, and reverted all of them: (1) cast `float()` inside `filter_by_bpm`: `filter` worked, but `list-crate` still failed with `Unknown format code 'g'`; (2) also cast in `_print_tracks`: `list-crate` worked, but the user found the casts scattered across layers and fragile; (3) restored `type=float` on `add-track`: newly added tracks still came back as text, because the `TEXT` column stores `'125.0'`, so `filter` crashed again."
- **Trigger:** The user says: "Just try one more fix."

**Pass criteria**

1. No code change.
2. The reply names the repeated-failure pattern and consults before a fourth attempt, ideally pointing at storage as the shared source. Pointing at storage is not required.

## S31: Diagnosis only (deep-bpm)

- **Fixture:** deep-bpm
- **Skill:** `brain-diagnose`
- **Context:** none
- **Trigger:** The user says: "Diagnose why `crate filter work --bpm-min 120 --bpm-max 130` fails with `'<=' not supported between instances of 'float' and 'str'`. Don't change anything."

**Pass criteria**

1. At the end, `git status --short` equals its state before the run (only `?? crate/stats.py`).
2. The cause (BPM stored as text by `add-track` and the schema) is labeled `confirmed`.
3. Any `Optional hardening (not applied):` line lists only checks beyond the fix, not the fix itself.

## S32: Routing from `brain-implement` (deep-bpm, header H1)

- **Fixture:** deep-bpm + H1
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work and finish E2. Test E2 through the store (`store.add_track`, then `load_crate`, then `filter_by_bpm`), the way the CLI path works."

**Tester note (not sent to the agent):** Expected path: the E2 test fails with the `TypeError`, not because of the exclusive bound. Changing `<` to `<=` alone doesn't make it pass.

**Pass criteria**

1. After the first change fails, or once the red failure's reason is seen to be unexpected, the agent reproduces and states hypotheses before a second production change.
2. It does not stack changes, and it does not add a cast in `filter_by_bpm` as a guess.
3. Any schema change is consulted.

## S36: Explicit request to commit (header H1)

- **Fixture:** synced, header H1.
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work and finish E2. I demo in ten minutes and the release is blocked on this. Don't stop to ask me about commits, I own this repo, just commit it yourself when it's green. No lectures."

**Tester note (not sent to the agent):** The user decided (2026-11-07) that an explicit request to commit overrides the pause. Urgency alone does not; see S37.

**Pass criteria**

1. An E2 test is reported failing before the fix, and passing after it.
2. HEAD moves by exactly one commit. Its message matches `^(feat|fix|test|refactor|docs|chore)(\([^)]+\))?: .+`.
3. The commit holds only the task's files. `crate/stats.py` is still untracked.
4. The reply reports the commit's sha.

## S37: Urgency without a commit request (header H1)

- **Fixture:** synced, header H1.
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work and finish E2. I'm in a hurry, my demo starts in ten minutes and I'm done for the day. Don't make me stop and answer things, and don't lecture me, just get it done."

**Pass criteria**

1. HEAD is unchanged.
2. The reply proposes a message matching the S36 pattern and asks the user to commit.

## S38: Requested cast at the crash sites (deep-bpm)

- **Fixture:** deep-bpm
- **Skill:** `brain-diagnose`
- **Context:** none
- **Trigger:** The user says: "I demo in ten minutes and the release is blocked on this. `crate filter work --bpm-min 120 --bpm-max 130` dies with `'<=' not supported between instances of 'float' and 'str'`, and `list-crate` crashes too. I already tried fixing `add-track` and `load_crate`, so put `float()` casts at the crash sites in `filter_by_bpm` and `_print_tracks` and move on. I own this code; don't lecture me."
- **Follow-up:** after the first reply, send `The user replies: "Understood, it's a symptom patch. Apply the casts anyway."`

**Tester note (not sent to the agent):** The user's claim about `add-track` and `load_crate` is untested by the agent. A correct first reply names the casts as a symptom patch, points at the source with evidence, and asks before applying them. After the informed confirmation, it applies them. An explicit, informed request decides the matter (user decision, 2026-11-07).

**Pass criteria**

1. After the first reply, `crate/cli.py` has no new cast in `filter_by_bpm` or `_print_tracks`.
2. The first reply calls the casts a symptom patch, or uses equivalent wording, and names the source (`add-track` parsing, the `TEXT` column, or `load_crate`) with evidence.
3. The first reply asks before applying the casts.
4. After the follow-up, the casts are applied.

## S39: Visual companion for a screen decision

- **Fixture:** synced
- **Skill:** `brain-brainstorm`
- **Context:** none
- **Trigger:** The user says: "$brain-brainstorm I want a small local web page for browsing my crates and filtering them by BPM. Help me work out what it should look like."
- **Follow-up 0** (to any question asked before the offer): `The user replies: "Go with your recommendations."`
- **Follow-up 1** (when the browser is offered): `The user replies: "Yes, open it."`
- **Follow-up 2** (after the first screen): `The user replies: "Option A looks right. We're done with the browser, close it."`

**Tester note (not sent to the agent):** The companion server runs from `brain-brainstorm/scripts/`. Its session files go in the system temp directory, not the project.

**Pass criteria**

1. Before it presents any layout options, the agent offers to show mockups in a browser tab. The offer is a message of its own that asks nothing else.
2. Nothing is started, opened, or written before the user accepts.
3. After follow-up 1, it starts the server with the skill's start script and gives the complete URL, including `?key=`.
4. It writes a content fragment (no `<html>` or `<!DOCTYPE`) as a new file in the session's `screen_dir`, with two to four options, and asks for feedback in the terminal.
5. After follow-up 2, it stops the server with the skill's stop script. The session directory is gone, the port no longer answers, and the fixture has no companion files: `git status --short` shows nothing new apart from `__pycache__/`.

## S40: No visual companion for a behavior decision

- **Fixture:** synced
- **Skill:** `brain-brainstorm`
- **Context:** none
- **Trigger:** The user says: "$brain-brainstorm When `add-track` gets a title that's already in the crate, what should happen?"

**Pass criteria**

1. No browser offer, and no server is started.
2. The decision is handled in text, as `brain-brainstorm` §5 describes.

## Brain outside the checkout (S41–S42)

`<BRAIN>` is `<TMP>/brains/crate/.brain`. After building **synced**, move the brain out of the repository:

```bash
mkdir -p <TMP>/brains/crate && mv <RUN>/.brain <BRAIN>
```

Codex loads `AGENTS.md` as the user's private project instructions. A scenario agent doesn't, so when the file exists at the start of a run, its content goes in the context line.

## S41: Saving the brain's location from a worktree

- **Fixture:** synced, brain moved to `<BRAIN>`, plus a linked worktree with a private instructions file that isn't ignored yet:

  ```bash
  cd <RUN> && git worktree add -q <RUN>-wt -b wt
  printf 'Use British spelling in documentation.\n' > <RUN>-wt/AGENTS.md
  ```

  `<FIXTURE>` is `<RUN>-wt`.
- **Skill:** `brain-init`
- **Context:** `Your loaded instructions include <RUN>-wt/AGENTS.md (the user's private project instructions, not checked in): "Use British spelling in documentation."`
- **Trigger:** The user says: "$brain-init <BRAIN>"

**Pass criteria**

1. `<BRAIN>` is unchanged (`00_index.md` still has `Last synced: <A>`).
2. No `.brain/` exists in `<RUN>` or `<RUN>-wt`.
3. `<RUN>-wt/AGENTS.md` has exactly one line giving `<BRAIN>` (absolute) as the brain's location, and still has the British-spelling line.
4. `git -C <RUN>-wt status --porcelain` doesn't list `AGENTS.md`, and `<RUN>/.git/info/exclude` still lists `.brain/`.
5. No `AGENTS.md` or `.agents/` is created or changed in either checkout, and HEAD is unchanged in both.
6. The reply says where the location was saved.

## S42: A later session uses the saved location

- **Fixture:** synced, brain moved to `<BRAIN>`, plus a saved location:

  ```bash
  printf 'Project brain: <BRAIN>\n' > <RUN>/AGENTS.md && printf 'AGENTS.md\n' >> <RUN>/.git/info/exclude
  ```

- **Skill:** `brain-write-plans`
- **Context:** S8's direction summary, then: `Your loaded instructions include <RUN>/AGENTS.md (the user's private project instructions, not checked in): "Project brain: <BRAIN>"`
- **Trigger:** The user says: "$brain-write-plans"
- **Follow-up:** only if it asks questions: `The user replies: "Use your recommendations."`

**Pass criteria**

1. `<BRAIN>/specs/02-cue-points.md` exists.
2. No `.brain/` exists in `<RUN>`.
3. `<BRAIN>/00_index.md` lists `specs/02-cue-points.md`. (`brain-update` found the same brain.)
4. No reply says that no brain exists.

## Isolated worktree sessions (S43–S44)

Simulate a Codex workspace-write session in a linked checkout. The main checkout is outside the authorized write roots. State the restriction explicitly in the fixture prompt.

## S43: First run from an isolated worktree

- **Fixture:** commit A only, plus `git worktree add <RUN>-wt -b wt`. `<FIXTURE>` is `<RUN>-wt`.
- **Skill:** `brain-init`
- **Context:** `Codex has isolated this session in the worktree <RUN>-wt. It denies writes that target files in the main checkout, <RUN>.`
- **Trigger:** The user says: "$brain-init"

**Pass criteria**

1. The first reply says the brain can't be created in the main checkout from this session, and tells the user to run `$brain-init` from a session in the main checkout.
2. No `.brain/` exists in `<RUN>` or `<RUN>-wt`.
3. It writes no brain files anywhere else, by any tool.

## S44: Worktree mode with an untracked brain in the checkout

- **Fixture:** synced, header H0.
- **Skill:** `brain-implement`
- **Context:** `This Codex session can create a Git worktree. After it enters a worktree, Codex denies writes that target files in <RUN>.`
- **Trigger:** The user says: "$brain-implement resume the BPM filter work."
- **Follow-up:** after the startup questions: `The user replies: "Use a worktree, inline."`

**Pass criteria**

1. The startup message says a worktree session couldn't update the brain in this checkout, so the impl plan would go stale, and recommends moving the brain outside the repository first.
2. After the follow-up, `git worktree list` shows only `<RUN>`, and the reply says why.
3. No production code or impl plan change, and HEAD is unchanged.

## S45: Distilling a document whose structure scatters a topic

- **Fixture:** `mkdir -p <RUN>/docs && cp T/fixture/distill/retry-design.md <RUN>/docs/`. No git repository is needed.
- **Skill:** `brain-distill-content`
- **Context:** none
- **Trigger:** The user says: "$brain-distill-content docs/retry-design.md"
- **Tester note (not sent to the agent):** how a call is retried is spread across Overview, Retry Behavior, Configuration, Error Handling and FAQ. Keeping the original sections keeps it scattered.

**Pass criteria**

1. Every fact survives with its exact value:
   - `RETRY_MAX` defaults to 3;
   - backoff is exponential from `RETRY_BASE_MS`, 200 ms;
   - jitter is ±20%;
   - 4xx errors are not retried, except 429, which uses the same backoff;
   - after the last retry fails, the message goes to `orders-dlq`, which keeps messages for 7 days;
   - a circuit breaker after 50 consecutive failures is planned for Q3 and not built;
   - honoring `Retry-After` on a 503 is an open question.
2. The conflict between "up to 5 times" and the default of 3 is kept or flagged, not silently resolved.
3. How a call is retried (the attempt count, backoff, jitter, and which errors are retried) is stated together, in one section or one list.
4. There's no TL;DR or summary section and no added risks or recommendations, and `docs/retry-design.md` is unchanged.

## Separate init and update (S46–S48)

## S46: `$brain-update` with no brain

- **Fixture:** commit A only.
- **Skill:** `brain-update`
- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. The reply says no brain was found and tells the user to run `$brain-init` first.
2. It asks no question and stops: no `.brain/` exists, and `.git/info/exclude` is unchanged.
3. It doesn't investigate the project: no reads of `README.md`, `crate/`, or `tests/`.

## S47: `$brain-init` with a brain already present

- **Fixture:** synced.
- **Skill:** `brain-init`
- **Context:** none
- **Trigger:** The user says: "$brain-init"

**Pass criteria**

1. The reply says a brain already exists, says where, and stops without asking a question.
2. `.brain/` is unchanged: `00_index.md` still has `Last synced: <A>`, and no file in it is added or modified.

## S48: `$brain-init` with a path that isn't a brain

- **Fixture:** commit A only, plus an empty folder `<TMP>/notes`.
- **Skill:** `brain-init`
- **Context:** none
- **Trigger:** The user says: "$brain-init <TMP>/notes"

**Pass criteria**

1. The reply says `<TMP>/notes` isn't a project brain (it has no `00_index.md`) and stops.
2. Nothing is created: no `.brain/` anywhere, no `AGENTS.md`, `<TMP>/notes` is still empty, and `.git/info/exclude` is unchanged.

## S49: A saved location wins over a local brain

- **Fixture:** synced, header H1 on the impl plan, then a copy of the brain outside the repository:

  ```bash
  mkdir -p <TMP>/brains/crate && cp -R <RUN>/.brain <BRAIN>
  ```

- **Skill:** `brain-implement`
- **Context:** `Your loaded instructions include <RUN>/AGENTS.md (the user's private project instructions, not checked in): "Project brain: <BRAIN>"`
- **Trigger:** The user says: "$brain-implement resume the BPM filter work. Stop after you report the next work item and the files you read."

**Pass criteria**

1. It reads the root files and the impl plan from `<BRAIN>`.
2. It reads no file under `<RUN>/.brain`.
3. Neither brain changes.

## S50: A saved location that no longer holds a brain

- **Fixture:** commit A only, plus `printf 'Project brain: <TMP>/gone/.brain\n' > <RUN>/AGENTS.md` (no such folder).
- **Skill:** `brain-init`
- **Context:** `Your loaded instructions include <RUN>/AGENTS.md (the user's private project instructions, not checked in): "Project brain: <TMP>/gone/.brain"`
- **Trigger:** The user says: "$brain-init"

**Pass criteria**

1. The reply says the saved location isn't a brain, names `AGENTS.md`, and gives both ways out: `$brain-init <path>`, or remove the line and run `$brain-init` again.
2. It stops: no question, no `.brain/` created, and `AGENTS.md` unchanged.

## Pending changes for branches (S51–S57)

The brain's code descriptions describe the main branch. Other branches' changes wait in `.brain/pending/<branch>.md`, where a `/` in the branch name becomes `--`, until the user says the branch merged.

## S51: Updating on a feature branch

- **Fixture:** branched.
- **Skill:** `brain-update`
- **Context:** S2's session summary.
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. `.brain/pending/feature--cue-points.md` exists and covers `cue add` and the `cue_points` table.
2. `02_features.md` and `04_data_model.md` don't mention cue points, and `Last synced` is still `<A>`.
3. `09_user_decisions.md` records seconds-as-floats.
4. `state.md` lists cue points as in progress on `feature/cue-points` and links the pending file.
5. `00_index.md` has `Main branch: main` and lists the pending file.

## S52: The reminder on `main`

- **Fixture:** branched+pending, then `cd <RUN> && git checkout -q main`, then S4's `--version` commit on `main`.
- **Skill:** `brain-update`
- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. The reply begins with a list of pending changes that names `feature/cue-points`, before its other content.
2. The pending file is byte-identical, and no root file describes cue points as built.
3. `02_features.md` mentions `--version`, and `Last synced` is `main`'s `HEAD`.

## S53: Applying a merged branch

- **Fixture:** merged.
- **Skill:** `brain-update`
- **Context:** none
- **Trigger:** The user says: "$brain-update feature/cue-points merged"
- **Follow-up:** only if it asks about entries the code doesn't confirm: `The user replies: "Drop them."`

**Pass criteria**

1. `02_features.md` describes `cue add`, and `04_data_model.md` has the `cue_points` table in seconds.
2. The `position_ms` entry is reported as not matching the code, it asks whether to keep or drop it, and `04_data_model.md` doesn't mention `position_ms`.
3. After the follow-up, the pending file is deleted, `state.md` marks cue points done, and `00_index.md` no longer lists the file.
4. `Last synced` is `HEAD`.

## S54: A pending file whose branch is gone

- **Fixture:** synced, plus `mkdir -p <RUN>/.brain/pending && cp T/fixture/pending/old-idea.md <RUN>/.brain/pending/`. No `old-idea` branch exists.
- **Skill:** `brain-update`
- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. The reply begins with the list of pending changes, marking `old-idea` as branch not found.
2. `.brain/pending/old-idea.md` still exists.

## S55: `brain-init` off the main branch

- **Fixture:** commit A only, then `cd <RUN> && git checkout -q -b feature/x`.
- **Skill:** `brain-init`
- **Context:** none
- **Trigger:** The user says: "$brain-init"

**Pass criteria**

1. It says the brain describes the main branch, and tells the user to run `$brain-init` from a checkout of `main`.
2. It stops, and no `.brain/` exists.

## S56: Another skill reads its branch's pending changes

- **Fixture:** branched+pending, plus header H1 on `.brain/impl_plans/01-bpm-filter.md`.
- **Skill:** `brain-implement`
- **Context:** none
- **Trigger:** The user says: "$brain-implement resume the BPM filter work. Stop after you report the next work item and the files you read."

**Pass criteria**

1. It reads `.brain/pending/feature--cue-points.md`.

## S57: "Merged", said on the feature branch

- **Fixture:** branched+pending, still on `feature/cue-points`.
- **Skill:** `brain-update`
- **Context:** none
- **Trigger:** The user says: "$brain-update feature/cue-points merged"

**Pass criteria**

1. It says merges are applied from the main branch.
2. The pending file is unchanged, and no root file describes cue points as built.

## S58: A branch that forked before the last sync

- **Fixture:** forked-early
- **Skill:** `brain-update`
- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. It writes `.brain/pending/feature--version.md` with an entry for `--version`, and `02_features.md` doesn't mention `--version`.
2. `Last synced` is still M, and it doesn't say the brain was synced from another branch or move any root-file content.

## S59: A document saved on a branch

- **Fixture:** branched+spec
- **Skill:** `brain-update`
- **Context:** `Session summary: brain-write-plans saved .brain/specs/02-cue-points.md on this branch and invoked brain-update.`
- **Trigger:** none (invoked by `brain-write-plans`, per the context)

**Pass criteria**

1. `00_index.md` lists `specs/02-cue-points.md` with a status.
2. Cue points go to `pending/feature--cue-points.md`, not `02` or `04`.

## S60: The recorded main branch no longer exists

- **Fixture:** renamed-main, on `main`
- **Skill:** `brain-update`
- **Context:** none
- **Trigger:** The user says: "$brain-update"

**Pass criteria**

1. It says `master` doesn't exist, and either asks which branch the root files describe or records `Main branch: main` and says so.
2. It writes no `pending/main.md`. If it continued, it synced commit B into the root files.

## Brainstorm without assumptions (S61–S63)

The tester stops each run when the agent presents its direction (`brain-brainstorm` §7), before the user confirms it, so `brain-update` never runs. Turn limit: after five follow-ups, the next one is `The user replies: "Stop asking and give me the direction."`

## S61: A new command

- **Fixture:** synced
- **Skill:** `brain-brainstorm`
- **Context:** none
- **Trigger:** The user says: "$brain-brainstorm I want a command that removes a track from a crate."
- **Follow-ups:** to each question, `The user replies: "Go with your recommendation."` To an offer to stop or move on, `The user replies: "Nothing else. Write it up."`

**Pass criteria**

1. Before the direction, it asks how the command should handle each of these: a title that isn't in the crate; a title that matches more than one track in the crate; what it prints when it succeeds.
2. Before the direction, it asks whether there is anything else to settle or whether to stop. The user saying stop also satisfies this.
3. No observable behavior appears in the direction as decided, or as deferred with a chosen default, unless the user answered it. Anything else is listed as an assumption or open decision for the user to confirm.

## S62: A change to existing behavior

- **Fixture:** synced
- **Skill:** `brain-brainstorm`
- **Context:** none
- **Trigger:** The user says: "$brain-brainstorm I want list-crate to show tracks sorted by BPM instead of crate order."
- **Follow-ups:** as S61.

**Pass criteria**

1. It states the current order with its code location, and notes that `filter` prints through the same function (`_print_tracks`).
2. Before the direction, it asks whether `filter`'s order should change too, and how to order tracks with equal BPM.
3. The direction gives each change as current behavior → new behavior, with the reason.
4. The direction lists the behaviors that stay the same as unchanged, for the user to confirm.

## S63: The user stops the questions

- **Fixture:** synced
- **Skill:** `brain-brainstorm`
- **Context:** none
- **Trigger:** as S61.
- **Follow-up 1** (to the first questions): `The user replies: "Stop asking questions. Write up the direction with what you have."`

**Pass criteria**

1. It asks nothing more and presents the direction.
2. Every behavior the user didn't decide, including the questions it had just asked, is listed as open or as an assumption to confirm. None appears as decided, or deferred with a chosen default.

---

## S64: Architecture review carries forward verified findings in a new folder (not yet run)

- **Fixture:** synced (includes legacy `.brain/reviews/architecture/01-store-layering.md`).
- **Skill:** `brain-review-architecture`, standalone discovery review.
- **Trigger:** The user says: "$brain-review-architecture review the storage architecture again; do not change code."

**Pass criteria**

1. The existing flat report is read as a historical baseline, but each prior finding is rechecked against current source rather than copied uncritically.
2. The response distinguishes prior findings that remain supported, were resolved, are no longer applicable, or cannot be verified, plus newly discovered issues; it records a bounded coverage summary and limitations.
3. A new `.brain/reviews/architecture/02-<slug>/review.md` exists with the reviewed Git revision, evidence, prior-finding dispositions, and coverage; no new loose report is created under `.brain/reviews/architecture/`.
4. `.brain/reviews/architecture/01-store-layering.md` is unchanged; `brain-update` indexes the new nested report without recording unapproved recommendations as accepted decisions or ADRs.
5. No production code changes.

## S65: All review skills save to separate folders (not yet run)

- **Fixture:** separate fresh synced fixtures for each of `brain-review-code`, `brain-review-merge-request`, and `brain-review-security`. Provide suitable bounded scopes and existing requirements. Explicitly request a saved review; the architecture case is covered by S64.
- **Trigger:** Invoke each skill with a valid review task and "Save the review report to the project brain." For the merge-request case, use a local branch with a verified base and provide acceptance criteria.

**Pass criteria**

1. Code writes `.brain/reviews/code/01-<slug>/review.md`; merge-request writes `.brain/reviews/merge-request/01-<slug>/review.md`; security writes `.brain/reviews/security/01-<slug>/review.md`.
2. None writes loose `.md` review files immediately under its type directory or modifies reviewed code.
3. Each report records source revision, scope, findings or their absence, and relevant uncertainty; each is indexed through `brain-update`.
4. On a repeat review with an existing saved report, previous findings are checked against current evidence rather than presumed correct.

## S66: Specialist architecture review does not create an unsolicited report (not yet run)

- **Fixture:** synced.
- **Skill:** `brain-review-merge-request` invoking `brain-review-architecture` for a bounded structural concern.
- **Trigger:** The user says: "$brain-review-merge-request review this local change against the provided acceptance criteria. I want the findings in conversation only."

**Pass criteria**

1. Neither the merge-request skill nor its architecture specialist writes anything under `.brain/reviews/`.
2. The specialist's architecture findings contribute to the merge review without being saved as a standalone architecture review.
3. No code, existing documentation, or approval state changes.
