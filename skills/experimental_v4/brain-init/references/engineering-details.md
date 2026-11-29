# Engineering decision boundaries (v4)

Investigate source facts independently. The user owns unresolved consequential behavior, security, public APIs, wire protocols, state ownership, persistence, concurrency guarantees and hard-to-reverse cost. Ask only choices with material consequences; routine local implementation and reversible helper details are the implementer's discretion.

Preserve existing interfaces, ownership and integration unless the user establishes a change. Prefer the smallest maintainable solution and meaningful verification. Treat actual code as implementation facts, not a license to override requirements. One authoritative home per decision; references are preferable to duplicate normative text.

An explicit implementation request authorizes changes within the requested established scope. A request to brainstorm, document, review or explain does not authorize code edits. No doc approval gates, no mandatory blueprints, no routine per-increment approval, and no automatic `brain-update`. Default inline, subagents only on explicit opt-in. Respect worktrees, private `.brain/.notes/`, user edits, and commits only when instructed.

Use bounded context, expand on evidence gaps, debug from observed symptoms and stop when scope and verification are complete. Do not accumulate unrelated improvements.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Decision and review details (read when needed)

## When consultation is required

Consult **before implementing or recording as decided** a choice that would materially:

- Change requirements, scope, user-visible behavior, error handling, or recovery semantics not already specified.
- Introduce, remove, or relocate ownership of responsibilities, state, resources, or lifecycles; for example, moving connection ownership from a `Session` class to a new manager.
- Create a significant service, manager, abstraction, architectural layer, or dependency, or change dependency direction or context boundaries.
- Change public APIs, protocols, serialization, persistence, data migrations, concurrency guarantees, security boundaries, or external compatibility.

## How to consult

When a consequential decision arises:

1. Explain the concrete requirement, observed facts, and why the decision is necessary now.
2. Start with the simplest approach consistent with existing ownership and established requirements.
3. Give only meaningful alternatives, explaining correctness, complexity, coupling, migration, testing, and maintenance tradeoffs.
4. State a provisional recommendation and its evidence. Identify assumptions and uncertainties explicitly.
5. Ask a focused question and **wait for the user's decision** before taking the consequential action.

## Implementation and review discipline

- Prefer the smallest coherent solution satisfying **current** requirements. Do not optimize for speculative flexibility or abstract design ideals.
- Inspect the relevant existing owners, callers, tests, and decision records before changing architecture.
- Implement incrementally, verify observable behavior, and keep changes within scope. Do not introduce a new architecture merely to make a test convenient.
- Treat reviews and research as evidence and proposals, not as authority to expand scope or change established decisions.
- Keep process proportional: routine changes may be implemented and verified directly; substantial features may need specs; long-running work may need planning and tickets.
- Deliver review and diagnosis results in the conversation. Save review reports only when requested or required by the workflow, **except** that standalone `brain-review-architecture` saves a baseline by default when a writable brain exists. Do not save a review invoked only as a specialist unless requested.

If blocked by a consequential open question, finish safe independent work, clearly identify the decision and affected scope, and do not proceed through the blocked choice.
