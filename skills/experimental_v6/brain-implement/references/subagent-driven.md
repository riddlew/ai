# Subagent-driven mode

For the coordinator (the main session). When filling any template, fill every slot. Path slots are absolute paths: `{review_feedback_path}` is `${CLAUDE_SKILL_DIR}/references/review-feedback.md`, and `{findings_path}` is `${CLAUDE_SKILL_DIR}/../brain-review-code/references/findings.md`.

Per task, in order:

1. **Base.** Run `git rev-parse HEAD` and `git status --short`, then capture the **contents or patch** of pre-existing staged/unstaged modifications and any relevant untracked files before dispatch (outside the task's files or in the coordinator's context). Record the sha, pre-existing paths, and where baseline evidence is held in the feature's `execution.md` work item. Path lists alone cannot distinguish a task's later edits to those same files. Shell variables do not persist. If the previous task was not committed, keep its base and pre-existing changes, and give the reviewer both tasks' briefs, Examples, and criteria.
2. **Implementer.** Dispatch on the standard tier with `${CLAUDE_SKILL_DIR}/references/implementer-prompt.md`. Fill only the task text, Examples and criteria, **established binding implementation-plan constraints plus task-relevant illustrative guidance, when present**, relevant brain excerpts and code locations. Never send the whole `.brain`. Keep its agent id for follow-up fixes. Handle its status:
   - `NEEDS_CONTEXT`: answer and resume it.
   - `BLOCKED`: resolve it. If a consequential user decision remains unresolved, consult the user; for repeated failed fixes, require new diagnostic evidence or an altered approach rather than a fixed threshold.
3. **Task reviewer.** Dispatch on the standard tier, read-only, with `${CLAUDE_SKILL_DIR}/references/task-reviewer-prompt.md`: the base sha, the pre-existing baseline (`{preexisting}` including patch/content evidence), the brief, and the implementer's report.
4. **Evidence-driven fix loop.** Drop findings demonstrated to concern only pre-existing content, using the captured baseline (not just filenames). For unmet/unclear criteria or Critical/High/Medium findings, send one focused correction with evidence to the implementer and have a read-only reviewer re-evaluate the cumulative diff, untracked scope and prior findings. Preserve valid pushback under `review-feedback.md`. For repeated failures, change the hypothesis, inspect fresh evidence, or choose a fresh authorized implementer/model when useful; **never use a fixed round count** as success or escalation criteria. Low findings may be deferred with a recorded reason.
5. **Rulings and escalation.** For any disputed item, record `Ruling: <decision> — <why> — <cost if wrong>`. Park verified false positives, defer genuinely nonblocking risks, and consult the user on unresolved consequential scope, unmet requirements or blockers. Do not mark work done when required behavior is unverified.

6. **Proof before done.** Apply `implement-details.md` §5 Proof before done: (a) rerun the task's targeted tests or meaningful alternative verification when tests are inapplicable, and read the evidence; (b) verify each Example or criterion against observed output where feasible, not coverage-table claims alone; (c) use the task review plus `git diff --stat <base>`, `git diff --cached --stat`, and untracked-file checks to inspect scope; (d) record commands, results, and limits in the optional execution record when present. Leave the task open if essential behavior is unverified. `implement-details.md` §7 decides whether the full suite runs.
7. **Collaboration checkpoint.** Apply `implement-details.md` §5 `Review evidence and optional commit`: in **collaborative** mode show the actual verified task/increment diff, tests, covered behavior and design deviations; in **guided** mode show the larger coherent functional increment. **Wait for the user's code-review approval or revisions before dispatching the next implementer/task**. Track `verified, awaiting user review` until accepted. In **autonomous** mode continue after proof without routine pause. Preserve cumulative uncommitted diff and pre-existing/user edits across tasks. Stage/commit only with explicit separate authorization.

## Final review

The substantial/consequential review rules in `implement-details.md` §7 step 3 decide the depth of final review; per-task reviews and the execution mode do not make a change substantial. When it does run, it uses the impl plan header's `Review base`, not the per-task bases; fixes are routed to an authorized implementer using the implementer prompt's Fix round section and re-reviewed based on evidence, not a mandatory fixed agent count. Then run appropriate full/affected verification and the collaboration checkpoint when the mode requires it. Inline mode: the main session fixes, as §7 says.

## Rules

- Never edit code in this mode, including fixes. Fixes go through implementers.
- Pause for **increment reviews** in collaborative/guided mode, unresolved consequential decisions, and blockers you cannot resolve. Commit only on explicit instruction; do not add commit pauses in autonomous mode.
- Never dispatch two implementers at once.
- If explicitly selected subagent tools are unavailable, disclose the limitation and request authorization before switching modes; record the actual execution mode in an existing execution record when present.
