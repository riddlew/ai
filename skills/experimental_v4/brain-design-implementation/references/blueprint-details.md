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
