# Feature document contract

This file is the **single reference** for the hierarchy produced by the Brain skills. Each stage narrows an intention without granting itself authority to change requirements or architecture.

## Structure and purpose

Within `.brain/features/NNN-<stub>/`:

| Level | Directory | Owns / answers |
|---|---|---|
| 1 — Brief | `01-brief/` | Why, agreed behavior, scope, success, established design/verification expectations; durable brainstorm handoff |
| 2 — Specifications | `02-specifications/` | What behavior and contracts must hold |
| 3 — Components | `03-components/` | Which functional pieces collectively satisfy the specifications |
| 4 — Implementation Plans | `04-implementation-plans/` | How to realize each component in the inspected codebase |
| 5 — Tasks | `05-tasks/` | Which concrete, verifiable actions carry out the plans |
| Execution (outside levels) | `execution.md` | Review base, evidence, rulings, checkpoints and deviations |

Other project brain material retains its purpose: root knowledge documents and optional `board/items/` linked by numbered feature and task ID; durable architectural decisions under `adrs/`; cross-session unresolved planning in `planning/`; reviews, source maps, branch pending changes, and domain knowledge. They are **not additional composition levels**.

Live status belongs to the linked item. Never replicate task definitions or use a status change to amend dependencies.

## Feature identity and allocation

Every feature directory has a unique three-digit number (001–999) followed by a lowercase hyphenated stub, e.g. `001-http-refactor`. Allocate the next number after the highest existing feature number, starting at 001. Use `brain-tool doc new --feature <stub>` to allocate on the first authorized document write (including an execution-only feature). A preview never reserves a number. Subsequent commands accept the exact full numbered directory name or an unambiguous stub. Use the resolved full name in saved paths, links and indexes. Reject an unknown explicit numbered name, ambiguous stub, duplicate feature number or unnumbered feature directory; do not guess or create a parallel directory. Never renumber, migrate or silently rename existing features. The separate `planning/` research workspace and per-feature BRF/SPEC/CMP/PLAN/TASK identifiers are unchanged. If the CLI is unavailable, apply the same rules manually within authorized write scope.

## Frontmatter (minimal YAML subset)

Every level document begins with metadata:

```yaml
---
id: CMP-002
kind: component
parents:
  - SPEC-001
requirements:
  - SPEC-001#REQ-003
  - SPEC-001#REQ-004
depends_on: []
---
```

- `id`: stable, unique **within this feature**, with prefix `BRF`, `SPEC`, `CMP`, `PLAN`, or `TASK` and three decimal digits (`SPEC-001`). Never reuse an ID. Use the feature path to distinguish IDs from other features.
- `kind`: `brief`, `specification`, `component`, `implementation-plan`, `task`, matching the containing numbered directory.
- `parents`: IDs of upstream documents that provide authority. A brief has `[]`. Direct/short workflows may skip intermediate levels; a parent must be at a **strictly higher** (earlier) level. No cross-feature parents; reference shared ADRs by path in the body.
  A specification with independently established requirements may have `parents: []` even if a separate brief exists within the same feature; earlier unrelated documents do not create an implicit parent. A component, plan or task may likewise have `parents: []` when no higher-level governing document exists. When a higher-level document governs its behavior, link it rather than inventing a parent.
- `requirements`: qualified requirements like `SPEC-001#REQ-003`. An `E1` example is addressed as `SPEC-001#E1`. Keep applicable references in downstream docs, and state explicitly when no behavior requirement applies.
- `depends_on`: IDs of prerequisite documents **of the same kind/level** (most useful for tasks); no self-dependencies or cycles. Use only genuine execution/production prerequisites, not mere preferred order.
- Optional `amends` and `supersedes` metadata identify a focused, durable change to an earlier document of the same kind. Example: `amends: [PLAN-001]` and `supersedes: [PLAN-001#dispatch-strategy]`. The referenced anchor must exist in the original; unrelated original decisions remain in force. Duplicate/conflicting supersession and amendment cycles are invalid. Do not generate amendments for trivial implementation details.
- Historical `status` and `parent_hashes` may remain in previously authored documents for compatibility. They are **not required, validated for approval, generated, or maintained** in the new workflow.
- Lists are YAML block sequences or `[]`. No custom YAML tags, anchors, aliases, or hidden metadata magic. IDs and reference values are bare strings.

For a brief, use `parents: []`, `requirements: []`, and `depends_on: []`. For a spec with a brief, use `parents: [BRF-001]` (or an equivalent block sequence); it declares requirements in its body. Components can have multiple specification parents. Plans can have multiple component parents when needed. Tasks can use one or multiple governing plan parents.

Document filenames are human-readable and may change; **IDs and explicit references are authoritative**. Task filenames may include ID for readability, e.g. `TASK-001-add-message-discriminator.md`.

## Behavioral identifiers and traceability

Specifications define `REQ-001`, `REQ-002`, etc., and numbered concrete examples `E1`, `E2`, etc. A requirement is scoped by its specification (`SPEC-001#REQ-001`), not global to the brain. Every downstream document includes the applicable requirement refs in metadata and names the relevant examples or verification evidence in its body. Do not duplicate entire specifications in components or tasks.

**Coverage check (optional):** When a populated downstream stage is being verified as complete, every in-scope established specification requirement for each participating specification should be attributed to that stage (unless a documented scope exclusion or deliberate bypass applies). Multiple descendants can satisfy one requirement, but overlapping ownership must be clear. A stage may be skipped entirely. The structural validator checks ID coverage when `--check-coverage` is explicitly requested, while semantic completeness still requires review. No document status or approval state is needed for this check.

A review should be able to trace a verified task back through its plan, component, specification and brief where those levels exist.

## Authority, amendments, and updates

- Brief/specification: user-established intent and observable behavior are normative. Applicable ADRs, `decisions.md` and explicitly designated authoritative sources govern their respective contracts.
- Component: functional decomposition and requirement coverage, not permission to introduce architecture or new behavior.
- Implementation plan: established technical design; binding choices come from the user's settled decisions. Clearly label illustrative signatures and implementation details.
- Task: executable work derived from applicable plans/requirements; a task may be used directly when higher-level documents do not exist.
- Execution record: facts and verification, not a competing normative specification.
- Moving from `brain-brainstorm` to `brain-write-plans` or implementation accepts already established decisions as the working basis; **no separate approval metadata or prompt** is necessary. This does not settle material open decisions or independently authorize production edits.
- A material revision should preserve IDs and update only affected scope; a focused `amends`/`supersedes` document is appropriate when the old decision needs durable, explicit supersession during implementation. No parent-hash invalidation or descendant reapproval cascade.
- If authoritative records conflict without explicit supersession, consult rather than guessing precedence. Evidence-based completion still requires actual code, tests and diff review.

## Producer ownership

| Path | Owner |
|---|---|
| `01-brief/` | `brain-brainstorm` (or user-authored material accepted as a brief) |
| `02-specifications/`, `03-components/`, `04-implementation-plans/`, `05-tasks/` | `brain-write-plans` (one producer; selective artifacts) |
| `execution.md` | `brain-implement` or `brain-pair-program` (shared history, never competing copies) |
| `.brain/adrs/` | `brain-brainstorm` or `brain-write-plans`, whichever first records an established decision (shared ADR authoring contract; never duplicate) |
| Root brain knowledge, `sources/`, `knowledge/`, `00_index.md` | `brain-update` (initialized by `brain-init`; indexes ADRs) |

An ADR is outside the five-level hierarchy; cite it by path in feature-document prose, never in `parents:` metadata. Record only established, durable architectural rationale under `brain-init/references/adr-authoring.md`; later explicit `brain-update` synchronizes its root/index references. `brain-update` may index and report problems with producer-owned files, not silently edit them. `brain-plan` owns its separate `planning/` records and calls the appropriate producer when the objective is ready.

## Concise, information-preserving writing

Brain authors follow `brain-init/references/compact-writing.md` for new and materially revised passages. Prefer compact, readable statements and stable references rather than repeated narrative. Preserve normative content, unique requirements/examples, decision authority, metadata, exact evidence and distinct history. **No arbitrary length target.** Routine producing skills do not rewrite unrelated historical records solely for style. Existing-file reformatting goes through opt-in `brain-compact` preview and the relevant owner. Editorial-only edits do not invalidate other documents or require reapproval.

## Proportionality

Do not generate filler documents or insist on passing through all five folders. Completed feature brainstorming produces the existing brief by default, unless documentation is explicitly declined or writing is not authorized. A brief can be the sole governing feature document for direct implementation in a fresh session; specifications, components, plans and tasks remain optional. Its success criteria and verification expectations guide implementation without inventing specification IDs. For a small, settled change that did not require brainstorming, direct implementation without any documents is valid. For a modest feature, spec → implementation plan → task can be valid. If a level is omitted, links point to the actual governing documents rather than fabricated placeholders. Avoid decomposition into individual lines of code; tasks should be coherent, independently verifiable actions.

## Structural validation (initial implementation)

Run from the repository root with Python 3.10+:

```bash
python skills/experimental_v6/brain-init/scripts/validate_feature_docs.py .brain/features --check-coverage
python -m unittest discover -s skills/experimental_v6/tests -p 'test_feature_document_contract.py'
```

The validator checks required metadata, document kinds, stable IDs, parent level ordering, same-level dependencies, cycles, qualified requirement references and focused amendment/supersession integrity. A feature folder may be absent before the first feature is documented; do not require empty placeholder directories. With `--check-coverage`, a populated stage is checked for coverage of all applicable declared specification requirements; missing or intentionally excluded stages are not invented. Skipped stages are permitted. These are structural checks only; human/agent review remains necessary for semantic coverage and correctness. The tests are authored; runtime execution in a checked-out repository remains pending.
