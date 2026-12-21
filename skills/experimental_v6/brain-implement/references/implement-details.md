# Detailed workflow — brain-implement

**Open only for conditional branches described by SKILL.md.** The original full procedure is preserved below; current primary skill and policy govern where both discuss the same rule.


# Implement

**Mechanical execution bookkeeping:** When a durable record is required, use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --kind execution` to scaffold `execution.md` without inventing a review base, and `record --event ... --detail ...` for verified factual checkpoints. Fill in real source/review/verification facts and record actual evidence without an administrative approval ledger. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.

Implement an established task set, specification, brainstorming direction, or explicit direct request **without silently changing the user's intended code structure**. Small, clear changes need no specification or separate blueprint. Follow `CLAUDE.local.md` for decision authority and consultation.

## Collaboration and optional design

**Collaboration mode defaults to collaborative**, independent of inline/subagent execution:
- **Collaborative (default):** implement one small coherent verified behavior, show the actual diff, criteria, observed checks and deviations, then wait for user approval or revisions before the next increment.
- **Guided:** review larger coherent verified functional increments; wait for approval/revisions between increments, without method-by-method questions.
- **Autonomous (explicit opt-in):** verify incrementally but do not pause for routine user acceptance; provide a complete final review.
**Execution mode defaults to inline.** Subagent-driven execution requires explicit opt-in and inherits the selected collaboration cadence. None of these modes makes a specification or blueprint mandatory, alters consequential user-decision authority, or creates document-approval metadata. A substantial or high-risk feature still requires thorough technical reasoning, contract examination and verification; a separate plan is optional and need not be created solely to authorize code edits.

1. Identify the explicitly requested implementation scope. Determine which behavior, architecture, contracts and constraints are established and which consequential choices are open. An explicit request to implement authorizes code changes inside that scope, regardless of whether specs, tasks or a plan exist.
2. Read governing specifications, plans, tasks and ADRs *when present*. Treat binding user-established constraints as authoritative; illustrative private helpers are implementation discretion.
3. If implementation would change an unresolved ownership, API, protocol, persistence, concurrency, security or behavioral decision, consult the user. For a material already-settled change to an existing plan/spec, update the affected authoritative text or create a focused amendment when warranted; do not trigger a reapproval cascade.
4. Preserve the user's code and worktree, use concrete tests and diffs, and honor selected mode-dependent user code-review checkpoints without document-approval handoffs.

## 1. Establish the boundary

Before editing production code:

1. Identify the explicit request, governing specifications, tasks and implementation plans when present; record binding user design preferences, exclusions and open consequential questions. No formal document is required for an authorized direct change.
2. Read repository guidance and applicable ADRs in `.brain/adrs/`.
3. Inspect relevant code, callers, tests, state owners, and lifecycle. Revalidate any plan's `Design inspected at:` assumptions against current code, staged/unstaged edits, and branch-specific changes. Do not treat the design SHA as a review base. If a binding design no longer fits, explain the conflict and consult only if a consequential decision is genuinely unresolved; independent authorized work may proceed.
4. Check `git status` and branch conventions. Do not overwrite unrelated changes or switch branches if that could endanger user work.
5. Record the review base: a verified commit taken **before the first change**. When resuming, use the base recorded in `execution.md`, never the latest `HEAD`. If the recorded base is invalid or the branch or scope has materially changed, investigate and reconcile it from Git and the authorized scope; consult only if the correct base cannot be established without a consequential choice.
6. **Workspace and execution mode:** Default to inline work without asking; use implementation and review subagents only when explicitly selected for the continuing task (automatic read-only context rehearsal is separate). Record the selected mode in an existing or useful optional `execution.md` rather than creating an obligatory progress file. Use the current checkout unless a worktree is separately authorized.

   For a worktree, `HEAD` includes **committed** local work, including unpushed commits, but **not** uncommitted edits or untracked files. Before creating a worktree identify any such work needed by the feature and agree how to preserve/access it; never silently proceed without those changes. Verify the destination and branch name are unused, then create from current HEAD with `git worktree add <repo root>/.claude/worktrees/<feature-slug> -b <feature-slug> HEAD`. Ensure `.claude/worktrees/` is listed once in `info/exclude` under `git rev-parse --git-common-dir`. Work inside it. It shares the project brain (`CLAUDE.local.md` §Worktrees and brain writes), so do not copy brain documents into it. Never merge or remove the worktree automatically. Report path and branch at the end.

**Execution mode switch.**
- **Subagent-driven:** follow `${CLAUDE_SKILL_DIR}/references/subagent-driven.md` for each task. The main session coordinates and does not edit code. Do not dispatch additional implementation or review agents beyond explicit authorization; honor collaborative/guided **user code-review checkpoints** at task boundaries.
- **Inline:** implement each task yourself per §4–§5. There is no task reviewer.
- **Both modes:** proof before done, optional commits and §7. Delegation does not authorize unmade consequential decisions.

If a consequential choice is unresolved, consult before acting on it and continue independent authorized work meanwhile.

## 2. Track execution progress separately from design

When feature work genuinely requires cross-session continuity, optionally track mutable progress in `.brain/features/NNN-<stub>/execution.md`. Never use `04-implementation-plans/` as an execution status store and do not rewrite governing plans to match code. For a small direct task without persistent feature documents, execution tracking is optional.

Read applicable `05-tasks/` documents and dependencies, `04-implementation-plans/`, component definitions, specs and ADRs when present. Choose the next authorized behavior slice; no task file is required. Resolve genuinely conflicting authoritative decisions, not historical status metadata.

If the execution record exists, reuse it and preserve its review base, branch, verified history and deviations. Otherwise create from `${CLAUDE_SKILL_DIR}/references/todo-template.md`, retaining the full initial review base before the first code edit. If that write is denied or outside the session's authorized boundaries, follow `CLAUDE.local.md` §Worktrees and brain writes. Add one tracked work item per task, or a small coherent behavioral increment if proceeding directly without tasks. Run the execution coverage check in `${CLAUDE_SKILL_DIR}/references/impl-plan-review.md` before first edits when work items are created or structurally changed. Maintain the original review base throughout the feature.

Do not reset verified entries; a checked item is not proof. Mark behavior complete only with real implementation and verification evidence. Keep `execution.md` separate from normative plans and tasks.

## 3. Resume from evidence, not notes

At the start of every resumed session:

1. Read existing tasks and their plans, the governing specifications and components, and applicable ADRs; read the execution record separately for historical evidence.
2. Inspect branch, Git history and status, relevant code, and tests. Check completed items against code and observed verification; a checked box is not proof. **Compare the current diff and relevant file contents against the last reviewed checkpoint before touching code:** the user may have edited code between sessions or increments.
3. Reconcile stale status, branch information, design assumptions, blockers, and verification notes. Preserve user edits and rerun affected verification before building on them. If source changes invalidate a binding blueprint constraint, consult for consequential choices; do not silently repair governing requirements to match code.
4. Select the next unblocked, authorized behavioral increment, respecting real task dependencies and any explicitly requested review boundary.

## 4. Implement within the agreed design

Follow **binding established implementation constraints** (ownership, patterns, important signatures, negative constraints) in the plan and governing decisions. Treat explicitly **illustrative** snippets and suggested private helpers as flexible. Extend existing owners and code paths before introducing managers, services, interfaces, dependencies, layers, or migrations unless an established design explicitly requires one. Avoid pass-through indirection, speculative extensibility, extra configuration, and unrelated refactoring. Preserve manual user changes, even when they differ from an earlier illustrative sketch; verify their effect rather than overwriting them.

If the agreed design cannot support a requirement, explain the concrete problem and compare the smallest correction within existing ownership with any broader alternative before making a consequential change. Use the relevant document owner to reconcile a material binding-design revision when useful; consult the user only for unresolved consequential decisions before implementing affected scope. **Routine, reversible** adjustments to illustrative details can proceed, but identify meaningful deviations at the next review checkpoint. Testing inconvenience or familiarity with a pattern does not justify a new abstraction.

## 5. Test-first increments

Apply `brain-test` inline before the first affected increment: reuse the agreed coverage strategy, inspect test infrastructure and baseline, and discuss material coverage gaps for substantial/high-risk changes. Use red-green cycles for new or changed observable behavior when a reliable test surface exists. Do not request approval per test. For test-only improvements to already-correct behavior, use meaningful negative controls or scoped mutation when warranted rather than inventing a red. Use existing strategy and cadence for regression, integration/system or other risk-appropriate checks. At completion assess assertion quality, traceability and mutation effectiveness where applicable; report skipped/blocked checks and keep actual evidence with the implementation owner.

**Start from the specification's Examples.** Each Example is a candidate first test. Then add tests for the stated invariants and failure paths the Examples do not cover; examples are not exhaustive.

Choose test boundaries:

- Prefer stable or public interfaces through which callers observe behavior.
- Exercise real project-owned components together where practical; fake genuine external boundaries (network, time, randomness, expensive infrastructure).
- Do not test private implementation or mock project-owned internals for convenience.
- Derive expected results independently from the specification, its Examples, or manually worked cases, never from the implementation's current output.
- If meaningful testing requires a consequential change to public contracts or ownership, consult first.

For each increment:

1. Write one targeted test for the observable behavior.
2. Run it and confirm it fails for the intended reason. Fix invalid red states (environment, fixtures, syntax) before counting it.
3. If it already passes, investigate whether the behavior already exists or the test is inadequate. Do not force a failing test or manufacture changes.
4. Make the smallest coherent production change across the layers needed.
5. Rerun the test and confirm it passes. Simplify the affected code where useful and rerun relevant checks.
   - If a red test fails for a reason other than the missing behavior (not step 2's invalid states), or it still fails after step 4 (failed attempt 1), investigate per `brain-diagnose` §1–§2 before another change; investigate the root cause and change approach based on evidence, without a fixed retry threshold.
6. **Proof before done.** A task is technically verified only when, in this session: (a) applicable tests or other **meaningful verification** ran and you inspected results; (b) each Example or acceptance criterion it covers was checked against the strongest available evidence (real execution when feasible); (c) a self-review of the task diff passed (in scope, no unrelated edits, no debug leftovers, consistent with established requirements and any binding blueprint); (d) the execution record (when tracked) records commands, outcomes, and limitations. "Should pass" is not evidence. If essential behavior cannot be verified, the task remains open with the reason recorded. In collaborative or guided mode, a technically verified increment remains **awaiting user code review** until accepted; do not start the next increment until approval or revisions.

Work in behavioral slices, not layer batches. Where no practical automated test exists (configuration, documentation, some UI, production-only faults), use characterization tests, static checks, manual reproduction, or diff inspection, and disclose coverage limits. Never fabricate red-green history or claim a static inspection demonstrated runtime behavior.

### Review evidence and optional commit

After **each verified small coherent increment** in **collaborative** mode, present changed files and meaningful diff (or focused excerpts with full diff available), covered Examples/criteria, observed test commands/results, preserved behavior and design deviations. Ask the user to approve, request revisions, or adjust the next increment; **wait**. **Guided** does the same after each larger functional increment. Do not batch unreviewed increments or infer acceptance from silence or tests. A "continue" reply accepts only the displayed increment. In **autonomous** mode inspect evidence and continue without routine pauses. Re-inspect and reverify user edits before advancing. These are code-review checkpoints, never document status transitions.

When behavior is verified and, in collaborative/guided mode, the user has accepted the increment, mark the corresponding optional work item done. Track a technically verified but pending-review increment accurately. Final fix-pass edits also receive user review in collaborative/guided mode. You may suggest a Conventional Commits message (e.g. `fix(parser): reject empty input lines`) without requiring a commit. Stage or commit only with explicit user authorization, protecting unrelated files and recording the actual resulting SHA. A finished increment does not require a separate document acceptance state.

## 6. Keep state accurate

**Concise execution records:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` for new and revised `execution.md` entries. Record one evidence-complete entry per material decision or verification run; include date, work ID, source/basis, command, observed result and revision when available. Avoid repeating prior session summaries, but **never merge distinct historical runs or erase actual evidence**. Keep the original review base and established design boundaries.

Update `execution.md` after verified progress, when blockers change, and before ending a session, not after every edit. Keep unresolved user choices visible and do not proceed through blocked work.

For genuine multi-session work, record current progress, verified results, remaining behavior and blockers in the existing optional `execution.md` before ending. For a small completed direct change, no progress file is required. Never automatically invoke `brain-update`; the user can request durable project-knowledge synchronization separately.

## 7. Finish

Do not run the full suite or `brain-review-code` as a ritual while work remains.

When all required behavior has been implemented, technically verified, and selected collaboration checkpoints have been completed:

1. Run relevant static checks and targeted tests. For substantial work, run the full suite once where feasible. For small, low-risk changes, use proportionate checks and say what was skipped.
2. Inspect the complete diff for missed requirements, scope creep, unnecessary abstraction, duplicated ownership, and regressions. Simplify within scope.
3. Judge by what the diff changes, not by how the defect arose. For substantial or consequential changes (ownership, public contracts, persistence, security, broad cross-component behavior or material compatibility risk), perform a deeper assessment of correctness, requirement fit and repository fit using the real review base, governing examples, in-scope uncommitted files and relevant Review Focus items. Inline self-review is the default; run a thorough `brain-review-code` assessment for substantial/consequential work, inline by default; only dispatch independent assessment agents with explicit opt-in. Do not invent an independent review or impose a mandatory delegated fix-pass ceremony.
4. For new test or review feedback, verify each finding against the current code and governing requirements. Address in-scope findings by applying `${CLAUDE_SKILL_DIR}/references/review-feedback.md`, rerun affected checks, and consult before any new consequential decision.
   Apply **Evidence after changes** in `${CLAUDE_SKILL_DIR}/../brain-test/references/testing-details.md` to each fix. Identify affected criteria and any independent verification still needed. Return the revised diff and results for re-review when applicable, respecting the selected mode. Keep disputed findings visible with supporting evidence.
5. Report, and record in `execution.md`, only checks actually performed and whether `brain-review-code` ran or was skipped as disproportionate. Do not claim completion with unexplained failures.

When the work is complete, update an existing execution record when useful. Never automatically invoke `brain-update`; recommend it only when durable project knowledge would benefit.

### PR readiness

Assess readiness even when work is incomplete if the user asks. When preparing or opening a PR, check the actual target, head and proposed diff. Distinguish committed changes from local work that would be absent from the PR. Report the status of applicable acceptance criteria, checks and their revision, unresolved findings, required reviews and user approvals. Name blockers, deferred risks and checks that can run only after opening the PR. Separate required preconditions from advisory recommendations.

Respect existing project rules and user instructions. Do not claim readiness while a required precondition remains unmet. PR creation requires explicit authorization. Neither a clean review nor approval of an increment grants it. Do not introduce another approval prompt when the user has already authorized the action. A requested draft may carry disclosed outstanding work where permitted.

### Session handoff

At session end, give a concise status: collaboration mode, implemented/verified behavior and remaining work, checks run and their results, coverage summary, every `Ruling:` line, deferred findings, the `execution.md` path if present, the worktree path and branch if one was used, blockers, and the next authorized step.
