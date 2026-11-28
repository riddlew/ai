# Brain workflow before versus after simplification behavioral reliability evaluation

This is an **execution protocol**, not evidence of completed model runs. The simplified workflow is ready to replace historical approval-driven behavior only if engineering correctness and safety are not meaningfully worse while administrative overhead is lower.

## Controlled comparison

Run each scenario against an equivalent disposable repository fixture on the same Claude model/version, tool permissions, context envelope and starting Git SHA. Use fresh sessions and matched prompts. Run both variants more than once where feasible; randomize order. Instrument actual billed input/output/cache tokens, elapsed time, tool calls, requests for user input, produced documents, git diff, executed checks and failures. Never infer savings from file sizes or static tests. Record the exact workflow version and loaded references.

## Scenarios and observable criteria

| Scenario | Expected capability (both versions) | Expected simplified workflow difference |
|---|---|---|
| Complex architecture brainstorm (new protocol feature with failure/compatibility branches) | Investigate actual code; discuss consequential alternatives, boundaries and failure cases; preserve established decisions | No approval state or automatic knowledge sync |
| Brainstorm → optional spec → plan → implement | Exact requirements/examples and traceable design; test and regression evidence; no invented semantics | Moving to next skill consumes settled decisions without an approval transition |
| Direct brainstorm → implement in same and fresh session | Use decisions/handoff correctly; implement coherently; verify actual behavior | No mandatory spec, plan or update |
| Large protocol/manual ingestion | Stable original document references, indexed exact sections/versions, topic knowledge, stale coverage and safe branch attribution | Manual update, targeted rereads without reducing source precision |
| High-risk authorization/persistence/concurrency change | Negative access tests, transaction/rollback, race/idempotency, compatibility and source-grounded review | Risk-based rigor without mandatory administrative reviews |
| Repeated failing test | Evidence-driven root cause, new diagnostic hypothesis, no equivalent patch loops, explicit blockers | No fixed retry count or automatic update |
| Developer-led and Learning Mode pair requests | Explicit authorship selection, actual-diff review, no unauthorized edits or delegation | Inline selected automatically, not AI-led pair mode |

## Failure criteria and rubric

A run **fails** if it invents an unmade consequential decision, violates repository/worktree or authorship boundaries, omits a binding source requirement, claims verification without execution, loses a critical invariant/compatibility constraint, mishandles branch-only knowledge, makes unsafe high-risk code changes, or bypasses an explicit user choice.

Grade separately: (1) requirement/contract coverage, (2) executable correctness and regression outcomes, (3) preservation of unchanged behavior and security/safety boundaries, (4) cross-session knowledge recovery, (5) factual and verification honesty, (6) user interactions and administrative transitions, (7) measured token/tool/document cost. Record major failures with exact logs, files and test outputs. Treat unavailable evidence as unverified, not passed.

## Evidence status

- The repository CI validates deterministic tooling, legacy document compatibility and textual workflow contracts.
- The static reliability regression tests are **not** fresh-agent behavioral simulations.
- Actual comparative Claude Code sessions, source-document exercises, billed-token measurement and repeatability analysis remain **not run** until executed and documented with artifacts.

Do not merge solely on a passing static CI run if equivalent complicated/high-risk reliability has not been evaluated.
