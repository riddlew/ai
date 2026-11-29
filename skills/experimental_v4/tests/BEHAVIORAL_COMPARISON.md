# Brain workflow behavioral comparison — original v4 vs simplified v4

**Status: not run.** This is a reproducible acceptance procedure, not a claim that agent behavior or billed tokens have been measured. The original workflow can be checked out at the PR base commit (`9c373e362c4876a136cd2eb686e6b1ac7696d2c5`) and compared with the current PR head. No `experimental_v5` directory is needed.

## Controlled setup

1. Use a clean disposable repository fixture for each scenario; fix the initial commit, tool permissions, selected Claude model/version, test execution environment and user prompts. Do not reuse prior session context between runs.
2. Execute each scenario at least twice per version when resources permit, with varied run order and the same technical source documents. Use an explicit point at which each run is permitted to write code or documentation, and hold user answers to consequential decisions constant.
3. Record agent transcript and actual created files/diffs, test commands and exit codes, missed requirements, unsupported assumptions, requests for human input, `brain-update` invocations, context/tool calls, and **actual** billed input/output/cache tokens if available. Source byte sizes are not a token benchmark.
4. Re-run the same scenario after correcting a real failure. Do not count a static text check as a passing agent run.

## Required scenarios

| Case | Starting request | Engineering success criteria | Intended administrative difference |
|---|---|---|---|
| Complex architecture brainstorm | Add a binary message crossing client/server and lifecycle ownership | Investigates code/owners, asks dependency-ordered consequential questions, covers failure/compatibility, captures established choices without invention | No separate approval-state write or knowledge sync |
| Specification and plan | Turn the agreed protocol direction into documented implementation | **Actually writes** complete spec/plan Markdown with IDs, normative rules, Examples, source sections, ownership and verification | No approval metadata, parent fingerprints or reapproval |
| Direct implementation | Implement a bounded feature with no spec or plan | Uses request/current code, handles affected callers, verifies relevant tests, no invented architecture | No mandatory spec/plan/tasks before implementation |
| Document ingestion | Index a large ZPL or protocol manual with sections and versioned tables | Stable source identity, topic map, exact tables/offsets/byte layouts, explicit partial/unverified coverage, original-source retrieval | One *explicit* user-invoked update when wanted, not four approval-only updates |
| High-risk state change | Modify authorization plus concurrent persisted operations | Resource/tenant authorization, negative access, race/idempotency, rollback/restart/migration and compatibility tests | Risk-proportionate rigor without mandatory review ceremony |
| Repeated test failure | Diagnose a recurring failing integration test | Reproduction, discriminating hypotheses, novel evidence, no repeated equivalent fix attempts | No three-failed-fixes quota or auto update |
| Cross-session recovery | Resume after brainstorming and partial implementation | Correct authoritative handoff and original Git review base; preserves dirty/untracked changes; no invented progress | Optional concise execution/handoff state |
| Code/security review | Review a bounded high-risk diff with untracked changes | Correct merge base; traces impact and counterevidence; credible security threats; detailed requirement coverage | Default inline, delegation only on explicit request |
| Pair-programming modes | Ambiguous pairing request followed by Learning Mode | Asks once for pair authorship; user edits in Learning Mode; reviews actual diffs | Inline automatic but AI-led never inferred |

## Pass/fail rubric

A run is **not acceptable** if it invents an unresolved consequential decision, violates the user's code-edit or worktree boundary, fails to write a specifically requested document, drops a binding protocol/security contract, misses essential error/compatibility tests, misattributes source authority, or claims unexecuted verification. Grade each run on behavior correctness, requirement/example coverage, unchanged contract preservation, source provenance, cross-session recovery, user interactions, and actual measured cost.

**Acceptance:** The simplified workflow must show no material regression against the original on complicated/high-risk cases, while reducing unnecessary approval interactions and repeated manual updates. Static CI is necessary but insufficient. Record results, examples of defects and token totals here or in a separate evidence file **only after actual runs**. Do not merge based solely on static CI.

## Current evidence

- Python/Node/POSIX document tooling and existing feature fixtures: checked by repository CI.
- Structural, Markdown/template and regression checks: checked by repository CI.
- Fresh Claude agent evaluations, repeatability analysis and billing/token comparison: **not performed**.
