# Next-step routing and documentation reconciliation

`brain-next` recommends from **verified project state**; its default invocation is read-only. `CLAUDE.local.md` and the feature-document contract prevail over examples. No additional global progress file is needed.

## Sources and ownership

Feature identifiers are full `NNN-<stub>` names or unique stubs. Resolve against actual numbered directories, and use the full name for paths and follow-up commands. An ambiguous stub or invalid directory is a blocker, not a reason to create a new feature.

| Evidence | Use | Limitation |
|---|---|---|
| `board/items/`, branch and feature directories | Find candidates, owner and next action | Verify the item against its task and current worktree. Legacy `state.md` provides discovery hints only before migration. |
| `01-brief/`, `02-specifications/` | Scope, established requirements and acceptance examples | Check governing decisions and unresolved questions |
| `03-components/`, `04-implementation-plans/`, `05-tasks/` | Optional coverage, binding design, executable tasks and `depends_on` | Check requirement IDs, `parents` and amendments; historical approval metadata is inert |
| `features/NNN-<stub>/execution.md` | Review base, checkpoints, rulings and verification evidence | Implementation and pairing share this history. Verify against Git, code and tests. |
| Git, code, diffs, tests | What is present and verified in the current branch/worktree | Facts about implementation, not authority to rewrite requirements |
| `pending/<branch>.md` / `planning/` | Current branch facts and longer-running investigation | Do not promote other branches' pending work into this feature |

**Feature selection:** explicit feature or existing task/increment wins. Resolve an increment identifier (e.g. `INC-4`) to actual work and its parent feature; do not create or infer missing IDs. Otherwise consult current conversation, open items, branch and feature directories. If two features are plausible, ask which rather than assume a global working state. Never traverse `.brain/.notes/` without explicit request.

## Default workflow and optional depth

Choose based on complexity, risk, current source evidence and the user's requested outcome. When consequential choices are unresolved, recommend `brain-brainstorm`. For complex/high-risk multi-component work, recommend `brain-brainstorm` when consequential choices remain unresolved, and `brain-write-plans` for the minimum necessary specification, component, implementation-plan and task artifacts. For small **or already settled** work, including a brief-only handoff to a new session, recommend direct `brain-implement` (or `brain-pair-program` if selected); the absence of specifications/plans/tasks is not a blocker. An explicit implementation request can bypass optional documents at any complexity, but not risk-proportionate reasoning or verification. Existing complete stages need no rerun. A specification may describe simple responsibility boundaries; a plan may include verifiable increments without task files.

Optional examples:
- `Next: /brain-write-plans messaging — write specification and implementation plan; add components only if separate functional coverage helps`.
- `Next: /brain-implement messaging`; `Optional: /brain-write-plans messaging — add dependency-aware tasks for multi-session delegation`.

Neither optional skill is a routine gate. An **existing** component or task whose content contradicts a newly established material decision should be reconciled by its owning skill when affected; unchanged documents require no reapproval. Distinguish existing affected artifacts from unneeded new documents.

## Recommend one next step

1. **Unresolved consequential behavior/design decision:** `brain-brainstorm` or a focused user question. A prior-session decision must be recorded or provided, not reconstructed.
2. **Planning artifact requested or useful:** recommend `brain-write-plans` for the smallest necessary set (specification, components, implementation plan and/or tasks). Where existing governing artifacts materially change, reconcile only affected descendants through the same producer. Do not create absent optional levels merely to satisfy document order. Skip plans entirely for settled direct implementation requests.
3. **Materially changed decisions:** if binding planning documents are stale, recommend `/brain-write-plans <feature> — reconcile affected documents`, preserving stable IDs and unaffected scope.
4. **Already-planned work:** prefer direct implementation when specs/plan/tasks are current; optional additional planning needs a concrete dependency or correctness reason.
5. **No document approval gates:** prior specification or blueprint approval does not authorize code; conversely absence of historical approval metadata is not a blocker.
6. **Current increment in progress, tests failing or review pending:** recommend resuming/reviewing **that increment**, or `brain-diagnose` for an unresolved failure. Do not erase real blockers, verified user changes, or a **pending collaborative/guided implementation code-review checkpoint**. Such checkpoints block moving to the next increment until the user accepts or requests revisions; document approval metadata does not.
7. **Ready work:** after verifying established governing decisions, actual Git/test state and `depends_on`, recommend `/brain-implement <real-unblocked-id>` (or `/brain-pair-program <real-unblocked-id>` when that implementation workflow was explicitly chosen). If `INC-4.5` is recorded, unblocked and prioritized, it can come before `INC-5`. Never invent either ID or order solely by numbers. If several independent increments are ready and no priority is established, disclose the tie and ask.
8. **After verified completion:** recommend risk-proportionate `brain-review-code`, explicit `brain-update` only when the user wants durable knowledge synchronized, or no further action. If repeated failed fixes, redundant investigation or confusing instructions are evidenced, optionally suggest `/brain-retro <feature>` with a concrete reason, **never invoke it**. Ordinary review findings alone are insufficient.

**Conflict handling:** a pending collaborative/guided user code-review checkpoint blocks the next implementation increment, but not unrelated progress. An outdated `execution.md`, a stale board claim, an unresolved conflict between governing decisions or surprising uncommitted code is a verification blocker, not a reason to guess completion. Check source and authoritative documents and choose the earliest genuinely actionable stage.

## INC-4 → INC-4.5 → INC-5 example (illustrative identifiers)

| Actual evidence | Next recommendation |
|---|---|
| A confirmed change after INC-4 modifies behavior; spec needs revision | `/brain-write-plans <feature> — reconcile specification and affected descendants` |
| Established specification change affects component coverage | `/brain-write-plans <feature> — update affected components` |
| Components current, binding implementation plan stale | `/brain-write-plans <feature> — update binding implementation plan` |
| Established plan change affects task definitions/dependencies | `/brain-write-plans <feature> — update affected tasks` |
| An **existing recorded** INC-4.5 is unblocked, governing decisions current, user has not yet requested implementation | `/brain-implement INC-4.5` (recommendation only) |
| INC-4.5 has verified code but an unresolved consequential decision | Resolve that decision before INC-5 |
| INC-4.5 verified and user-reviewed when collaborative/guided, INC-5 recorded and next unblocked | `/brain-implement INC-5` |
| INC-4.5 is **not actually defined** | Don't invent it; refer to real tasks or recommend the relevant plan/task-owning skill |

## Optional document reconciliation mode

Only a request explicitly asking to **update/reconcile** documents enables this mode. Default `/brain-next` stays read-only.

| Change | First owning skill | Revalidate descendants only where affected |
|---|---|---|
| Observable requirements, error semantics, compatibility, acceptance examples | `brain-write-plans` | Affected specifications, then only materially affected component/plan/task descendants |
| Functional component boundaries and coverage, unchanged behavior | `brain-write-plans` | Affected components, then only impacted plans and tasks |
| Binding architecture/API/threading/lifecycle, unchanged behavior | `brain-write-plans` | Affected implementation plans and dependent tasks, not unrelated specifications |
| Task dependencies or acceptance evidence under unchanged design | `brain-write-plans` | No obligatory earlier stage |
| Local illustrative helper or execution progress | No producer-document revision | Separately authorized `brain-implement` |
| Established architectural decision missing its ADR | `brain-brainstorm` or `brain-write-plans` (who owns the established direction) | Create/link a warranted ADR without a new decision gate; preserve existing records |
| Shared root knowledge or ADR **index** | Separate explicitly user-invoked `brain-update` | Never called by reconciliation; ADR bodies and normative feature documents remain producer-owned |

**Single-request reconciliation sequence:**
1. Determine the precise user-established change and compare it against actual governing documents/code/source. Reject invented requirements and ask once for any material unresolved decision before mutating affected scope.
2. Select the **minimum** affected document set through one producer invocation. Omit any absent optional stage, unaffected descendant, or document that still satisfies the revised authority. Report the route once rather than prompting for approval of each document.
3. With explicit reconciliation authorization and an available Skill invocation tool, invoke `brain-write-plans` once for the scoped planning reconciliation; it updates affected documents in governing order and writes each full Markdown file, preserves stable IDs, and validates structural references plus semantic coverage. Read the actual saved diff before deciding whether any downstream document is affected; stop at the first real blocker and preserve already verified work.
4. Finish with updated paths, actual validation, untouched documents and unresolved issues. The next implementation is a separately authorized request. Never auto-call `brain-update` or silently write files on behalf of an unavailable owner. Do not create a new feature stage solely because the table lists it.

A confirmed conversation or `brain-brainstorm` direction supplies established decisions for later documents without a separate approval transition. Owners preserve stable IDs, `parents` and requirement coverage; use focused `amends`/`supersedes` where a material change warrants durable supersession. Never invent unresolved choices or maintain approval hashes. Preserve `execution.md` and verified increments. Don't use `brain-update` to rewrite owner documents.

For default read-only routing, provide a copyable next command and do not execute it. For an explicit reconciliation request, use the appropriate document-owning workflow if available and authorized; never shell out to `claude` to emulate unavailable tools.

Example: `/brain-next yaml-cli --reconcile unknown keys should warn rather than error`. Resolve any undecided semantics first, then update only affected docs via their owners and recommend the next **separately authorized** action.
