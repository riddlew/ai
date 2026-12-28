# Running hierarchical agent behavior scenarios

Three scripts support the H1–H11 scenarios in `tests/hierarchical-scenarios.md`. **CI runs none of them against an agent**; static contract tests only check that fixtures build as described.

| Script | Does | Agent? |
|---|---|---|
| `prepare_hierarchical_scenario.py` | Builds one scenario fixture and prints where to launch the agent, its skill, context, and trigger | no |
| `run_hierarchical_scenario.py` | Exports skill arms, builds a fresh fixture per sample, runs a fresh `codex exec --json` session with scripted follow-ups, and stores evidence | yes |
| `grade_hierarchical_run.py` | Checks the mechanically verifiable criteria of recorded runs; prints `CHECK` for judgement calls | no |

## One fixture by hand

From the repository root:

```bash
python .agents/skills/tests/prepare_hierarchical_scenario.py H6B "$(mktemp -d)/repo" \
  --policy .agents/skills/brain-init/references/brain-policy.md
```

Use a new destination for every sample. The committed tree is reproducible (fixed identity and dates); the brain is ignored; `AGENTS.md` is installed untracked from `--policy`. For H10 start Codex in the prepared agent directory, which is already a linked checkout. H10C/H10D also print an external brain directory to pass with `--add-dir`.

## Preview a paired run

Set `BASE` to a Git revision with an earlier Codex skill set. Both revisions must contain `.agents/skills/`. The batch command below only prints the planned jobs. Grade evidence only after an approved live run.

```bash
W=$(mktemp -d)
python .agents/skills/tests/run_hierarchical_scenario.py export-arm "$BASE" "$W/arms/red"
python .agents/skills/tests/run_hierarchical_scenario.py export-arm HEAD "$W/arms/green"
python .agents/skills/tests/run_hierarchical_scenario.py batch $W/evidence \
  --arm red=$W/arms/red --arm green=$W/arms/green --jobs H3:red:1 H3:green:1
# After execution only
python .agents/skills/tests/grade_hierarchical_run.py "$W"/evidence/*
```

Arms are exported without `tests/` and `IMPLEMENTATION_PLAN.md`, and agents may read (not edit) the arm and the fixture's main checkout. Keep the evidence folder outside any fixture's parent directories. A run whose transcript references the scenarios file, the source repository, the evidence folder, or another run is void. A run whose turn ended in an error (for example a usage limit) is void and must be rerun; the batch stops launching new samples after a usage-limit error.

**Limitations:** the example app is in memory, not a TCP server. Scenario decisions are illustrative. A passing structural fixture does not show that StartMachine was implemented.

## Compare command overhead across revisions

From `.agents/skills/` run `python3 tests/measure_context.py --tooling-base "$BASE"` with the pre-change commit in `BASE`. This offline estimate counts UTF-8 bytes in each primary skill plus the feature contract for briefs and plans, report storage for saved code reviews, or the execution commands for recorded implementation and pairing. It shows both historical cases because the old skill could skip the CLI guide. Common policy, project files, generated documents, optional examples and tool traffic are excluded. These sizes cannot establish session savings.

For actual usage, export the Codex skills at each commit. This example only rehearses the batch.

```sh
W=$(mktemp -d)
python3 tests/run_hierarchical_scenario.py export-arm "$BASE" "$W/before"
python3 tests/run_hierarchical_scenario.py export-arm HEAD "$W/after"
python3 tests/run_hierarchical_scenario.py batch "$W/evidence" --arm before="$W/before" --arm after="$W/after" --jobs H1:before:1 H1:after:1
```

Follow the usage safeguards below before any paid trial. Compare matching successful samples with the same model, settings and prompts. H1 creates a brief, H3 writes components and H10A checks branch updates. Inspect the transcripts for guide reads and retries. Grade the outputs before comparing usage. Each `meta.json` records the final result's `usage` per turn and sample totals under `tokens`. Compare input and output separately. Cached input and reasoning counts are subsets, so never add them to the totals. Missing counters stay unknown. A shorter failed run or a single cache hit cannot establish a saving.

## Usage safeguards

The runner defaults to a dry run. Live sessions require user approval, `--execute` and an explicit `--model` ID. Use a disposable environment with the intended Codex configuration. Installed tools, hooks and instructions may affect results. Record those settings and reject contaminated runs.

The runner uses `workspace-write` in the prepared checkout, grants only fixture-specific additional paths, disables nested agents and runs one sample at a time. It resumes the recorded thread for scripted follow-ups. Each message has a five-minute timeout by default. The runner has no dollar or tool-step cap. A timeout is not a spending limit. Start with one sample, review its evidence and stop if usage is unexpected.

The grader checks command and file events plus snapshots. Inspect shell-based edits and missing events manually before reporting a behavioral result. Historical approval-state scenarios exercise legacy workflows. Apply current policy when interpreting them.
