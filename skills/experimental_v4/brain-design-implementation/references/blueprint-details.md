# Optional implementation plan details (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

A plan is useful for multi-component, risky or multi-session changes, but **never required** before `brain-implement`. Inspect actual implementation, callers, tests, Git SHA, established behavior, applicable ADRs and source contracts.

Plan the smallest viable change: existing owners first, relevant methods/interfaces, data/control flow, failure paths, compatibility, concurrency/persistence/security where relevant, negative constraints and focused verification. Distinguish *binding user-established structure* from illustrative helpers/pseudocode. Avoid speculative abstractions or architecture. Ask the user only about unresolved consequential design choices.

Write a concise `04-implementation-plans/` document when useful, without approval/status metadata or fingerprints. When a material change is chosen after implementation starts, prefer a narrowly scoped new plan with `amends` and `supersedes` pointing to a concrete original decision anchor. Unaffected decisions remain binding; no timestamp-based override.

Do not edit code, force tasks/decomposition, or automatically invoke `brain-update`. See v4 feature document contract and `blueprint-template.md`.

## Design-quality procedure for substantial/high-risk changes

Use the current request, settled brainstorming decisions, applicable specs/examples, ADRs, source contracts and any active amendments. Inspect the *actual* current owners, call sites, dependency direction, initialization/lifecycle, tests, configuration and Git status. Record the inspected revision and relevant dirty-tree caveats when useful; this is not the implementation review base.

Define the smallest viable design, generally extending existing owners rather than introducing a manager, layer, library, database change or lifecycle without evidence. For each affected component name:
- Existing file and responsibility; exact proposed files/classes/methods/interfaces and why they change.
- Important call/data flow, state transitions, failure propagation, cleanup and partial-failure handling.
- Required behavior/examples covered and the explicitly unchanged interfaces, ownership and error semantics.
- API/wire formats, persisted schema/migration, concurrency/ordering, authorization/tenant boundaries and version compatibility **when relevant**.
- Dependency ordering and coherent buildable implementation slices, with tests that demonstrate normal and edge/failure behavior.
- Confirmed binding user decisions versus illustrative method names/implementation suggestions, and verified assumptions versus still-unresolved design choices.

Use source evidence to resolve factual questions. Only consequential decisions (new ownership, externally observable semantics, persistence, security, compatibility, irreversible dependencies) need user input. A design document can be produced and used immediately after settled brainstorming/specification work: **no approval metadata, parent hashes, or routine approval prompt**. Presentation of the plan is a chance for voluntary correction, not an implementation gate. Implementation itself still requires an explicit user request.

Before finalizing, trace each applicable governing requirement/example to the planned code owner and verification step. Check whether callers or integrations would break, whether operations are atomic/idempotent where necessary, and whether negative constraints and rollback/observability are clear. For a complex plan, perform an implementer-oriented review or requested specialist review; do not force an independent agent, a checklist for every small edit, or a new stage. Use stable plan/requirement IDs and explicit amendment anchors for later material changes. Do not turn illustrative signatures into mandatory architecture without a settled user decision.

---

## Detailed engineering procedure (retained from the original v4)

The procedures below supply concrete evidence, failure, edge-case and implementation guidance. They do not restore approval statuses, mandatory documents, repeated `brain-update` calls, per-increment approval pauses or execution-mode prompts. Established decisions and the current project policy take precedence.

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Blueprint — Implementation Plans


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.


## 1. Establish the boundary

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
- Small coherent testable increments and governing qualified requirement/example IDs.
- Genuine dependencies, assumptions, and blockers.


## 3. Review with the user

Present the affected files/owners, call flow, key signatures, unchanged boundaries, testable increments, and real tradeoffs. Invite design corrections. Review the complete plan against code and governing requirements, following the builder review in `${CLAUDE_SKILL_DIR}/../brain-review-code/references/builder-review.md` (`artifact_kind: blueprint`, `sources: component/specification and inspected paths`). If no independent reviewer exists, label it as a weaker self-review.


## 4. Persist and hand off

Store the design at `.brain/features/<feature-slug>/04-implementation-plans/<plan-slug>.md`, using stable `PLAN-<NNN>` IDs, valid `parents` pointing to component IDs (or an earlier governing level if skipped), qualified `requirements`, and genuine same-level `depends_on`. Reuse a plan for the same technical responsibility; do not create duplicates.
