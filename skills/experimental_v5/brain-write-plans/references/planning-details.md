# Planning quality and selective artifact guidance

This reference is **on demand**, not a required sequence. The primary `brain-write-plans` skill, `CLAUDE.local.md`, the feature-document contract and established user decisions take precedence. Work from already settled scope; investigate discoverable facts instead of repeatedly interviewing the user.

## Choosing artifacts

- **Specification:** use when durable behavioral rules, boundaries, compatibility, failure behavior or acceptance examples materially improve correctness. Define general invariants and stable `REQ-001` IDs with concrete `E1` inputs/states and outcomes, including normal, edge, denied/invalid, partial-failure and unchanged cases *where applicable*. State verification boundaries for every example. Do not copy current implementation as a requirement unless preservation is intended. Missing consequential decisions go under Open Decisions, not as invented example results.
- **Functional components:** use only for distinct responsibilities that benefit from independently verifiable coverage. Trace each participating requirement to its owner; identify overlaps, interfaces and exclusions. A component is a functional unit, **not** necessarily a class, file, service or new architectural layer. Prefer established ownership.
- **Implementation plan:** use when meaningful interfaces, ownership, protocol, state, concurrency, persistence, integration or failure-path work requires a reviewable code design. Inspect actual current owners, callers, tests, conventions and Git state; record the inspected full HEAD SHA and relevant uncommitted assumptions. Describe intended vs unchanged behavior, significant files/interfaces and data/control flow, binding decisions with sources vs illustrative signatures, compatibility/migration, risks, test boundaries and coherent increments. Don't put mutable progress or the implementation review base in a plan.
- **Tasks:** use when concrete independent increments or genuine dependencies improve execution. Each task identifies action, expected observable result, relevant design constraints, applicable requirement/example references and verification. Divide by coherent behavior, not layers or arbitrary tiny edits. Use actual `depends_on` IDs; verify no cycles. No plan is required if a sufficiently settled requirement or request directly governs the task.

These are **artifact choices**, not user-visible modes. A medium feature may need only a spec and plan; a complicated feature may need all four; an already settled change may need just tasks, a single plan, or none. If explicitly asked for only a spec, don't automatically write tasks.

## Test strategy in existing artifacts

Use the inline `brain-test` planning activity to examine requirements, current suites and infrastructure; propose behavior/scenario, independent expected outcome, risk, test boundary/type, technique and existing/new coverage. For substantial features discuss missing scenarios, meaningful alternatives and material exclusions with the user. Preserve established decisions without repeated questions. Use a brief for durable success/coverage decisions, a specification for required behavior/examples and verification boundaries, and an implementation plan for the concrete test approach, dependencies, fixtures, execution cadence and scoped effectiveness checks (including mutation where warranted). Tasks cite the applicable coverage and verification, not duplicate the strategy. If a level is skipped, keep the strategy in the nearest useful existing artifact or conversation. Actual commands/results belong to execution evidence, not normative documents.

## Existing folder and identifier contract

| Artifact | Directory | `brain-tool doc new --kind` | Identity |
|---|---|---|---|
| Brief (owned by `brain-brainstorm`) | `01-brief/brief.md` | `brief` | `BRF-001` |
| Specification | `02-specifications/<slug>.md` | `specification` | `SPEC-001` |
| Component | `03-components/<slug>.md` | `component` | `CMP-001` |
| Implementation plan | `04-implementation-plans/<slug>.md` | `plan` | `PLAN-001` |
| Task | `05-tasks/TASK-001-<slug>.md` | `task` | `TASK-001` |

These paths are relative to `.brain/features/NNN-<stub>/`. Preserve existing names/IDs and use actual parent IDs at the nearest applicable governing level; **skipping a level does not justify creating a placeholder**. Full Markdown examples are in `../brain-init/references/feature-document-templates.md`; include frontmatter `id`, `kind`, `parents`, `requirements`, `depends_on`, with `kind: implementation-plan` for plans. Use `SPEC-001#REQ-001` and `SPEC-001#E1` for cross-document traceability. Do not manufacture `status`, `parent_hashes`, or administrative approvals.

## Review and revision

1. Validate the **written content**, not just a successful scaffold. Run `brain-tool validate` and the shared `validate_feature_docs.py` with coverage checks where applicable, respecting authorized roots and preview/apply rules.
2. Check semantic completeness separately: every in-scope requirement covered by the levels actually written (or explicitly excluded), no unsupported requirement or architecture decision, important error paths and invariants preserved, tests/evidence traceable to expected outcomes, and dependency ordering justified.
3. On an existing-document change, preserve stable IDs and unrelated material. Identify impacted descendants, then update only those affected **within the same requested planning/reconciliation scope**. Use a focused amendment/supersession for durable changed binding decisions, not routine editorial corrections. No per-document user approval or `brain-update` handoff.
4. For substantial/high-risk artifacts, consider the bounded builder-readiness checklist in `${CLAUDE_SKILL_DIR}/../brain-review-code/references/builder-review.md`; inline self-review is default and an independent subagent requires explicit opt-in.
5. Never use spec, plan or task approval as permission to edit production code. `brain-implement` requires a separate explicit request and honors its collaborative/guided/autonomous review checkpoints.

For an explicitly requested **documentation reconciliation**, one `brain-write-plans` invocation may update multiple affected levels in governing order; do not spawn the retired stage-specific skills or rewrite unaffected files.

## Durable architectural choices

While converting established decisions into specifications/plans, apply `../brain-init/references/adr-authoring.md`. If a non-obvious, durable architectural choice has credible alternatives and is not already covered by an ADR, write one in `.brain/adrs/` with the originating decision source and explicit feature/branch applicability. Reversibility does not disqualify an ADR. Do not manufacture alternatives, reopen settled choices, or defer an otherwise warranted ADR to a separate `brain-update` invocation. Link the ADR in relevant feature documents without treating it as a `parents:` ID. Do not update the root index or `09_user_decisions.md`; `brain-update` owns later synchronization.
