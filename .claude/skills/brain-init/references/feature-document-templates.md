# Feature document templates

Use the smallest relevant template. Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md`: use concise, self-contained statements, stable cross-references, exact evidence and non-redundant headings. A one-line fact is preferable to a paragraph when meaning is unchanged. Do not add inline YAML comments to list values. Keep YAML metadata consistent with `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`; IDs in this file are **illustrative**, not reservations.

## 01 — Brief (`01-brief/brief.md`)

```markdown
---
id: BRF-001
kind: brief
parents: []
requirements: []
depends_on: []
---
# <Feature>: Brief

## Problem and motivation
## Desired outcome
## Scope and non-goals
## Known constraints and established decisions
## Success criteria
## Verification expectations
## Relevant source and Brain references
## Open decisions and deferred details
```

For a reusable knowledge candidate, include a short statement of the constraint, its scope, source and verification gaps under the existing constraints or references. Link facts already documented. Omit this when there is no candidate.

The brief is the default durable output of completed feature brainstorming and must stand alone as a handoff to a fresh implementation session. Record agreed requirements and concrete observable success, failure and boundary criteria; include unchanged behavior and exclusions, binding design choices and concise rationale, applicable ADRs, constraints, settled testing expectations (expected outcomes, levels/techniques and important gaps), and verified source paths/symbols with inspected revision when available. When brainstorming involved a material experiment, include its hypothesis, method/context, actual results or why not run, limitations and decision impact with relevant evidence/decisions; keep unresolved uncertainty explicit. Observations inform established choices but are not binding requirements or final implementation verification. Use existing sections; no separate experiment artifact is required. Separate tentative implementation ideas, nonblocking deferred details and unresolved consequential decisions. State when no blocking decisions remain. Keep this proportional: do not manufacture requirements, duplicate an ADR, assign specification requirement IDs, write speculative code-level plans, or add approval metadata. No new document type is needed.

## 02 — Specification (`02-specifications/<slug>.md`)

```markdown
---
id: SPEC-001
kind: specification
parents: [BRF-001]
requirements: []
depends_on: []
---
# <Feature area>: Specification

## Purpose and scope
## Requirements and invariants
- REQ-001: <normative behavior>
- REQ-002: <normative failure or boundary behavior>

## Concrete examples
- E1: Given <state>, when <action>, then <exact result>.
- E2: Given <failure input>, when <action>, then <exact result>.

## Contracts and affected systems
## Verification strategy
## Open decisions and exclusions
```

When useful, the existing Verification strategy section links requirements/examples to scenarios, independent expected outcomes, test levels/techniques and material coverage exclusions. Use the agreed `brain-test` planning strategy, not a new document kind. The implementation plan carries concrete fixtures, environments, execution cadence and risk-proportionate effectiveness checks; tasks reference applicable evidence. Actual run results belong in execution history.

The specification *declares* its own requirements in the body; the `requirements` metadata lists externally governing requirements only when appropriate, otherwise `[]`.

## 03 — Component (`03-components/<slug>.md`)

```markdown
---
id: CMP-001
kind: component
parents: [SPEC-001]
requirements: [SPEC-001#REQ-001]
depends_on: []
---
# <Functional responsibility>

## Responsibility and outcome
## Governing requirements and examples
## In-scope behavior and boundaries
## Interactions with other components
## Unresolved decisions
## Component acceptance / verification
```

A component is a **behavioral boundary**, not necessarily a class, module, service, or framework component.

## 04 — Implementation plan (`04-implementation-plans/<slug>.md`)

```markdown
---
id: PLAN-001
kind: implementation-plan
parents: [CMP-001]
requirements: [SPEC-001#REQ-001]
depends_on: []
---
# <Component>: Implementation Plan

Design inspected at: <full HEAD SHA>

## Intended changes and unchanged boundaries
## Existing code and verified owners
## Binding design constraints and sources
## Proposed files, interfaces, and data/control flow
## Failure paths, compatibility, and risks
## Verification strategy
## Assumptions and blockers
```

Keep binding vs illustrative implementation choices distinct. Do not store mutable execution progress here. When a material prior design decision changes, create a narrowly scoped amendment if warranted, using `amends: [PLAN-001]` and `supersedes: [PLAN-001#stable-anchor]`; the anchor must exist in the original plan.

## 05 — Task (`05-tasks/TASK-001-<slug>.md`)

```markdown
---
id: TASK-001
kind: task
parents: [PLAN-001]
requirements: [SPEC-001#REQ-001]
depends_on: []
---
# <Concrete task>

## Action and implementation context
## Expected behavior / result
## Applicable design constraints
## Acceptance criteria and examples
## Verification
```

Small task does **not** mean a separate file per method or test assertion. Prefer a coherent independently verifiable increment.

## Execution (`execution.md`)

```markdown
# <Feature>: Execution

Review base: <commit before any feature code edits>
Branch: <branch name>
Workspace: <path / main checkout>
Collaboration mode: collaborative
Execution mode: inline

Pre-existing local changes: <verified baseline before edits>
Detailed evidence: <revision and diff scope, optional board item ID>

## Design deviations
## Verification evidence (command, outcome, revision)
## Rulings and deferred issues
- **<date> · <actor> · <increment>:** Decision: <exact ruling>; effect: <scope or exception>; basis: <established source/evidence>.
## Review focus and checkpoint history
- <increment> · <date> · <status>: <verified command/outcome/revision; material decision if observed>.
```

Execution status does not alter a task's governing definition. Revalidate the repository on every resumed session.
