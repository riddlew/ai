# Optional functional decomposition (v4)

Use when separate functional responsibilities materially improve an otherwise complicated feature. Never force an intermediate level. Read currently established requirements, examples, owners, callers, tests and architectural contracts. Preserve existing responsibilities unless the user selects a meaningful change.

A component record states responsibility, relevant requirement references, excluded behavior, public interactions, acceptance examples and meaningful dependencies. Do not invent services/classes solely because a component document exists. Save only as useful under `03-components/` with stable CMP IDs and optional parent links; an independent component need not have a spec.

Check real requirement ownership and overlap where a specification exists. Do not request document approval, compute fingerprints or invoke `brain-update`. Consult the user only for unresolved consequential decisions.

## Complex functional-ownership coverage

For a substantial feature, map each governing requirement/example (where documents exist) to exactly one primary functional owner, while identifying real collaborators and cross-cutting invariants. Inspect existing owners/callers before proposing decomposition; a functional component is a responsibility, not automatically a new service/class. Cover successful, denied, partial-failure and boundary behavior across ownership transitions. Make data/control contracts and exception propagation clear without deciding the implementation's class layout prematurely.

A useful component record states inputs/outputs, responsibility and explicit exclusions, lifecycle/state ownership, affected interfaces, requirement/example IDs, invariants, interactions and verification evidence. Find missing coverage, duplicated responsibilities, unsupported new layers and circular dependencies. Propose retaining existing ownership as a baseline; consult only when new consequential boundaries are unresolved. An optional component artifact can be used immediately with established decisions, no approval metadata or mandatory brain-update.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Detailed workflow — brain-decompose-feature

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Decompose into functional components

**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.


## 1. Establish the scope

1. Read the governing governing specifications, all `REQ-` and `E` identifiers, any brief, applicable planning results, ADRs, decisions, and glossary entries.
2. Distinguish binding requirements, verified codebase facts, consequential open decisions, and routine implementation discretion.
3. Inspect relevant code when it helps identify existing ownership. Existing code is evidence about current behavior, not authority to change the required behavior.
4. If a small feature has no useful functional subdivision, recommend direct blueprinting or implementation instead. Do not generate filler documents.

## 2. Identify components

2. Group related behaviors into cohesive **functional components**, each with an observable responsibility and verifiable result. A component need not correspond to a class, module, service, or software layer.
4. Describe interactions, shared contracts, and genuine dependencies. Avoid splitting by backend/frontend/database/test layers unless there is independent functional meaning.

## 3. Write component documents

Write `.brain/features/<feature-slug>/03-components/<slug>.md`, using `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-templates.md`. Assign stable IDs `CMP-001`, `CMP-002`, ... within the feature. Required frontmatter:


Use actual governing specification IDs in `parents`, and qualified requirement IDs in `requirements`. List only real same-level dependencies. Each document includes:

- Functional responsibility and observable result.
- Governing requirements and examples.
- Scope, boundaries, interactions, and exclusions.
- Open decisions and blockers.
- Acceptance or verification expectations.

Do not duplicate entire specifications or prescribe method names, file changes, or code designs. Reuse existing component documents and IDs on revision; avoid duplicate ownership.

## 4. Validate and review

## 5. Persist and hand off
