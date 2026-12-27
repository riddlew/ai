# Running hierarchical agent behavior scenarios

Three scripts support the H1–H11 scenarios in `tests/hierarchical-scenarios.md`. **CI runs none of them against an agent**; static contract tests only check that fixtures build as described.

| Script | Does | Agent? |
|---|---|---|
| `prepare_hierarchical_scenario.py` | Builds one scenario fixture and prints where to launch the agent, its skill, context, and trigger | no |
| `run_hierarchical_scenario.py` | Exports skill arms, builds a fresh fixture per sample, runs a fresh `claude -p` session with scripted follow-ups, and stores evidence | yes |
| `grade_hierarchical_run.py` | Checks the mechanically verifiable criteria of recorded runs; prints `CHECK` for judgement calls | no |

## One fixture by hand

From the repository root:

```bash
python skills/experimental_v6/tests/prepare_hierarchical_scenario.py H6B "$(mktemp -d)/repo" \
  --policy skills/experimental_v6/brain-init/references/CLAUDE.local.md
```

Use a new destination for every sample. The committed tree is reproducible (fixed identity and dates); the brain is ignored; `CLAUDE.local.md` is installed untracked from `--policy`. H10 prints `Launch: claude --worktree h10`: start the session from the fixture's main checkout with that flag so Claude Code isolates it in the pre-built worktree. H10C/H10D also print an external brain directory to pass with `--add-dir`.

## Low-usage pilot before RED/GREEN

```bash
W=$(mktemp -d)
python skills/experimental_v6/tests/run_hierarchical_scenario.py export-arm HEAD $W/arms/red --version experimental_v5
python skills/experimental_v6/tests/run_hierarchical_scenario.py export-arm HEAD $W/arms/green --version experimental_v6
python skills/experimental_v6/tests/run_hierarchical_scenario.py batch $W/evidence \
  --arm red=$W/arms/red --arm green=$W/arms/green --jobs H3:red:1 H3:green:1
python skills/experimental_v6/tests/grade_hierarchical_run.py $W/evidence/*
```

Arms are exported without `tests/` and `IMPLEMENTATION_PLAN.md`, and agents may read (not edit) the arm and the fixture's main checkout. Keep the evidence folder outside any fixture's parent directories. A run whose transcript references the scenarios file, the source repository, the evidence folder, or another run is void. A run whose turn ended in an error (for example a usage limit) is void and must be rerun; the batch stops launching new samples after a usage-limit error.

**Limitations:** the example app is in memory, not a TCP server. Scenario decisions are illustrative. A passing structural fixture does not show that StartMachine was implemented.

## Compare command overhead within v6

From the v6 directory run `python3 tests/measure_context.py --tooling-base "$BASE"` with the pre-change commit in `BASE`. This offline estimate counts UTF-8 bytes in each primary skill plus the feature contract for briefs and plans, report storage for saved code reviews, or the execution commands for recorded implementation and pairing. It shows both historical cases because the old skill could skip the CLI guide. Common policy, project files, generated documents, optional examples and tool traffic are excluded. These sizes cannot establish session savings.

For actual usage, export the same v6 version at each commit. This example only rehearses the batch.

```sh
W=$(mktemp -d)
python3 tests/run_hierarchical_scenario.py export-arm "$BASE" "$W/before"
python3 tests/run_hierarchical_scenario.py export-arm HEAD "$W/after"
python3 tests/run_hierarchical_scenario.py batch "$W/evidence" --arm before="$W/before" --arm after="$W/after" --jobs H1:before:1 H1:after:1
```

Follow the usage safeguards below before any paid trial. Compare matching successful samples with the same model, settings and prompts. H1 creates a brief, H3 writes components and H10A checks branch updates. Inspect the transcripts for guide reads and retries. Grade the outputs before comparing usage. Each `meta.json` records the final result's `usage` per turn and sample totals under `tokens`. Compare input, output, cache writes and cache reads separately. Missing counters stay unknown. A shorter failed run or a single cache hit cannot establish a saving.

## Usage safeguards

The batch runner is now a **dry run by default**. A paid agent session requires the explicit `--execute` flag. It runs exactly one Sonnet session at a time, with no nested subagents, 30 tool steps per message (`--max-turns` caps steps within a message, not follow-up messages; recorded runs used 11–25), five minutes per message, an estimated $1 per invocation, and a $2 per-sample estimated ceiling for scripted follow-ups. Limits are not guarantees about your five-hour subscription quota. Start with only one GREEN scenario; inspect recorded evidence before authorizing any more runs. Avoid full RED/GREEN batches until important regressions justify that cost.

A single bounded pilot can be started with `--jobs H3:red:1 H3:green:1 --parallel 1 --model sonnet --max-budget-usd 1 --sample-budget-usd 2 --max-turns 30 --timeout 300 --execute`. Omitting `--execute` only previews the job.
