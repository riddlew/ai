# Detailed workflow — brain-decompose-feature

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Decompose into functional components

**Mechanical component creation:** Use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --kind component` when a component document is warranted; provide the governing parent IDs and populate the generated draft with real responsibility and requirement coverage. Structural `validate` supplements, not replaces, semantic checks. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.

Translate established specifications into **coherent functional responsibilities**, not code. Specifications govern required behavior; applicable ADRs and established user decisions govern architectural decisions. Own only `.brain/features/<feature-slug>/03-components/`. Do not edit specifications, plans, tasks, production code, or the execution record.

## 1. Establish the scope

1. Read the governing established specifications, all `REQ-` and `E` identifiers, any brief, applicable planning results, ADRs, decisions, and glossary entries.
2. Distinguish binding requirements, verified codebase facts, consequential open decisions, and routine implementation discretion.
3. Inspect relevant code when it helps identify existing ownership. Existing code is evidence about current behavior, not authority to change the required behavior.
4. If a small feature has no useful functional subdivision, recommend direct blueprinting or implementation instead. Do not generate filler documents.

## 2. Identify components

1. Account for every established in-scope requirement, success behavior, failure path, and invariant.
2. Group related behaviors into cohesive **functional components**, each with an observable responsibility and verifiable result. A component need not correspond to a class, module, service, or software layer.
3. Preserve established ownership and established architecture. Do not invent preparatory refactoring, abstractions, or changes to interfaces or persistence.
4. Describe interactions, shared contracts, and genuine dependencies. Avoid splitting by backend/frontend/database/test layers unless there is independent functional meaning.
5. When decomposition would require a consequential new ownership boundary, contract, or behavior, present evidence and options and ask the user rather than silently approving a redesign. Leave only affected scope blocked.

## 3. Write component documents

Write `.brain/features/<feature-slug>/03-components/<slug>.md`, using `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-templates.md`. Assign stable IDs `CMP-001`, `CMP-002`, ... within the feature. Required frontmatter:

```yaml
---
id: CMP-001
kind: component
parents: [SPEC-001]
requirements: [SPEC-001#REQ-001]
depends_on: []
---
```

Use actual governing specification IDs in `parents`, and qualified requirement IDs in `requirements`. List only real same-level dependencies. Each document includes:

- Functional responsibility and observable result.
- Governing requirements and examples.
- Scope, boundaries, interactions, and exclusions.
- Open decisions and blockers.
- Acceptance or verification expectations.

Do not duplicate entire specifications or prescribe method names, file changes, or code designs. Reuse existing component documents and IDs on revision; avoid duplicate ownership.

## 4. Validate and review

Construct a requirement coverage table for **every established in-scope requirement**. Multiple components may reference a requirement only with clear division of responsibility. Check invariants and failure behavior semantically, not only by counting references. Validate metadata, references and cycles using `${CLAUDE_SKILL_DIR}/../brain-init/scripts/validate_feature_docs.py` when available; structural coverage is not proof of semantic correctness.

Present the proposed component set, scope boundaries, coverage table, and consequential open decisions. Review actual written component documents, stable IDs, requirement references, real functional owners and overlapping responsibilities. When a reviewer is explicitly requested or materially helpful, use `builder-review.md` with `component set` as `{artifact_kind}` and governing specifications as `{sources}`; otherwise perform a thorough self-review. Consult the user only for unresolved consequential ownership or behavioral choices.

Run the structural validator when available, then verify semantic coverage; it cannot prove that a component actually implements the specified behavior. No `status` transitions, `parent_hashes` maintenance or downstream reapproval cascade.

## 5. Persist and hand off

Write complete component documents; report IDs, paths, coverage and blockers. Recommend optional `brain-design-implementation` when a code-aware technical design would help, or direct `brain-implement` when scope is settled and implementation is explicitly requested. Do not invoke `brain-update`, create tasks or edit production code automatically.
