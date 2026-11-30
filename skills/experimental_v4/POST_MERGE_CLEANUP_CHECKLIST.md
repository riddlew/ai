# Post-merge Brain v4 workflow cleanup

Baseline: `main` at `824cfb6d95b9c981af2c561dad8d27b2bce749ef` (merged PR #25). Scope: `skills/experimental_v4/` and its existing GitHub Actions tests. This checklist tracks the five explicitly approved fixes. Never merge this PR automatically.

## Agreed constraints

- Preserve all original Markdown templates, technical guidance, practical examples, numbered workflows, doc-writing steps, and specialized security/protocol/concurrency/recovery practices.
- Remove approval statuses, parent-hash reapproval and mandatory document transitions. **Do not** remove user code-review checkpoints in collaborative/guided implementation.
- `brain-update` remains explicitly invoked, not called automatically. `brain-pair-program` authorship selection remains separate from default inline execution.
- Preserve unrelated user/project instructions, the saved `Project brain:` path and protected notes/worktree boundaries.

## Items

- [ ] **1 — Context-sensitive `brain-next` routing:** Recommend full brainstorm → spec → implementation plan → implement for genuinely complex/high-risk work when beneficial; direct implement for small settled tasks; resume the next useful stage in partially documented work. Explain why, return one next action with optional steps, remove document reapproval language, preserve code-review blockers. Add routing regressions.
- [ ] **2 — Reconcile stale documentation:** Surgically update `README.md`, `USAGE.md`, `deterministic-tooling.md`, and relevant references to eliminate obsolete draft/approved status/parent-hash reapproval/auto-sync guidance. Retain source examples and formatting, and validate no contradictions.
- [ ] **3 — Upgrade installed `CLAUDE.local.md` policy:** For detected old Brain-managed policy, replace old Brain policy sections with the current bundled canonical policy rather than merging contradictory rules. Preserve `Project brain:` and unrelated project-specific instructions; handle ambiguous custom edits via preview and explicit user confirmation. Keep reruns idempotent and never clobber blindly. Test new, old, customized, and repeat-install paths.
- [ ] **4 — Reduce documentation handoffs:** Allow one explicitly requested focused reconciliation to route across affected document-owning skills sequentially, without intermediate approvals or `brain-update`. Preserve ownership, stable IDs and requirements; only affect actually changed documents; no production code modifications. Add regression checks.
- [ ] **5 — Verification and evaluations:** Add/adjust tests of 1–4, run static contracts and Python/Node/POSIX parity on available platforms, inspect GitHub Actions, and record any unmeasured live Claude behavior/token baseline without asserting parity.

## Evidence

Each item is checked off only after reviewing the resulting diff and relevant verification. Mark actual CI runs and remaining gaps here before completion. The project lacks a guaranteed fresh-Claude evaluation runner, so an evaluation plan is not proof of live agent parity.
