# Brainstorming details (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

**Preserve interactive, evidence-based brainstorming.** Brainstorming is not a specification-writing or code-editing authorization.

## Discovery and decision table

Read relevant project guidance, authoritative user decisions, source, interfaces and tests. Maintain a small table of `Established`, `Investigate`, `User decision`, `Deferred`. Confirm discoverable facts from code rather than interrogating the user. Ask the smallest useful set of dependency-ordered consequential questions (often 1–3), showing viable alternatives, tradeoffs and a recommendation.

Use lenses when relevant: behavior/observability, architectural ownership, API/wire contracts, data lifecycle, failure handling, security, concurrency, boundary compatibility and preservation of existing behavior. Do not invent speculative requirements or insist on every lens for simple changes.

## Design conversation

Let the user describe intended code structure and patterns if they care. Distinguish explicitly established binding preferences from tentative ideas and local implementation discretion. Identify concrete examples, failure and compatibility behavior, non-goals and meaningful unknowns. Discuss until the user settles the direction; confirmation of direction is **not a document approval status transition**.

## Result

Give a concise summary: intended outcome, changed and preserved behavior, agreed technical constraints, remaining questions, known dependencies and recommended action. The user may immediately invoke `brain-implement` without a spec, plan, tasks, approval or `brain-update`. No additional skill invocation is required.

For a new feature needing cross-session continuity, optionally save a brief/minimal authoritative decision record or `handoff.md` with references to existing decisions; avoid duplicated requirements. For an existing feature, directly update narrowly affected spec/plan sections when safe; for material mid-implementation changes, prefer a focused amendment with explicit supersession.

Only show a visual companion when helpful and requested/appropriate. Use source evidence; do not call `brain-update` or edit production code automatically.

## Complex decision analysis (load for substantial or high-risk work)

For each material design issue maintain a concise, evolving decision table: ID, question, classification (Established / Investigate / User decision / Deferred), prerequisites, evidence and disposition. "Established" requires an actual user choice or existing authoritative requirement; "Investigate" requires examination of code, tests, configurations or original technical sources; "Deferred" applies only to reversible internal implementation details. Do not label observable semantics or intentionally user-selected code structure as Deferred.

Begin with the existing owners, lifecycle, callers, downstream dependencies and tests. For an affected behavior identify invocation/defaults, successful result, failure and partial-failure behavior, boundary values (empty, duplicates, limits), concurrency or persistence effects, and behavior outside scope that must remain unchanged. For a network/data contract include wire format, error handling, versions, interoperability and recovery. Read the corresponding architecture/data/contracts/failure lenses when those concerns arise; do not apply unrelated lenses as ceremony.

For each unresolved consequential decision:
1. Investigate factual prerequisites before questioning the user, citing relevant source paths/lines or an authoritative source section.
2. Compare preserving existing responsibility/ownership with the smallest viable different approach; consider other genuinely distinct alternatives only when they satisfy the established requirements.
3. State the forces and tradeoffs: correctness, failure behavior, compatibility, complexity, maintenance and reversibility.
4. Ask dependency-ordered questions in small useful groups (typically one to three), recommend an option based on evidence and await the answer. A recommendation is not a decision.
5. Update the table after answers, checking for newly revealed dependent decisions or contradictions. Do not invent a non-goal or make a speculative extension point into a requirement.

**Output contract for downstream skills:** record the changed and explicitly preserved observable behavior; actual user non-goals (if any); binding design preferences and their reasons; concrete verified facts and references; unresolved consequential questions; deferred local details. A spec can derive stable requirements/examples from this without re-asking settled choices. A user moving to the next skill establishes intent to use the settled direction without any separate document approval state. Do not treat unanswered or merely suggested options as settled. If the next session will lack the conversation, preserve those decisions in one minimal authoritative record or references in a handoff; a handoff does not supersede authoritative documents.

---

## Detailed engineering procedure (retained from the original v4)

The procedures below supply concrete evidence, failure, edge-case and implementation guidance. They do not restore approval statuses, mandatory documents, repeated `brain-update` calls, per-increment approval pauses or execution-mode prompts. Established decisions and the current project policy take precedence.

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Brainstorm


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read core decisions, applicable feature plans, related technical documents and authoritative sources. Search by behavior and source paths, follow links and broaden when uncertain. The old mandatory context-map/full-root instruction is superseded.

Help the user settle a sound direction. Investigate facts yourself, recommend, and let the user decide consequential choices (`CLAUDE.local.md`). Do not implement or change production code while brainstorming.

## 1. Map the decision space

Establish the objective, the relevant existing behavior, and decisions the user has already made. Use code, tests, documentation, the `.brain` root files, and ADRs in `.brain/adrs/` to answer factual questions.

Track every question in a decision table:

| ID | Decision | Status | Depends on | Resolution |
|---|---|---|---|---|
| D1 | Who owns the outbound connection | Investigate | — | — |
| D2 | Behavior when the connection drops mid-send | User decision | D1 | — |

Statuses:

- **Established** — decided by the user or an applicable project record. Resolution states the choice, its essential rationale, and its source.
- **Investigate** — a fact answerable from the repository, documentation, tooling, or an experiment.
- **User decision** — a consequential choice about requirements, behavior, tradeoffs, or architecture.
- **Deferred** — an internal detail no user of the software can observe, left to implementation.

Mark assumptions as unverified until investigated or accepted. Do not convert your own preferences into requirements.

## 2. Decide which questions matter

A question is a **User decision** when its answer could materially change:

- anything a user of the software can observe: names, arguments, defaults, output, messages, exit codes, ordering, limits, and edge cases;
- required behavior, scope, user experience, or failure semantics;
- component responsibilities, ownership, or lifecycle;
- state management, concurrency, persistence, or public contracts;
- dependencies, deployment, or other hard-to-reverse choices;
- substantial implementation complexity or maintenance obligations.

A proposal to introduce a manager, service, layer, or other component that takes over an existing responsibility is an architectural decision, not a routine detail.

Normally mark internal method boundaries, code names, and local helpers as **Deferred**. **Exception:** when the user deliberately specifies a design pattern, component responsibility, interface, method signature, or code structure, investigate its fit and record the confirmed preference as **Established** rather than discarding it as an implementation detail. A user may also ask to jointly design these details; do not insist they are deferred. Don't raise speculative extension points. Scope comes from the user: ask about a scope edge rather than stating a non-goal they didn't give.

### Cover material behavior

For every **new or materially changed observable behavior**, consider invocation and defaults, success results, applicable failures and unchanged state, boundaries (including empty, duplicates, and limits), and regressions in shared code. Record unresolved consequential choices in the decision table; group cases governed by the same decision instead of asking one question per edge case.


### User-directed implementation design


## 3. Investigate facts yourself

Resolve **Investigate** rows from source, tests, configuration, documentation, and tools. Do not ask the user what the repository can answer ("Which component owns the connection?"); you may ask whether they want to *change* it. Facts can eliminate options but do not settle subjective tradeoffs. If an investigation is blocked, say what is unknown and why.

## 4. Generate options

For each **User decision** whose dependencies are resolved:

1. Load the lens for each area the decision touches, from `${CLAUDE_SKILL_DIR}/lenses/`:
   - `${CLAUDE_SKILL_DIR}/lenses/architecture.md` — ownership, lifecycle, dependency direction, reversibility
   - `${CLAUDE_SKILL_DIR}/lenses/data.md` — schema, migration, consistency, idempotency
   - `${CLAUDE_SKILL_DIR}/lenses/contracts.md` — API versioning, error contracts, compatibility
   - `${CLAUDE_SKILL_DIR}/lenses/failure.md` — retries, partial failure, concurrency

   Load none when no lens fits.
2. State the forces: the requirements and constraints any option must satisfy, and the evidence the lens directs you to gather.
3. Evaluate **preserving the current design** against those forces. Include it as an option when viable; otherwise state explicitly which requirement it cannot satisfy.
4. Add only genuinely different alternatives. Drop variants of the same idea and options that fail a stated force.

## 5. Ask in dependency order

Ask one to three independent questions whose prerequisites are resolved, starting with the decisions that carry the most risk or unblock the most work. Never ask a dependent question before its prerequisite. Batch more only if the user asks.

For each question:

1. Number and title it to match its decision-table ID.
2. Explain why it matters now and what evidence is known.
3. Present the options, with the complexity or risk each introduces.
4. Give a provisional recommendation grounded in the requirements and forces.
5. Wait for the user's choice before marking it **Established**.

Example:

**D1 — Connection ownership**

The session currently owns the service connection (`src/session.py:42`). New communication could stay in `Session`, or ownership could move to a separate manager. A manager adds another lifecycle boundary; I found no current requirement for connection lifetime to differ from session lifetime.

- **A. Extend `Session`** — fewer moving parts; existing ownership preserved.
- **B. Introduce a connection manager** — justified only if connections must outlive or be shared across sessions.

**Recommended:** A, based on current evidence. Do you want to keep session ownership?


### Visual companion

When the next **User decision** you will ask is about something the user will look at, offer a browser tab before you present its options. That means a screen or page layout, or a visual design, where the options would look different from each other. Requirements, behavior, scope, tradeoffs, ownership, and text or data formats a code block can show stay in text.

- Make the offer a message of its own, with nothing else in it: "This might be easier if I show you. Want me to open a browser tab with some mockups?" Other ready questions wait a turn.
- Offer it only if `node --version` works.
- Start nothing and write nothing before the user accepts. If they decline, stay in text and don't offer again unless they raise it.
- If they accept, read `${CLAUDE_SKILL_DIR}/references/visual-companion.md` and follow it.
- Record what they choose in the decision table, like any other answer.
- Stop the server when the browser is no longer needed, and at the latest when you confirm the direction (§7).

## 6. Update after each answer

Update the table: an answer may resolve or eliminate decisions, add new ones, or contradict an assumption. If the user's choice appears technically unsound, explain the concrete concern and alternatives; do not substitute your preferred design.

Publish the decision table **at most once per response**, and only when something changed since the last published table. Show the rows that changed.

Before treating the decision table as complete, recheck the objective, established decisions, and in-scope behavior for overlooked consequential downstream decisions, ambiguous domain terms, contradictions, and failure cases. Add any new questions to the table and continue in dependency order. Do not expand into speculative requirements or routine implementation details.

When every row is **Established** or **Deferred**, ask: "Is there anything else about how this should behave, or should I write up the direction?" Keep asking until the user says to write it up. If the user tells you to stop earlier, stop: each unanswered question stays an open decision, never a default. Don't settle **Deferred** details or hypothetical future requirements.

## 7. Confirm the direction

Present the final summary in this format, which `brain-write-spec` consumes:


Ask the user to confirm the direction, including each **Unchanged** and **Assumptions** line, before treating it as established. If it was already confirmed in the discussion, do not ask again. Do not begin implementation without authorization.
