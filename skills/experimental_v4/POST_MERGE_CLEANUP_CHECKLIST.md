# Post-merge Brain v4 workflow cleanup

Baseline: `main` at `824cfb6d95b9c981af2c561dad8d27b2bce749ef` (merged PR #25). Scope: `skills/experimental_v4/` and its existing GitHub Actions tests. This checklist tracks the five explicitly approved fixes. Never merge this PR automatically.

## Agreed constraints

- Preserve all original Markdown templates, technical guidance, practical examples, numbered workflows, doc-writing steps, and specialized security/protocol/concurrency/recovery practices.
- Remove approval statuses, parent-hash reapproval and mandatory document transitions. **Do not** remove user code-review checkpoints in collaborative/guided implementation.
- `brain-update` remains explicitly invoked, not called automatically. `brain-pair-program` authorship selection remains separate from default inline execution.
- Preserve unrelated user/project instructions, the saved `Project brain:` path and protected notes/worktree boundaries.

## Items

- [x] **1 — Context-sensitive `brain-next` routing:** Recommend full brainstorm → spec → implementation plan → implement for genuinely complex/high-risk work when beneficial; direct implement for small settled tasks; resume the next useful stage in partially documented work. Explain why, return one next action with optional steps, remove document reapproval language, preserve code-review blockers. Add routing regressions.
- [x] **2 — Reconcile stale documentation:** Surgically update `README.md`, `USAGE.md`, `deterministic-tooling.md`, and relevant references to eliminate obsolete draft/approved status/parent-hash reapproval/auto-sync guidance. Retain source examples and formatting, and validate no contradictions.
- [x] **3 — Upgrade installed `CLAUDE.local.md` policy:** For detected old Brain-managed policy, replace old Brain policy sections with the current bundled canonical policy rather than merging contradictory rules. Preserve `Project brain:` and unrelated project-specific instructions; handle ambiguous custom edits via preview and explicit user confirmation. Keep reruns idempotent and never clobber blindly. Test new, old, customized, and repeat-install paths.
- [x] **4 — Reduce documentation handoffs:** Allow one explicitly requested focused reconciliation to route across affected document-owning skills sequentially, without intermediate approvals or `brain-update`. Preserve ownership, stable IDs and requirements; only affect actually changed documents; no production code modifications. Add regression checks.
- [ ] **5 — Verification and evaluations:** Add/adjust tests of 1–4, run static contracts and Python/Node/POSIX parity on available platforms, inspect GitHub Actions, and record any unmeasured live Claude behavior/token baseline without asserting parity.

## Evidence

- **1 — Context-sensitive routing:** `brain-next/SKILL.md` and `references/next-routing.md` now distinguish high-risk, settled and in-progress cases, remove leftover reapproval requirements and retain user review blockers. Regression: `test_next_routing_is_context_sensitive_without_document_approval`.
- **2 — Documentation:** Updated the original long README, USAGE and deterministic-tooling guidance without shortening seven usage scenarios or their 32 numbered steps. Removed misleading draft/approved metadata rules; retained substantive code-review acceptance and user decisions.
- **3 — Existing policy upgrade:** `brain-init` now directs replacement of the Brain-managed policy while preserving external instructions and saved location. The opt-in `scripts/reconcile_policy.py` safely previews/replaces *recognized unmodified historical v4 policies*; it refuses ambiguous customized edits for user review. `tests/test_policy_migration_contract.py` exercises legacy, customization, no-write preview, refusal and idempotence.
- **4 — Focused reconciliation:** One explicitly authorized `brain-next --reconcile` call coordinates only the affected document owners, sequentially without intermediate document approval, auto-sync or production code edits. Added regression assertions.
- **5 — Verification in progress:** [static contracts](https://github.com/riddlew/ai/actions/runs/46344739221) **passed (144 tests)**. [Python/Node/POSIX parity](https://github.com/riddlew/ai/actions/runs/46344739226): Ubuntu passed, macOS pending at the time of this entry. Real Claude behavioral/token/cost experiments **not performed** (no authorized fresh-Claude agent runner); `tests/BEHAVIORAL_COMPARISON.md` remains the protocol. Passing static checks cannot establish actual agent/cost parity.

The original project instructions, examples, Markdown templates, and code-review checkpoints remain the baseline; do not merge this PR automatically.
