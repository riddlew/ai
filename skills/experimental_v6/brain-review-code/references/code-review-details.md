# Detailed workflow — brain-review-code

Open only for the conditional modes identified in the current primary skill. This preserves the pre-simplification procedure; the current primary skill and shared policy have precedence on revised ordinary steps.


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

When the requested scope covers uncommitted work, inspect staged, unstaged, and relevant untracked **contents** (not only their names), and list them separately so nothing is omitted or counted twice. If the invoking workflow supplies a pre-existing dirty-tree baseline, exclude only changes demonstrated to predate the task, not entire paths that the task also edited. If the scope contains no changes, report that and stop unless a re-review still needs to account for previous findings.

## 2. Establish the requirement basis

Resolve the applicable feature. Read the explicit request, established decisions, governing tickets, relevant specifications in `.brain/features/<feature-slug>/02-specifications/` and acceptance criteria in `05-tasks/` when present. Inspect `.brain/features/<feature-slug>/01-brief/brief.md` when present. Where no more detailed governing document exists, use its established requirements, success criteria, preserved behavior, binding decisions and verification expectations. A brief alone can support Requirement fit in a fresh session.

Exclude tentative ideas, experiment observations and unresolved choices from binding requirements. Mark affected checks unverifiable when a decision is missing. Honor explicit supersessions and surface conflicts instead of inferring intent from the diff.

Do not invent a specification or choose among conflicting ones. Ask only when ambiguity prevents a faithful review. If no reliable basis exists, skip Requirement fit and say why.

Also read applicable repository guidance, tooling configuration, `.brain/glossary.md`, `.brain/02_architecture.md` (legacy `03_architecture.md`), and relevant ADRs in `.brain/adrs/`. Do not report properties that automated tooling already guarantees.

## 3. Choose the execution mode

- **Default inline:** Use the current session for all assessments unless the user explicitly requested subagents. Scope, component count and changed-line count do not authorize assessment delegation. Shared automatic read-only context rehearsal can map evidence, not produce findings.
- **Inline:** Complete all three assessments in this session, even for large changes. Do not revise earlier conclusions to match later ones. Report that assessments did not run in separate contexts.
- **Delegated (explicit opt-in):** Only if the user selected subagents, dispatch one standard-tier subagent per assessment with isolated packets (below). If selected tools are unavailable, report the limitation; do not claim independent assessments.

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

For each candidate, trace the path in current code and try to disprove it: a guard elsewhere, an invariant, a test that covers it. When authorized and safe, run targeted existing tests or a minimal non-destructive reproduction. Report only candidates that survive. Category: the bullet heading above.

Do not report style, maintainability, or specification mismatches here.

### Requirement fit

**Packet:** the change set, the governing requirements and established decisions, and the code implementing the required behavior.

Trace each governing brief success criterion, applicable requirement and specification Example to the implementation. Report:

- missing or incomplete required behavior;
- behavior contradicting governing requirements;
- material observable behavior or contract changes outside the established scope;
- changes to an explicitly established responsibility or architectural boundary.

Undocumented local implementation details are not unsupported behavior. Category: `Requirement`. Give no maintainability advice here.

Apply the inline `brain-test` assessment to the bounded change set: examine actual test bodies, independent expected outcomes, gaps in scenario/type coverage, regression assertions, deterministic fixtures and meaningful failure paths. For relevant high-risk logic consider targeted mutation testing; require safe authorized isolation, a passing baseline and survivor triage, or disclose why it was not run. Never edit reviewed source/tests or mutate the active checkout. Include substantiated test-quality findings in Correctness or Requirement fit as appropriate; no fourth assessment or duplicate ledger.

Build a coverage table with one row per governing brief success criterion, specification Example, in-scope ticket acceptance criterion and supplied Review Focus item (`RF<n>`). Cite the brief section or exact criterion when IDs are absent. Avoid double counting equivalent criteria and never invent specification IDs. An unmet RF row is a finding graded by its effect, and the summary counts include RF rows. Mark a `blocked` RF item `unverifiable`, naming its pending decision. It is not a finding and never enters a fix pass. Mark each row:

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

Report an issue only when it conflicts with a documented rule (cite its location) or has a concrete current maintenance consequence (label it an advisory heuristic). Exclude unchanged pre-existing issues unless the change worsens them. For a structural correction, first check whether a simpler fix within the existing architecture works, and mark structural changes as requiring approval. Category: the heuristic name or `Repository rule`.

### Risk-based checks and specialists

Inspect only risks touched by the change. Place supported findings in the existing three assessments and merge duplicates. Keep specialist analysis bounded to the relevant diff, callers and requirements. Apply specialist guidance inline by default. Separate agents require explicit user opt-in. A specialist contribution creates no standalone report by default.

- **Correctness:** Trace changes to access checks and sensitive data through storage, logging, retention and external calls. Use `brain-review-security` for changed trust boundaries, privacy exposure or authorization risks that need deeper analysis. Check realistic performance and resource effects such as repeated queries, unbounded queues, blocking calls and leaked handles. Cite measurements or a concrete workload and complexity argument.
- **Requirement fit:** Compare public behavior, defaults, migrations and configuration with user-facing documentation and established contracts. Identify stale instructions with concrete consequences. Distinguish a documentation mismatch from an unresolved requirement.
- **Repository fit:** Inspect dependency changes for compatibility, transitive impact, new privileges and maintenance costs. Use focused `brain-review-architecture` when changed ownership, invariants or dependency direction need deeper tracing. Apply DDD, SOLID and design patterns through **Design tradeoffs and operating constraints** in `${CLAUDE_SKILL_DIR}/../brain-init/references/engineering-details.md`. Require evidence of a real cost or rule violation before recommending a change.

### Re-review

For a follow-up, recover the prior findings and reviewed revision or working-tree snapshot from the conversation or existing report. Compare the fixes with that state and check the cumulative change against the original review base and current requirements. Check for regressions in affected callers and tests. If the earlier state is unavailable or the target or requirements materially changed, perform a full review of the current scope and disclose comparison limits.

For each prior finding, cite current evidence and classify it as **resolved**, **partially resolved**, **unresolved** or **no longer applicable**. When evidence is insufficient, mark it **unverifiable** and name the missing check. Separate remaining issues from new findings. Verify the fix against the current code even if the review thread is closed.

Apply **Evidence after changes** in `${CLAUDE_SKILL_DIR}/../brain-test/references/testing-details.md`. Identify invalidated results, affected criteria, and any required or recommended independent retest. Report verification limits separately from the finding's status. Re-review grants no permission to edit, dispatch, approve or merge.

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

Deliver findings in the conversation by default. When the user requests a saved review or the invoking workflow explicitly needs a durable record, follow `${CLAUDE_SKILL_DIR}/references/report-storage.md` and write `.brain/reviews/code/<NN>-<short-slug>/review.md`. Include the base and reviewed revision, change-set scope, three assessments and coverage table, verification limits, and findings. Do not edit reviewed code or previous review reports. The new report is the only review-owned file written unless supporting artifacts were explicitly requested; do not invoke `brain-update` automatically. Report the saved path, or explain why it could not be saved.
