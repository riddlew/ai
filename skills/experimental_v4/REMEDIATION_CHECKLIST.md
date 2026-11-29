# PR #25 remediation checklist

Baseline: original `experimental_v4` at `9c373e362c4876a136cd2eb686e6b1ac7696d2c5`. Scope: modify only `experimental_v4` and its tests/CI on the existing PR. Original files, numbered steps, complete examples, and technical depth remain the baseline.

Core design: **remove documentation approval states, parent-hash reapproval, mandatory documents and automatic `brain-update`**; **retain meaningful implementation code-review/acceptance checkpoints** (separate from document approvals), substantial verification, user decision authority, and optional inline/subagent execution.

## Implementation behavior

- [ ] **I1** Restore `brain-implement` collaborative (default), guided and autonomous modes with clear review cadence, independent from inline/subagents; plans/specs remain optional
- [ ] **I2** Restore `brain-implement` review evidence and optional-commit checkpoint, including actual diffs, test evidence, user feedback, state preservation and final fix-pass review
- [ ] **I3** Restore mode-aware subagent-driven step 7 checkpoint; reconcile its coordinator/rules and execution records
- [ ] **I4** Retain risk-based substantial/critical final code review, without automatically dispatching subagents
- [ ] **I5** Remove hardcoded failed-fix counts and stale approvals/plan gates in implementation and subagent references while preserving substantive review and escalation
- [ ] **I6** Make `brain-next` honor pending collaborative/guided code reviews and real blockers, without treating document status as authorization

## Policy, pairing, and examples

- [ ] **P1** Restore precise `CLAUDE.local.md` implementation/review responsibilities, smallest verified change, source/test inspection and distinct collaboration/execution/authorship modes
- [ ] **P2** Reconcile `brain-pair-program` collaborative review boundaries and Learning Mode, without treating pair-mode choice as inline/subagent consent
- [ ] **P3** Reconcile README, USAGE (all seven scenarios and 32 numbered steps) and specialized references: preserve detailed examples and explicit user-selected collaboration while removing obsolete document approval wording
- [ ] **P4** Restore `brain-update` full-root consistency check on manual invocation; no automatic calls from any other skill

## Deterministic tooling and tests

- [ ] **T1** Fix amendment/supersession validator correctness (especially Markdown heading anchors), across Python, Node and POSIX shell
- [ ] **T2** Restore parent-supported requirement coverage in the POSIX shell validator, with cross-runtime negative fixtures
- [ ] **T3** Add behavior-contract regressions for collaboration modes/checkpoints, important review gates, authorization, handoffs, and no automatic sync
- [ ] **T4** Audit all PR changes for accidental functionality loss, contradictory directions or stale references; preserve original document formats and practical engineering guidance
- [ ] **T5** Run available static/unit/parity validation and inspect GitHub Actions on the final revision; document any unrun live Claude behavioral/token comparison

## Repository scope

- [x] **R1** Keep all actual skill changes in `experimental_v4`, preserving the original through Git history; `experimental_v5` is intentionally absent, per the user's later explicit instruction
- [x] **R2** Keep working on PR #25 without merging

Mark a checklist item done only after its behavior and supporting tests/consistency have been checked. Do not conflate document approval states with implementation review approval. Actual fresh-agent behavioral parity and token measurements remain separately unverified unless executed.
