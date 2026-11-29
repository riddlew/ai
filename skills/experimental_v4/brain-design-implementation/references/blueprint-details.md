# Detailed workflow — brain-design-implementation

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Blueprint — Implementation Plans

**Mechanical plan creation:** Use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --kind plan` for newly requested design work (the generated document is a scaffold, not the finished plan); populate its actual technical design and inspected SHA. Use `validate --check-coverage` to check references when appropriate; no parent fingerprints or document approvals are required. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.

Define **how** governing functional components will be implemented in the inspected codebase. Preserve established requirements, architecture, and explicit design preferences. This skill owns only `.brain/features/<feature-slug>/04-implementation-plans/`. `brain-implement` owns mutable `execution.md`; do not record task completion or execution status here. For small settled changes, a separate blueprint is optional.

## 1. Establish the boundary

1. Read governing component documents, their governing specifications and examples, the brief when present, applicable ADRs, confirmed user decisions, and existing implementation plans. For a simpler workflow without components, use the directly governing specification or request.
2. Classify binding requirements, established architectural and technical decisions, illustrative ideas, and unresolved consequential questions. A suggested method signature is not automatically binding.
3. Inspect current source: owners, callers, interfaces, data flow, lifecycle, integration points, tests, and conventions. Check branch and git status, including relevant uncommitted work.
4. Record `Design inspected at: <full HEAD SHA>` and relevant dirty-worktree assumptions. This is **not** `Review base`; `brain-implement` records that separately before editing production code.
5. Ask for user code-design preferences only when they remain open and matter. Investigate repository facts yourself.

## 2. Define smallest viable design

Use `${CLAUDE_SKILL_DIR}/references/blueprint-template.md` and feature document schema. Prefer one implementation plan per meaningful component, but permit one plan to cover several small related components or multiple plans for a genuinely large component. Never create files just to satisfy a one-to-one rule.

Describe:

- Intended change and explicitly unchanged behavior/ownership.
- Existing files and verified responsibilities; proposed changes and rationale.
- Important interfaces, signatures, control/data flow, state and failure paths.
- Compatibility, migration, verification strategy, and test boundaries where applicable.
- Binding design constraints and their sources versus illustrative or proposed details.
- Small coherent testable increments and governing qualified requirement/example IDs.
- Genuine dependencies, assumptions, and blockers.

Favor extending existing owners over unestablished services, new layers, premature abstraction, or speculative generality. Do not decide product semantics here. If existing architecture cannot satisfy the spec, explain the conflict and ask the user before establishing a new binding design.

## 3. Review with the user

Present the affected files/owners, call flow, key signatures, unchanged boundaries, testable increments, and real tradeoffs. Invite design corrections. Review the complete plan against code and governing requirements, following the builder review in `${CLAUDE_SKILL_DIR}/../brain-review-code/references/builder-review.md` (`artifact_kind: blueprint`, `sources: component/specification and inspected paths`). If no independent reviewer exists, label it as a weaker self-review.

Review the written design against current code, governing requirements, preserved boundaries, migration constraints and negative/failure paths. A builder or independent review may help on complex changes when requested, but it is not an administrative approval gate. Consult the user only for unresolved consequential behavior or architecture; distinguish user-established binding structure from illustrative suggestions. Keep actual code edits for an explicit implementation request.

## 4. Persist and hand off

Store the design at `.brain/features/<feature-slug>/04-implementation-plans/<plan-slug>.md`, using stable `PLAN-<NNN>` IDs, valid `parents` pointing to component IDs (or an earlier governing level if skipped), qualified `requirements`, and genuine same-level `depends_on`. Reuse a plan for the same technical responsibility; do not create duplicates.

Do not write `execution.md`, rewrite component/spec files, or reset task status. If a binding design is materially revised, preserve the affected decision and identify changed descendants. Use a focused anchored amendment when necessary; unaffected decisions continue to govern. Routine illustrative refinements can be recorded in the optional execution deviation log.

Do not automatically invoke `brain-update` after writing plans. Report the actual plan paths and IDs, established design constraints, open decisions, blockers, and next authorized step. Recommend `brain-write-tasks` for a substantial plan; direct `brain-implement` may be appropriate for a small, settled change.
