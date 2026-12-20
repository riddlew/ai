# Detailed workflow — brain-brainstorm

**Read only for the cases linked from SKILL.md.** This reference preserves the pre-simplification guidance; the current primary skill and central policy control where wording overlaps.


# Brainstorm

**Mechanical brief creation:** At the conclusion of feature brainstorming, unless documentation is explicitly declined or writing is unauthorized, use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --kind brief` to allocate its path, stable ID and complete Markdown template. Supply the resolved Brain/feature and authorized root; preview before applying. You must populate the actual brief with established decisions, scope, success criteria and open questions; scaffolding alone is not the deliverable. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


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

Use current code and tests (`file:line`) to establish existing behavior. Preserve behavior outside the authorized change unless the user chooses otherwise; do not ask the user to reapprove established or unaffected behavior. Flag any adjacent behavior that the proposed change would materially alter. The code establishes what is, not what should be.

### User-directed implementation design

Give the user room to describe **how they want the code to work**: ownership, patterns to use or avoid, existing classes to extend, data flow, and important signatures or method outlines. Ask for these preferences when they materially affect the proposed architecture, but never require the user to specify details they do not care about. Start with the user's preferred design; assess it against actual code, requirements, correctness, and maintenance cost, and explain concrete concerns instead of silently replacing it. Distinguish **binding established preferences** from tentative ideas and illustrative examples. More detailed code design may be explored later through `/brain-write-plans`.

## 3. Investigate facts yourself

Resolve **Investigate** rows from source, tests, configuration, documentation, and tools. Do not ask the user what the repository can answer ("Which component owns the connection?"); you may ask whether they want to *change* it. Facts can eliminate options but do not settle subjective tradeoffs. If an investigation is blocked, say what is unknown and why.

### Conditional experimentation loop

Use this within Investigate rows, or to inform a consequential User decision before recommending an option. Do not create a separate skill, approval-only stage or planning ticket for an ordinary single-session experiment.

1. **Screen:** First use existing evidence, including actual source, documentation, tests and applicable prior findings. Recommend an experiment when the remaining uncertainty could materially change a choice and obtaining evidence costs less than the likely rework or risk. Examples: competing approaches with uncertain tradeoffs, unknown dependency or protocol behavior, performance or scalability assumptions, costly-to-reverse architecture, or an ambiguous UX/requirement best clarified with user feedback. Skip for well-understood changes, preferences that cannot be decided empirically, or low-value experiments. Reassess after new decisions or contradictory evidence.
2. **Design:** State a testable hypothesis or question, the alternatives/baseline if relevant, a discriminating outcome (criteria that would support, reject or leave the hypothesis uncertain), the smallest method, representative inputs and a time box or work budget. Compare on equal terms; choose measures and thresholds before running when feasible. Avoid guessing binding product targets; ask the user when a threshold is itself an unresolved consequential preference. Prefer inspecting existing evidence or running safe existing tests first, then targeted probes, small benchmarks, throwaway prototypes or mockups. Do not build the feature to learn whether it is worth building.
3. **Authorize and isolate:** Report the proposed experiment and why it matters. Routine permitted investigations and safe existing tests/probes may run inline; obtain explicit authorization for creating or executing a new disposable prototype and any otherwise unauthorized action (including extra cost, external access, dependencies, or side effects). Honor an explicit request to experiment within its granted scope; do not ask again unnecessarily. Use an authorized scratch location outside tracked project paths, synthetic or authorized test data, and an isolated environment; no production code or tracked test/config edits, no Git changes, and no live service/data mutation. Do not install dependencies, persist experimental code, bypass denied access, or use a worktree or copy to evade permission limits. Clean up only experiment-owned artifacts when permitted; never remove pre-existing user material. Existing optional visual-companion consent rules still apply. Automatic read-only context rehearsal cannot execute experiments, write scratch code or run tests; use the main session by default and preserve explicit subagent opt-in.
4. **Learn and iterate:** Record what actually ran (source revision, command/method, relevant inputs/environment), observations and limitations. Distinguish measured evidence from inference, hypothetical results, and user feedback; an inconclusive or failed experiment is not proof for either option. Compare against the criteria, revise the recommendation or eliminate options, update the decision table and consult the user for consequential choices. Repeat only if a further bounded experiment is likely to change a material decision; stop when the evidence is sufficient, the budget is exhausted, the user declines, or the result is blocked. State residual uncertainty and any blocker; never fabricate a result or convert a tentative preference into an agreed requirement. If remaining investigation truly needs multiple sessions, recommend `brain-plan` without starting it.
5. **Carry forward:** Summarize the hypothesis, method/context, actual results (including not run or inconclusive), limitations, decision impact and remaining uncertainty in the final direction and, when written, the existing brief under relevant evidence/decisions and open decisions. Link applicable existing evidence; do not add an experiment document, update root `spikes.md`, or duplicate normative requirements. For no-write/no-Brain cases, keep the summary in the copy-ready handoff. Use results to inform specs/design and later verification, but a successful prototype is not verification of the final implementation or permission to promote prototype code. User-approved decisions remain the authority.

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

Never phrase a recommendation, common pattern, or inferred intention as an established user decision.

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

Present the final summary in this format, which `brain-write-plans` consumes:

```markdown
## Direction: <feature>

**Behavior and scope:** <intended behavior and what is in scope>
**Non-goals:** <exclusions the user stated, or "None stated">

### Changes

- <behavior>: <current behavior with `file:line`, or "new"> → <new behavior>. Why: <the user's reason, or the requirement it serves>

**Unchanged (confirm only if affected):** <materially affected existing behaviors that the direction explicitly preserves, or "None">
**Assumptions (confirm):** <everything in this direction the user didn't answer, or "None">

### Decisions

| ID | Decision | Status | Depends on | Resolution |
|---|---|---|---|---|
<every row>

**Relevant facts:** <existing responsibilities and constraints, with locations>
**Experimental evidence (if material):** <hypothesis, method/context, actual findings or not run, limitations, impact on decisions and remaining uncertainty>
**Blocking open decisions:** <User decision rows that block the next stage, or "None">
**Established design preferences:** <explicitly confirmed patterns, owners, interfaces, structures, or "None">
**Tentative implementation ideas:** <ideas discussed but not established, or "None">
**Deferred to implementation:** <Deferred rows only, or "None"; anything observable the user didn't answer goes under Assumptions>
```

Ask the user to confirm the direction, including each **Unchanged** and **Assumptions** line, before treating it as established. If it was already confirmed in the discussion, do not ask again. Do not begin implementation without authorization.

Once the user has established the feature direction and is concluding the brainstorming, write the brief by default at `.brain/features/NNN-<stub>/01-brief/brief.md` using the complete template in `feature-document-templates.md`. No separate write-up request is required. Preserve the objective, motivation, agreed behavior, in-scope and unchanged behavior, non-goals, observable success/failure criteria, binding design preferences and rationale, constraints, source evidence (paths/symbols and inspected revision when available), settled testing expectations and unresolved consequential decisions. Keep proposed ideas distinct from established decisions; do not invent missing requirements. Keep stable `BRF-<NNN>` IDs on revision. Do not create an empty placeholder or require a separate approval transition. An explicitly declined document, ordinary exploratory discussion, or direct implementation without brainstorming does not require a brief. If a Brain is absent or writes are not authorized, provide a self-contained handoff in conversation and report that the file was not saved; never bypass write boundaries. Evaluate any established architectural decision against `../brain-init/references/adr-authoring.md`: write one ADR when warranted and authorized, or link an existing ADR. Do not duplicate a decision in another ADR, or create an accepted record for a pending user decision. If written, report its path and reference it in the brief when present; leave root indexing to `brain-update`.

The verified saved brief is the durable handoff to `brain-write-plans` or directly to `brain-implement`, including a fresh session using another model. Return its actual path and `Next: /brain-implement <actual-numbered-feature>` for a settled feature with no useful additional planning. If substantive planning would reduce risk, recommend `/brain-write-plans <actual-numbered-feature>` with the concrete reason; if a consequential decision remains unresolved, identify the blocker rather than recommending implementation of the affected scope. Do not invent a numbered feature if no file was saved. Advancing to the next requested skill uses established decisions without a new approval prompt. Do not create a second handoff file or duplicate normative text. Do not automatically invoke `brain-update`.
