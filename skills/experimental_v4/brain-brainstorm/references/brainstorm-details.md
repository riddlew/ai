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
