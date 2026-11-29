# Optional specification details (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

Use when a durable behavioral contract helps implementation, verification or session continuity; direct `brain-implement` is valid without it. Read established user decisions, authoritative technical sources, relevant current behavior, callers and tests. Separate required observable results from existing implementation facts and optional technical choices.

Define compact, stable `REQ-001`, `REQ-002`, etc., and concrete `E1`, `E2` examples for normal, edge, failure, compatibility and unchanged behavior. Each example identifies given state/input, action and expected observable output. Specify exclusions and meaningful verification, not unnecessary code architecture. Preserve stable IDs in edits.

Write new `02-specifications/` files through `brain-tool doc new --kind specification` when useful. No approval-state metadata or parent hashes. For established changes to an existing feature before implementation, update only affected sections. For a material mid-implementation change, prefer a focused amendment with `amends` and `supersedes` pointing to the exact original requirement anchor. Do not require reapproval of unrelated documents.

Never automatically invoke `brain-update`. Ask the user only for unresolved consequential behavioral decisions, not for administrative approval of the document.

## Evidence-to-requirement method (substantial and high-risk specifications)

Classify each input as **established decision**, **verified repository fact**, **open consequential decision**, or **implementation discretion**. Current code establishes present behavior, not necessarily desired behavior. Reuse the canonical terms, existing user decisions, applicable ADRs and authoritative source documents; preserve stable IDs when editing and do not fabricate a new service/ownership boundary. When the user moves from brainstorming into specification writing, the *settled decisions* carry forward without separate status approval; unresolved choices do not.

Write general rules/invariants before examples. Give every normative behavior, limit, ordering rule, failure guarantee, permission boundary or compatibility obligation a stable REQ ID. Use concrete E-numbered examples with given starting state/input, action and exact observable outcome, including relevant normal, empty/limit/duplicate, invalid/unauthorized, conflict/partial failure and unchanged behavior cases. The examples are not a substitute for general invariants; derive expected results from decisions and authoritative contracts, not simply the current implementation. Do not invent an expected result when it depends on an open user decision.

**Verification mapping:** map each applicable requirement and each example to a meaningful existing test boundary (unit/integration/protocol/compatibility/system). State what is observable and what remains unverified. For high-risk contracts, include relevant negative and regression cases: authorization isolation, concurrency ordering/idempotency, persistence/migration behavior, exact wire bytes/field formats, error semantics, version interoperability and resource cleanup. Avoid creating a new testing layer merely to satisfy a document convention.

**Quality check before finishing:**
1. Every required behavior and material failure path has a testable example or an explicit unresolved decision.
2. Every example has a traceable governing requirement and a proposed verification boundary; identifiers are unique and stable.
3. Current implementation facts are separated from desired rules, and any authoritative source/version/section is identified.
4. Exclusions reflect only actual user choices. Explicitly preserved surrounding behavior is visible.
5. No example silently settles an unresolved decision, and no requirement conflicts with a governing source or amendment.

For a complex specification, review it from the perspective of a future implementer: could they implement and test without inventing behavior? Use a builder-style self-review or an explicitly requested reviewer, never a mandatory approval step or default subagent. Write to the owning specification file, update relevant references without unrelated rewrites, and never call brain-update automatically. If an implementation-stage change replaces a specific established behavior, use a focused, anchored amendment only when the durable information warrants one.

---

## Detailed engineering procedure (retained from the original v4)

The procedures below supply concrete evidence, failure, edge-case and implementation guidance. They do not restore approval statuses, mandatory documents, repeated `brain-update` calls, per-increment approval pauses or execution-mode prompts. Established decisions and the current project policy take precedence.

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Write Spec


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.


Do not conduct a new requirements interview (the bounded builder-review questions in §5 are the only exception) or reopen settled choices. If a consequential gap remains, record it under Open Decisions; do not decide it to make the spec look complete.

## 1. Gather the evidence

Use, as relevant:

- the current conversation and referenced material, including a `brain-brainstorm` final summary;
- existing implementation, callers, and tests;
- `.brain/glossary.md` and `.brain/03_architecture.md`;
- applicable ADRs under `.brain/adrs/`;
- established public system boundaries.

Classify everything as:

2. **Repository facts** — what the code does today; evidence, not the desired design.
3. **Open decisions** — choices requiring the user's judgment.


## 2. Write behavior, invariants, and examples

State the **general rules** first: invariants, constraints, limits, ordering, and guarantees that hold for all inputs.

Give each normative requirement or invariant a stable ID (`REQ-001`, `REQ-002`, ...), preserving IDs across revisions. Then write **concrete examples** for each required behavior: a specific starting state or input and the exact expected outcome. Cover the main path and the key failure paths that apply (invalid input, missing or denied access, conflicts, partial failure, limits).

- Examples illustrate; they are not exhaustive. The general rules define behavior between examples.
- If an expected outcome depends on a choice nobody has made, do not write the example. Add the case to Open Decisions.
- Use concrete values. Number examples across the spec (`E1`, `E2`, …) so tasks and tests can reference them.

## 3. Define the verification strategy

Prefer existing high-level test boundaries and patterns. Add a new boundary only when existing ones cannot verify the behavior, and keep the number of distinct boundaries small. State which examples each boundary verifies. If testing would require a consequential architectural change, record it as an open decision.

## 4. Write the file

Store specifications in `.brain/features/<feature-slug>/02-specifications/<spec-slug>.md`, one file per coherent behavior area. Use unused stable `SPEC-<NNN>` IDs and the feature-document metadata contract:


```markdown
# <Feature Area>: Specification
## Problem and desired outcome
## Requirements and invariants
- REQ-001: <normative behavior>
## Examples
- E1: Given <state>, when <action>, then <expected outcome>.
## Technical Decisions
## Verification Strategy
## Open Decisions
## Exclusions
```


### Technical Decisions


### Open Decisions

For each gap state what is unknown, why implementation depends on it, the plausible choices if known, and that it requires the user's decision. Mark the affected scope **not implementation-ready**; independent, fully specified scope remains implementable.

## 5. Check and review

Do these in order, after the file is written.

1. **Self-check.** Fix the file until:
   - no Example settles an open choice;
   - terms match `.brain/glossary.md`;
   - Example IDs are unique;
   - the Verification Strategy names a test boundary for every Example.
2. **Builder review.** Follow `${CLAUDE_SKILL_DIR}/../brain-review-code/references/builder-review.md`, with `spec` as `{artifact_kind}`. `{sources}` is "none: the spec must stand alone".
3. **Resolve genuine gaps.** Ask only if a consequential behavior choice is unresolved after source investigation and reviewing the written examples. Record unanswered questions explicitly under Open Decisions; do not require another approval or routine follow-up interview.
4. **Structural revision.** A later user revision that makes the spec gain or lose behaviors gets one more review. Applying the step-3 answers never does, even when they add Examples.

## 6. Finish


Report the created or updated path, whether open decisions block implementation, and the `Builder review:` line.

## Boundaries
