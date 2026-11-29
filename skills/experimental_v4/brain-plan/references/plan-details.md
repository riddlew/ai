# Multi-session planning reference (v4)

Use only when work spans independently meaningful research/decision prerequisites across sessions. A single clear feature can be brainstormed and implemented without this skill. Keep a short planning index and only the tickets useful for continuity. Tickets may be research, user decisions, prototypes or prerequisites; do not create implementation bureaucracy.

Investigate facts yourself, respect actual dependencies, and consult only unresolved consequential choices. Record evidence, outcome, uncertainty and the next unblocked question. A ticket may have a working state to track progress, but this is NOT document approval metadata. Do not require a separate approval message or automatic `brain-update`.

Planning itself does not authorize product code changes. Use optional concise handoff when switching models or sessions. Respect existing authoritative decisions and source provenance.

## Multi-session uncertainty and investigation discipline

Only use durable planning tickets for genuinely dependent research/design work. Start with the decision that gates implementation and identify factual prerequisites, their owners and evidence sources. Separate investigations answerable from repository/tests/original manuals from consequential user decisions. A research ticket should capture a specific question, current evidence, a bounded diagnostic/research action, observed result, remaining uncertainty and which dependent decision it unblocks. Avoid plans consisting of generic phases without testable findings.

When investigation exposes a conflict, record exact competing source/decision references and its impact; do not prefer latest modification time. For high-risk protocols, schemas, concurrency and security, seek original authoritative semantics, negative cases and migration/rollback constraints. Reuse existing decisions and share only compact continuity notes. Tickets track research progress rather than document approvals, and do not authorize code edits or automatic brain-update.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Detailed workflow — brain-plan

**Open only for conditional branches described by SKILL.md.** The original full procedure is preserved below; current primary skill and policy govern where both discuss the same rule.


# Plan Feature

**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.


## Boundaries

- **Plan, do not implement.** Bounded investigations, prerequisite tasks, and minimal prototypes are permitted planning work. None of them, nor completed planning, authorizes implementing the final objective.
- **Planning state is not implementation state.** Do not create feature implementation plans, executable tasks, or implementation checklists here. `brain-design-implementation` owns feature-level `04-implementation-plans/`, `brain-write-tasks` owns `05-tasks/`, and `brain-implement` separately owns `execution.md`. The planning directory remains the record of planning decisions.

## Start

1. Establish the **final objective** and known exclusions.
2. Inspect project context as needed to separate known facts from open decisions.
3. Before creating planning tickets, survey the major in-scope uncertainties breadth-first: consequential user decisions, facts to investigate, prototype questions, and prerequisites. Capture questions that can be stated precisely as tickets and less-defined areas under Open Areas. Do not deeply resolve each question during this initial survey.
4. Decide whether the effort warrants multi-session planning. If it can be resolved in one session, do not create a planning directory; use `brain-brainstorm` or `brain-write-spec` instead, without interrupting a straightforward authorized task to ask.

Otherwise create `.brain/planning/<feature-stub>/` with a concise, stable stub:

```text
.brain/planning/<feature-stub>/
├── INDEX.md
└── <NNN>-<ticket-slug>.md
```

## INDEX.md

## Planning tickets

Create a ticket when a **real, consequential** question or prerequisite can be stated precisely, even if blocked. Do not create tickets for speculative capabilities or routine implementation details.

Each ticket represents one decision, investigation, prototype question, or prerequisite; fits in one large agent session; and records its evidence, options or work, and eventual resolution. Use numbered filenames such as `001-permission-model.md`, `002-expiry-semantics.md`, `003-share-dialog-prototype.md`.

Required frontmatter:

```yaml
---
ticket-tag: consult
status: unresolved
depends-on: []
---
```

**Tags:**

- `research` — investigate project-local or external facts needed for later decisions.
- `prototype` — build the smallest artifact needed to assess a concrete behavior or appearance.
- `consult` — resolve a bounded consequential decision with the user; the default when judgment is required.
- `task` — prerequisite work that makes a later decision possible, never implementation of the objective.

**Status:** `unresolved`, `resolved`, or `excluded`.

**Dependencies:** list prerequisite ticket identifiers in `depends-on`. A ticket is actionable only when it is `unresolved` and all its dependencies are `resolved`. Blocked tickets stay in the plan; never fabricate answers to unblock them.

## Resolve tickets


- **Prototype:** produce only the minimum artifact needed to answer the question, present it for evaluation, and record the feedback and decision. It stays unresolved until evaluation is complete.
- **Task:** perform only the prerequisite work and record its result and implications.

After resolving a ticket:

2. Mark it `resolved`.
3. Add a short linked summary under **Resolved Tickets** in `INDEX.md`.
4. Reevaluate downstream dependencies and open areas.


## Continue an existing plan

Treat the planning directory as authoritative; do not reconstruct decisions from memory.

1. Read `INDEX.md`.
2. Take the user's selected ticket, or else the lowest-numbered actionable ticket.
3. Read that ticket and only the context its dependencies require.
4. Resolve it by tag, using the one-non-research-ticket default unless the user authorizes more.
5. Update the ticket, `INDEX.md`, dependencies, and open areas.
6. Create, change, exclude, or remove tickets only when new evidence or user decisions justify it.

## Evolve the plan

Move an open area into tickets once it can be stated as a meaningful ticket, and remove its open-area note. When a decision makes future work unnecessary, exclude or remove that work.


## Hand off to the hierarchical feature workflow

Review unresolved tickets and Open Areas before handoff; resolve every consequential decision that blocks an unambiguous requirement. Record a feature brief through `brain-brainstorm` when appropriate, then invoke `brain-write-spec` for established behavior, `brain-decompose-feature` for meaningful functional boundaries, `brain-design-implementation` for code-aware implementation plans, and `brain-write-tasks` for executable tasks when task decomposition adds value. A simple settled change may skip unnecessary levels. Planning tickets in `.brain/planning/` remain investigation/decision records, never executable tasks. Do not authorize implementation merely because planning concluded.
