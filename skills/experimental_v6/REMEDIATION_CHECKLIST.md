# PR #25 remediation checklist

Baseline: original `experimental_v4` at `9c373e362c4876a136cd2eb686e6b1ac7696d2c5`. Scope: modify only `experimental_v4` and its tests/CI on the existing PR. Original files, numbered steps, complete examples, and technical depth remain the baseline.

Core design: **remove documentation approval states, parent-hash reapproval, mandatory documents and automatic `brain-update`**; **retain meaningful implementation code-review/acceptance checkpoints** (separate from document approvals), substantial verification, user decision authority, and optional inline/subagent execution.

## Implementation behavior

- [x] **I1** Restore `brain-implement` collaborative (default), guided and autonomous modes with clear review cadence, independent from inline/subagents; plans/specs remain optional
- [x] **I2** Restore `brain-implement` review evidence and optional-commit checkpoint, including actual diffs, test evidence, user feedback, state preservation and final fix-pass review
- [x] **I3** Restore mode-aware subagent-driven step 7 checkpoint; reconcile its coordinator/rules and execution records
- [x] **I4** Retain risk-based substantial/critical final code review, without automatically dispatching subagents
- [x] **I5** Remove hardcoded failed-fix counts and stale approvals/plan gates in implementation and subagent references while preserving substantive review and escalation
- [x] **I6** Make `brain-next` honor pending collaborative/guided code reviews and real blockers, without treating document status as authorization

## Policy, pairing, and examples

- [x] **P1** Restore precise `CLAUDE.local.md` implementation/review responsibilities, smallest verified change, source/test inspection and distinct collaboration/execution/authorship modes
- [x] **P2** Reconcile `brain-pair-program` collaborative review boundaries and Learning Mode, without treating pair-mode choice as inline/subagent consent
- [x] **P3** Reconcile README, USAGE (all seven scenarios and 32 numbered steps) and specialized references: preserve detailed examples and explicit user-selected collaboration while removing obsolete document approval wording
- [x] **P4** Restore `brain-update` full-root consistency check on manual invocation; no automatic calls from any other skill

## Deterministic tooling and tests

- [x] **T1** Fix amendment/supersession validator correctness (especially Markdown heading anchors), across Python, Node and POSIX shell
- [x] **T2** Restore parent-supported requirement coverage in the POSIX shell validator, with cross-runtime negative fixtures
- [x] **T3** Add behavior-contract regressions for collaboration modes/checkpoints, important review gates, authorization, handoffs, and no automatic sync
- [x] **T4** Audit all PR changes for accidental functionality loss, contradictory directions or stale references; preserve original document formats and practical engineering guidance
- [x] **T5** Run available static/unit/parity validation and inspect GitHub Actions on the final revision; document any unrun live Claude behavioral/token comparison

## Repository scope

- [x] **R1** Keep all actual skill changes in `experimental_v4`, preserving the original through Git history; `experimental_v5` is intentionally absent, per the user's later explicit instruction
- [x] **R2** Keep working on PR #25 without merging

Mark a checklist item done only after its behavior and supporting tests/consistency have been checked. Do not conflate document approval states with implementation review approval. Actual fresh-agent behavioral parity and token measurements remain separately unverified unless executed.

## Verification evidence

- Functional revision `61b2a865a95e4c13ebd587e29fbb4616c26ed258`: static contracts [run 46315717778](https://github.com/riddlew/ai/actions/runs/46315717778) **passed**; deterministic parity [run 46315717851](https://github.com/riddlew/ai/actions/runs/46315717851) **passed** on both Ubuntu and macOS. The final checklist commit is documentation-only.
- New `tests/test_collaboration_review_contract.py`: protects default collaborative, guided and opt-in autonomous modes; real diff/tests and user code-review checkpoint; subagent task checkpoints; code-edit authorization and separated pairing authorship; manual `brain-update` full-root consistency.
- Expanded feature-document and deterministic CLI contracts: exact supersession Markdown heading anchors, rejection of unsupported parent requirement references, and missing governing-parent references in Python/Node/POSIX shell.
- Preserved **seven USAGE scenarios with 32 numbered step headings**, the full README catalog, document scaffolding, and detailed implementation and technical-source guidance. The PR changes `experimental_v4` only and never merges.
- **Not verified:** live Claude agent behavioral comparisons on complex/high-risk cases, token/billing comparisons, or a statistical claim of parity with the original v4. The test protocol remains `tests/BEHAVIORAL_COMPARISON.md`. Static and cross-runtime CI cannot establish these claims.
