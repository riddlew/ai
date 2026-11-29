# Implementation plan template

Follow the shared feature-document contract. `brain-design-implementation` owns the plan; `brain-implement` keeps execution evidence **outside** it in the feature's `execution.md`. Do not mix established binding design with mutable execution status.

```markdown
---
id: PLAN-001
kind: implementation-plan
parents: [CMP-001]
requirements: [SPEC-001#REQ-001]
depends_on: []
---
# <Component / functional area> — Implementation Plan

Design inspected at: <full HEAD SHA>

## Intended change and unchanged boundaries
- Change:
- Keep unchanged:

## Existing code and verified owners
| Existing file / component | Verified current behavior | Intended change | Why |
|---|---|---|---|

## Binding design constraints
- <established requirement or design choice; cite the actual user decision, ADR or source>

## Proposed structure, interfaces and call flow
<Important interfaces, state transitions, error paths, and interactions. Label examples Binding or Illustrative.>

## Method outlines (optional)
<Only when important or user-requested.>

## Behavioral increments and verification
1. <coherent behavior> — <SPEC-001#REQ-001 / SPEC-001#E1> — <verification boundary>

## Dependencies and assumptions
- <real prerequisite, unknown, or None>

## Open consequential decisions
- <question and affected scope, or None>
```

Keep stable IDs and actual governing parents. Write the complete design, check requirements and source interfaces, and consult only on unresolved consequential choices. Historical approval statuses and parent fingerprints are not maintained; for a material mid-implementation change, use a focused amendment when warranted. Plan files contain **no** `Review base`, mutable execution checklist, worktree, test-result ledger or task progress.
