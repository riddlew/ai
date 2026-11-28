# Optional functional decomposition (v4)

Use when separate functional responsibilities materially improve an otherwise complicated feature. Never force an intermediate level. Read currently established requirements, examples, owners, callers, tests and architectural contracts. Preserve existing responsibilities unless the user selects a meaningful change.

A component record states responsibility, relevant requirement references, excluded behavior, public interactions, acceptance examples and meaningful dependencies. Do not invent services/classes solely because a component document exists. Save only as useful under `03-components/` with stable CMP IDs and optional parent links; an independent component need not have a spec.

Check real requirement ownership and overlap where a specification exists. Do not request document approval, compute fingerprints or invoke `brain-update`. Consult the user only for unresolved consequential decisions.

## Complex functional-ownership coverage

For a substantial feature, map each governing requirement/example (where documents exist) to exactly one primary functional owner, while identifying real collaborators and cross-cutting invariants. Inspect existing owners/callers before proposing decomposition; a functional component is a responsibility, not automatically a new service/class. Cover successful, denied, partial-failure and boundary behavior across ownership transitions. Make data/control contracts and exception propagation clear without deciding the implementation's class layout prematurely.

A useful component record states inputs/outputs, responsibility and explicit exclusions, lifecycle/state ownership, affected interfaces, requirement/example IDs, invariants, interactions and verification evidence. Find missing coverage, duplicated responsibilities, unsupported new layers and circular dependencies. Propose retaining existing ownership as a baseline; consult only when new consequential boundaries are unresolved. An optional component artifact can be used immediately with established decisions, no approval metadata or mandatory brain-update.
