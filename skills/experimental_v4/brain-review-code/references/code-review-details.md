# Scoped code review procedure (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

Default inline; subagents only on explicit opt-in. Determine true target branch/merge base, head and actual staged, unstaged and relevant untracked changes. Read authoritative requirements/ADRs/amendments where present, relevant source, callers and tests. Requirements may be established by the current user request without a formal specification or approved task.

Assess correctness, requirement fit and repository fit against observable evidence. Inspect meaningful normal, edge, failure and compatibility behavior proportionate to risk. An undemonstrated risk is a question or limitation, not a verified bug. Preserve exact changed locations, severity, impact and test evidence. Never label tests passed without running or seeing trustworthy execution results.

Routine implementation does not automatically invoke this skill as a gate. No approval statuses, per-increment checkpoints or automatic `brain-update`. Save a durable report only when requested or materially useful. Do not edit production code in review-only mode.

## Detailed evidence-driven code review (complex/high-risk)

### Resolve the true change set
Prefer an explicit user-provided base; otherwise use a previously recorded true review base, verified PR/MR target, or clear repository evidence. Do **not** assume @{upstream} means target: it often tracks the same feature branch. For committed changes inspect the merge-base-to-HEAD diff and intervening commits. When scope includes staged, unstaged and untracked files, inspect their **contents** separately (not only filenames). Distinguish preexisting user modifications; never omit changes merely because a path was previously dirty. If the base is genuinely ambiguous and materially changes the review, ask rather than invent one.

### Establish the requirement basis
Use the most authoritative applicable spec/amendment/ADR/source contract or explicit user decisions/request. A plan describes intent, not implemented evidence. If no reliable behavioral requirement exists, report the limit and do not invent one. Read affected callers, interfaces, tests, configuration and neighboring code to assess actual impact. Coverage of a narrow diff is not necessarily coverage of the relevant call chain.

### Assess three distinct dimensions
**Correctness:** trace normal, empty/null/duplicate/oversized and malformed input; failure recovery and cleanup; partial transactions and rollback; concurrency races/ordering; lifecycle; data integrity; migration/serialization compatibility; callers and contracts. For every candidate defect, trace a reachable code path and actively seek counterevidence (guards, invariants, tests); discard disproven claims.

**Requirement fit:** map every applicable specification example, acceptance criterion or clearly established requested behavior to implementation and tests. Record met, unmet, or unverifiable with code/test evidence; mark missing tests honestly. Unrelated improvements are not requirement defects. Missing or conflicting authoritative decisions are uncertainty, not licenses to invent requirements.

**Repository fit:** identify material violations of established ownership boundaries, dependency direction, existing patterns and unnecessary complexity that create demonstrable maintenance risk. Do not turn personal style preferences or speculative abstractions into findings.

Each finding needs exact file/line, trigger/conditions, impact, evidence, confidence and minimal corrective direction. Distinguish confirmed bug, credible risk requiring validation, and unknown. Recheck every finding against current code, merge duplicates only when same root cause and impact, rank by severity and separate facts from assumptions. For high-risk work explicitly state unreviewed trust boundaries, unexercised versions, unrun tests and residual risk. Do not declare a system secure or all requirements met based on partial review.

Default inline; do not claim independent assessors were used unless explicitly dispatched. Reports are conversational unless a durable report was requested/useful. Do not modify code in review-only mode, initiate approval metadata, or call brain-update automatically.

---

## Detailed engineering procedure (retained from the original v4)

The procedures below supply concrete evidence, failure, edge-case and implementation guidance. They do not restore approval statuses, mandatory documents, repeated `brain-update` calls, per-increment approval pauses or execution-mode prompts. Established decisions and the current project policy take precedence.

# Code Review

**Mechanical review preparation:** Use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" git` to collect a factual Git change inventory when appropriate. If a durable report is requested, use `doc new --kind review --report-type code` for safe numbering; reviews and findings remain your responsibility. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read governing core decisions, feature evidence and related technical/source material. Search by behavior and source paths; when coverage is uncertain, broaden. Existing mandatory root/context-map instructions are superseded.

Review a bounded change set in three assessments: **Correctness**, **Requirement fit**, and **Repository fit**. Follow `CLAUDE.local.md` for decision authority; a finding may recommend a change but does not authorize a redesign. **Read-only with respect to the reviewed code and existing project documentation:** do not edit, stage, commit, push, or apply fixes. A new durable review report is permitted only when explicitly requested or required by the invoking workflow (§7). If targeted tests create temporary artifacts, ensure they do not overwrite existing work and disclose any residual changes.

Format every finding as defined in `${CLAUDE_SKILL_DIR}/references/findings.md`.

## 1. Resolve the comparison

Choose the base in this order:

1. base explicitly given by the user;
2. base recorded by the invoking workflow before changes began (for example, `Review base` in `.brain/features/<feature-slug>/execution.md`), if it resolves and is an ancestor of `HEAD`;
3. target branch of a verified PR/MR for the current branch (for example, from `gh pr view` or `glab mr view`);
4. unambiguous repository evidence, such as documented branch conventions naming a single integration branch, or a repository with only one long-lived branch;
5. otherwise ask the user for the base and stop.

Never treat the upstream tracking branch (`@{upstream}`) as the target; it usually tracks the source branch itself.

For committed changes, review the equivalent of:

```bash
git diff <base>...HEAD
git log <base>..HEAD --oneline
```

When the requested scope covers uncommitted work, inspect staged, unstaged, and relevant untracked **contents** (not only their names), and list them separately so nothing is omitted or counted twice. If the invoking workflow supplies a pre-existing dirty-tree baseline, exclude only changes demonstrated to predate the task, not entire paths that the task also edited. If the scope contains no changes, report that and stop.

## 2. Establish the requirement basis

Use the first that applies:

2. governing specification or ticket recorded by the invoking workflow;

Do not invent a specification or choose among conflicting ones. Ask only when ambiguity prevents a faithful review. If no reliable basis exists, skip Requirement fit and say why.

Also read applicable repository guidance, tooling configuration, `.brain/glossary.md`, `.brain/03_architecture.md`, and relevant ADRs in `.brain/adrs/`. Do not report properties that automated tooling already guarantees.

## 3. Choose the execution mode

- **Inline:** When selected, complete all three assessments in this session, even for large changes. Do not revise earlier conclusions to match later ones. Report that assessments did not run in separate contexts.

Every packet contains the resolved base, the commit range and any working-tree files, and the changed files. Separate contexts reduce shared assumptions; they do not guarantee correctness. Step 5 applies in both modes.

## 4. Assessments

### Correctness

**Packet:** the change set, plus relevant callers and tests.

Look for defects the change introduces or exposes:

- **Edge cases:** empty, boundary, absent/null, duplicate, and oversized inputs.
- **Failure paths:** swallowed errors, partial failure, cleanup and rollback, retries.
- **Concurrency and lifecycle:** races, ordering, resource leaks, use after close or shutdown.
- **Data integrity:** lost updates, invalid states, migration and serialization compatibility.
- **Regressions in callers:** changed signatures, semantics, defaults, or error behavior that existing callers depend on.

For each candidate, trace the path in current code and try to disprove it: a guard elsewhere, an invariant, a test that covers it. When safe, run targeted existing tests or a minimal non-destructive reproduction. Report only candidates that survive. Category: the bullet heading above.

Do not report style, maintainability, or specification mismatches here.

### Requirement fit


Trace each applicable requirement and specification Example to the implementation. Report:

- missing or incomplete required behavior;
- behavior contradicting the specification;
- material observable behavior or contract changes the specification does not authorize;

Undocumented local implementation details are not unsupported behavior. Category: `Requirement`. Give no maintainability advice here.

Also build a coverage table: one row for each specification Example, and one for each acceptance criterion of the tickets in scope, plus one per Review Focus item (`RF<n>`) when provided. An unmet RF row is a finding graded by its effect, and the summary counts include RF rows. Mark a `blocked` RF item `unverifiable`, naming its pending decision. It is not a finding and never enters a fix pass. Mark each row:

- **met** — cite the test that verifies it, or the file:line that implements it and "not executed" when no behavioral check ran; distinguish static code evidence from observed runtime behavior;
- **unmet** — cite the finding that reports it (every unmet row has one);
- **unverifiable** — say what evidence is missing.

### Repository fit

**Packet:** the change set, applicable repository rules with their locations, and what tooling guarantees.

**Proportionality:** Always perform this third assessment, but do not turn a small localized change into a whole-repository architecture audit. For a narrow diff, inspect changed code, directly affected owners/callers and applicable repository rules; stop when there is no evidence of a material maintenance concern. Expand into other components or deeper structural analysis only when changed boundaries, actual dependencies or demonstrated maintenance costs justify it. Keep the Correctness assessment and complete Requirement fit coverage unchanged regardless of review size.

Evaluate as heuristics, subordinate to documented rules:

- **Cohesion:** unrelated responsibilities together, or one behavior spread across needless locations.
- **Coupling:** deep knowledge of other objects; pass-through layers that own nothing.
- **Domain representation:** repeated groups of primitives that obscure invariants.
- **Control structure:** complexity or duplicated dispatch with a demonstrable maintenance cost.
- **Duplication:** behavior that must change in several places to stay correct.
- **Abstraction discipline:** new managers, services, interfaces, dependencies, or indirection without a current requirement; misleading inheritance.
- **Change scope:** unrelated refactors or displaced responsibilities.


## 5. Consolidate and validate

1. Re-check every finding against the current code. Drop any that is disproven or rests on a misreading.
2. Merge only findings that describe the same defect; keep the merged finding in the most relevant assessment and note the overlap. Keep distinct findings separate even when they touch the same code.
3. Order findings within each assessment by severity.

Edit for clarity, but do not otherwise change an assessment's substantive conclusions.

## 6. Report

```markdown
**Base:** `<sha>` (<how it was chosen>) · **Scope:** <range, plus working-tree files if included> · **Mode:** delegated | inline (assessments did not run in separate contexts)

## Correctness

<findings, or "No supported findings">

## Requirement Fit

| Requirement | Status | Evidence |
|---|---|---|
| E1 | met | `tests/test_filter.py::test_e1_range` |
| E2 | unmet | R1 |
| Ticket 02 AC 2 | met | `crate/cli.py:41` (no test) |

<findings, "No supported findings", or "Skipped — <reason>">

## Repository Fit

<findings, or "No supported findings">
```

Finish with:

```text
Correctness: <N> findings
Requirement fit: <met>/<total> met, <N> findings | skipped
Repository fit: <N> findings
```

Do not derive an overall pass/fail verdict. If a correction requires a consequential choice, name the decision to take back to the user.

## 7. Optional durable report
