# Application testing: planning, execution and assessment

Use the minimum relevant sections. The parent skill and project policy control authority. This is not a checklist that every feature must satisfy.

## Collaborative strategy

Start from required behavior, not the implementation's private methods. Inspect existing test commands, suites, CI jobs, dependencies, fixtures, test data, timing constraints and what those tests actually assert. Identify high-impact changed behavior and regression exposure. Use existing requirements/examples when present (e.g. SPEC-001#REQ-001, SPEC-001#E1); otherwise cite the established request/decision and authoritative contract. Do not invent requirement IDs.

Present a compact scenario table for nontrivial work; group by risk or behavior rather than enumerating every test method. Example for a framed TCP protocol (illustrative, verify the project's actual contract):

| Requirement/risk | Scenario and expected result | Test type / technique | Coverage / reason |
|---|---|---|---|
| Wire encoding | A known input yields exact independent literal bytes | Unit / golden vector | Extend existing codec tests; detect format drift |
| Length boundary | Minimum/maximum and one outside each supported limit; use specified outcomes | Unit / boundary, mutation | Catch off-by-one and validation bypass |
| Stream framing | Split a valid frame at representative boundaries; coalesce two frames; recover exact messages in order | Integration / partitioning, property-based | Real buffer/codec interaction, not mocks |
| Invalid input | Truncated/malformed frames produce the specified error or recovery without corrupting state | Integration / fuzz, fault injection | Cover negative cases |
| Session lifecycle | Disconnect during a pending operation; assert specified cleanup and recovery | Integration/system / state transitions, fault injection | Verify actual lifecycle owners |
| Interoperability | Run a complete client/server exchange against the agreed wire contract | Contract / end-to-end | Verify both ends rather than only round-trip symmetry |
| Concurrent traffic | Independent sessions preserve required isolation/ordering and resource limits | System / concurrency, load | Only if concurrency/limits are in scope; agree measurable criteria |
| Deployment | Start packaged components and perform minimal real exchange | Smoke | Release confidence where relevant |

Ask the user about material unknowns (e.g. whether loss/reconnect, backward compatibility or peak latency is part of acceptance, or whether a real device is needed). Recommend a specific strategy and invite additions or changes; do not make the user supply repository facts or approve each routine test. Record settled strategy with the owning skill in its existing artifacts and link requirements instead of copying them. Capture deliberate exclusions, blockers, required environments and planned checks; actual results belong in execution/review evidence.

## Test level selection

| Type | Useful when |
|---|---|
| Unit | Deterministic logic, isolated transformations, invariants or validation |
| Integration | Real component interactions, database transactions, files, network, process boundaries |
| Contract | API, schema, protocol, backward compatibility, consumer/provider agreements |
| System | Complete deployed application behavior, startup/shutdown, operational recovery |
| End-to-end | Critical user or application journeys spanning systems |
| Smoke | Fast sanity check of install, startup, essential workflow or deploy |
| Regression | Prior defect or preserved behavior (at the smallest meaningful boundary) |
| Load / stress | Throughput, latency, concurrency, contention, backpressure and overload behavior |
| Soak | Long-running reliability, resource leaks, queues or connection exhaustion |
| Security | Authorization, input validation, injection, trust boundaries, isolation and secrets handling |
| Hardware | Real-device behavior, drivers, transports and platform support |
| Accessibility | Check keyboard navigation, focus order, accessible names and assistive technology behavior on affected journeys. Record which interactions were checked manually and what automated scans cannot establish. |
| Architecture testing | Enforce agreed dependency directions, module boundaries or layering rules with existing build or static checks. Cite the governing decision before treating a dependency as a violation. |

Use the lowest level that faithfully exercises the risk; prefer an additional higher-level test only when it proves a boundary that lower-level tests cannot. Do not substitute mocks for the real boundary being verified. Load/stress/soak need an agreed workload, data size, environment, duration, resource/latency/throughput thresholds, warmup and measurement method; do not invent performance requirements or run against production. Distinguish simulated device/transport behavior from real hardware evidence.

## Techniques and test quality

- **Boundary value analysis:** exact limits, just inside/outside, empty/null where valid, size extremes and overflow.
- **Equivalence partitioning:** meaningful groups of valid and invalid values; representative cases rather than combinatorial duplication.
- **Property-based testing:** independent invariants, generated values, deterministic/reported seeds, shrinking and a reproducible minimal counterexample; round-trip alone can hide matching errors.
- **Fuzz testing:** malformed/adversarial input, bounded time/size, isolated target, reproducible seed or minimized failing input; keep valid-input conformance checks too.
- **Fault injection:** timeouts, partial writes, disconnects, disk/database failures, resource cleanup and retry/recovery; assert final observable state and no unintended side effects.
- **Golden-vector testing:** literal independently established bytes/output; do not regenerate expected values from the code under test.
- **State-transition testing:** allowed/disallowed transitions, lifecycle and repeated/idempotent operations; deterministic concurrency barriers where possible, not sleep-based assumptions.
- **Characterization testing:** document intended existing observable behavior before a refactor; distinguish known defects from behavior explicitly preserved.
- **Differential testing:** compare against independent authoritative implementations or oracles; investigate disagreement rather than assuming a reference is infallible.
- **Exploratory testing** targets uncertain interactions and failure paths. Timebox a specific question, record the setup, actions and observations, and propose a repeatable regression case for confirmed defects.
- **Mutation testing:** challenge test sensitivity to plausible incorrect behavior; see next section.

Review assertions: they must fail for the relevant wrong behavior, not just assert no exception, an implementation-generated expectation, an incidental call count, or mock output. Assert required failure semantics, preserved effects and prohibited side effects. Avoid private methods and unnecessary abstractions introduced solely for test convenience. Prefer real collaborators with fakes at genuine external boundaries. Keep tests small, named for behavior, readable, independent, deterministic and repeatable; use safe synthetic/approved test data and fixture cleanup. Diagnose flakes and report them; do not hide them by blind retries. Check test discovery, skipped tests, runner exit codes and actual assertion results. Coverage percentages are indicators, never sufficient proof. Consider line/branch, behavior/requirements, boundary and mutation coverage together.

## Mutation workflow (risk-proportionate)

1. Identify important changed branches, conditions, validation, arithmetic, authorization or state changes where a wrong implementation could survive. Establish a passing unmutated test baseline; existing failures make attribution unreliable.
2. Prefer an existing/configured language-appropriate mutation tool with narrow target paths/test selection and bounded time/resources. Consult before adding dependencies, changing CI, or running expensive checks. Run on isolated disposable authorized artifacts/checkout, preserving dirty/untracked user work and branch state. Do not create a worktree or mutate reviewed source without applicable authorization. If read-only assessment cannot safely isolate mutation, report not run. Never stage, commit or leave temporary mutants. Verify cleanup and original source state.
3. Examine outcomes: killed (relevant assertion detects mutation), survived (candidate gap), no coverage, equivalent (no observable semantic difference, justify), timeout/error/unresolved. Do not count infrastructure failures, compiler failures or timeouts as meaningful kills. If a tool groups outcomes differently, report its actual classification and the limitations of any computed score. Record tested target, configuration, command, baseline, counts, exclusions and material survivors.
4. For a non-equivalent survivor, derive a discriminating test from requirements; e.g. if `temperature > 100` is mutated to `temperature >= 100`, assert the required false result exactly at 100. If only assessment is authorized, recommend the test rather than writing it. If test edits are authorized, add or strengthen only the warranted test and rerun baseline and scoped mutation; ensure original behavior stays green. Do not change production behavior or weaken existing assertions to increase a score.
5. If tooling is unavailable, a controlled single negative control in an authorized disposable copy can demonstrate sensitivity to a particular plausible defect. Label it as a manual negative control, not automated mutation coverage. If neither can run safely, identify the unverified risk and recommendation. No universal score target; honor project-agreed thresholds, explain exclusions, and never require full-suite mutation on every increment.

## Assessment scope

### Focused verification

Identify the target revision, comparison base and relevant uncommitted changes. Derive expected behavior from the established request, acceptance criteria and agreed test strategy where available. Check each in-scope criterion against the actual implementation, test assertions and observed results. Flag missing scenarios and checks that pass despite the wrong behavior. Separate unmet requirements from behavior that could not be verified.

Treat developer-reported results as leads. Inspect the underlying evidence for the same revision and configuration. When safe and authorized, rerun the relevant existing checks and distinguish those observations from prior results. Disclose stale evidence, skipped checks and any limits on runtime verification. For independent verification use a fresh session or a separate reviewer with explicit opt-in for delegation. Label an implementer's own assessment as self-review, even after a clean rerun.

### Repository-wide audit

Map critical workflows and high-risk components to suites, test discovery, fixtures and CI jobs. Start with available CI history, timings, skip lists and failure logs. Inspect representative assertions and mocks, especially where a critical path has no effective check. State what was sampled, omitted or unavailable. A broad scope gives no permission to run a full suite.

Look for slow tests on the critical path, recurring flakes, retries that hide failures, shared state, and unreliable test infrastructure. Cite comparable runs or timings before claiming a trend. Separate measured costs from suspected causes. Rank improvements by risk and value, weighing impact, likelihood, feedback time saved and effort. For each priority, name the smallest useful change and how to verify its effect.

### Failure classification and findings

Compare expected and actual behavior under the same conditions as the baseline where possible. Record whether the failure predates the change separately from its cause. Classify each failure using evidence.

| Cause | Distinguishing evidence |
|---|---|
| production defect | A valid scenario violates an established requirement in a working environment. |
| test defect | An incorrect expectation, fixture or harness explains the failure against the governing contract. |
| environmental failure | A missing prerequisite or runner failure prevents a valid check. Record the blocked behavior. |
| unresolved | Evidence cannot distinguish causes. State the competing explanations and the smallest safe check that could separate them. |

A passing retry alone cannot establish the cause. For deeper investigation use `brain-diagnose` within the existing authorization, without granting repair or write access. Keep unconfirmed causes in limitations.

For actionable findings use `${CLAUDE_SKILL_DIR}/../brain-review-code/references/findings.md` for severity, location, category, evidence, impact, confidence and smallest correction. Add reproduction steps with setup, command or actions, and expected and actual results. For intermittent or inspection-only findings, give the available trace and state what could not be reproduced. Return findings once through the caller's report or in conversation for standalone use.

## Evidence after changes

Compare the verified revision, uncommitted diff, requirements, test inputs and environment with the current state. Trace changes to affected behaviors, callers and assertions, including changes to fixtures, dependencies, configuration or the test oracle. Preserve historical results. Identify which conclusions are invalidated and why. Reuse unaffected evidence only when its basis still holds.

For example, a change to retry timing can invalidate timeout and cleanup results even if the codec is untouched. A documentation typo alone need not invalidate runtime checks. Rerun affected checks and relevant regressions when safe and authorized. Report missing or stale evidence as unverified, including when impact cannot be bounded.

If a fix invalidates independent verification, identify the scenarios needing a fresh assessment and recommend repeating it. If independence was required, leave that scope open until independently rechecked. An implementer's rerun cannot satisfy that requirement. Report the new revision, scope and results or what remains blocked. Respect existing execution and delegation permissions.

## Execution and evidence

- Pre-change: run affected existing checks where authorized/feasible; record revision, commands, pass/fail/skips, known pre-existing failures and environment. Do not silently repair unrelated baseline failures.
- Increment: test-first red for missing behavior (not fixture/setup failure), green after implementation, relevant regression and integration checks. If red already passes, examine existing behavior or assertion quality; no fabricated red.
- Feature completion: rerun affected suites and agreed cross-boundary checks; assess requirements, assertions and effectiveness. Keep review independent when user chooses a fresh review session or explicitly authorized subagent; inline self-review is not independent.
- CI/commit: propose fast repeatable checks for the project's ordinary gate; do not stage/commit or alter CI unless explicitly requested. Nightly/release: propose broader mutation, fuzz, load, soak, hardware and deployment smoke checks when risk and cost warrant them. Honor existing configured cadence and disclose omitted checks.
- Record actual test IDs/names, requirement/example links or established acceptance basis, test type, command, revision/configuration, result (passed/failed/not run/blocked), coverage and limitations. Differentiate source inspection, static validation and runtime evidence. A plan is not evidence; test coverage must not be claimed until checked. Keep actual execution history in existing `execution.md`/review artifacts only through their owners. Essential unverified behavior remains open; defer nonessential checks only with stated reason and scope.

For test-only suite improvement, begin with bounded assessment and recommendations; get explicit authorization for test edits. For changed requirements, send consequential open decisions to the user and governing artifact changes to its owner. Do not use application testing to modify Brain skill behavior; `brain-test-skill` covers fresh-agent verification of skill rules.
