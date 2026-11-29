# Optional focused task review (v4)

Read the actual changed code/diff, relevant tests and authoritative requirements or decision anchors. Determine whether requested behavior, compatibility and key negative constraints are met. Flag evidence-backed correctness defects, unverified assertions and scope deviations. No status/approval gate or automatic `brain-update`. Deliver concise findings and exact verification; this is optional and must be invoked deliberately when useful.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Task reviewer prompt

Fill the slots and dispatch on the standard tier, read-only.

---

You are reviewing one task in `{repo_root}`.

Base: `{base}`

Pre-existing changes at task start (paths plus baseline patches/content; the user's, not this task's):

{preexisting}

## Task brief

{task_brief}

## Examples and acceptance criteria

{examples_and_criteria}


{blueprint_constraints}

## Implementer's report

{implementer_report}

## Rules

- Read-only. Do not edit, stage, commit, or dispatch subagents.
- Treat the implementer's report as unverified claims. Verify them against the diff and by running applicable targeted tests or meaningful alternatives when automated tests are inapplicable; identify any behavior you could not verify.

## Output

1. **Coverage table**, one row per Example or criterion:

   `| ID | met / unmet / unclear | evidence (file:line, test name) |`

2. **Findings** in the format of `{findings_path}`, using the Critical, High, Medium and Low scale.

## Re-review variant

Used after a fix round. Nothing is committed between rounds, so review the cumulative `git diff {base}` plus untracked files. Pre-existing **hunks** stay out of scope, but new edits to those files remain reviewable, as in Rules.

Pre-existing changes at task start (paths plus baseline patches/content; the user's, not this task's):

{preexisting}

Open findings:

{open_findings}

Implementer's fix report:

{fix_report}

Do no fresh broad review.

- For each open finding, mark addressed or not addressed, with `file:line`.
- Judge any pushback: stands or rejected, with the reason.
- Look for new issues only in the files the fix report names, in the findings format.
- End with the verdict.
