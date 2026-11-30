# Next-step routing and documentation reconciliation

`brain-next` recommends from **verified project state**; its default invocation is read-only. `CLAUDE.local.md` and the feature-document contract prevail over examples. No additional global progress file is needed.

## Sources and ownership

| Evidence | Use | Limitation |
|---|---|---|
| `.brain/state.md` and `00_index.md` | Discover features, links, high-level project status | Owned by `brain-update`; potentially stale; never a global active-increment pointer |
| `01-brief/`, `02-specifications/` | Scope, established requirements and acceptance examples | Check governing decisions and unresolved questions |
| `03-components/`, `04-implementation-plans/`, `05-tasks/` | Optional coverage, binding design, executable tasks and `depends_on` | Check requirement IDs, `parents` and amendments; historical approval metadata is inert |
| `features/<feature>/execution.md` | Per-feature increments, review base, verification, blockers and current focus | `brain-implement` owns it; must verify against actual Git/code/tests |
| Git, code, diffs, tests | What is present and verified in the current branch/worktree | Facts about implementation, not authority to rewrite requirements |
| `pending/<branch>.md` / `planning/` | Current branch facts and longer-running investigation | Do not promote other branches' pending work into this feature |

**Feature selection:** explicit feature or existing task/increment wins. Resolve an increment identifier (e.g. `INC-4`) to actual work and its parent feature; do not create or infer missing IDs. Otherwise consult current conversation/branch/`state.md`. If two features are plausible, ask which rather than assume a global working state. Never traverse `.brain/.notes/` without explicit request.

## Default workflow and optional depth

Choose based on complexity, risk, current source evidence and the user's requested outcome. When consequential choices are unresolved, recommend `brain-brainstorm`. For complex/high-risk multi-component work, recommend the relevant unfinished portions of `brain-brainstorm` → `brain-write-spec` → `brain-design-implementation` → `brain-implement` when those artifacts would materially reduce ambiguity; explain why. For small **or already settled** work, recommend direct `brain-implement` (or `brain-pair-program` if selected). An explicit implementation request can bypass optional documents at any complexity, but not risk-proportionate reasoning or verification. Existing completed stages are not re-run; new `brain-decompose-feature` and `brain-write-tasks` levels remain optional. Specifications can record simple responsibility boundaries; implementation plans can contain an ordered, verifiable increment checklist without separate components or task files.

Optional examples:
- `Next: /brain-design-implementation messaging`; `Optional: /brain-decompose-feature messaging — separate client/server owners need explicit independent requirement coverage`. If chosen, decompose **before** design.
- `Next: /brain-implement messaging`; `Optional: /brain-write-tasks messaging — dependent increments will be delegated to multiple agents across sessions`. If chosen, write tasks **before** implementation.

Neither optional skill is a routine gate. An **existing** component or task whose content contradicts a newly established material decision should be reconciled by its owning skill when affected; unchanged documents require no reapproval. Distinguish existing affected artifacts from unneeded new documents.

## Recommend one next step

1. **Unresolved consequential behavior/design decision:** `brain-brainstorm` or a focused user question. A prior-session decision must be recorded or provided, not reconstructed.
2. **Requested specification or materially unclear high-risk requirements:** recommend `brain-write-spec` when a written contract improves correctness. If existing specifications change, reconcile only materially affected descendants; never demand specs for a settled direct implementation.
3. **Affected existing component coverage:** reconcile that document through `brain-decompose-feature` only if it materially contradicts current requirements; otherwise offer it only when separate ownership/traceability has concrete value.
4. **Meaningful unresolved or outdated binding design:** recommend `brain-design-implementation` when the user wants a design artifact or the high-risk technical choices benefit from one. If implementation is explicitly requested without a plan, let `brain-implement` reason and verify; consult for consequential choices rather than constructing a mandatory plan.
5. **Tasks used and materially affected:** coordinate `brain-write-tasks` for contradictions in existing governing tasks; for new complex dependencies/delegation suggest it only as an optional planning aid. Small settled work can use plan-level increments.
6. **Current increment in progress, tests failing or review pending:** recommend resuming/reviewing **that increment**, or `brain-diagnose` for an unresolved failure. Do not erase real blockers, verified user changes, or a **pending collaborative/guided implementation code-review checkpoint**. Such checkpoints block moving to the next increment until the user accepts or requests revisions; document approval metadata does not.
7. **Ready work:** after verifying established governing decisions, actual Git/test state and `depends_on`, recommend `/brain-implement <real-unblocked-id>` (or `/brain-pair-program <real-unblocked-id>` when that implementation workflow was explicitly chosen). If `INC-4.5` is recorded, unblocked and prioritized, it can come before `INC-5`. Never invent either ID or order solely by numbers. If several independent increments are ready and no priority is established, disclose the tie and ask.
8. **After verified completion:** recommend risk-proportionate `brain-review-code`, explicit `brain-update` only when the user wants durable knowledge synchronized, or no further action. If repeated failed fixes, redundant investigation or confusing instructions are evidenced, optionally suggest `/brain-retro <feature>` with a concrete reason, **never invoke it**. Ordinary review findings alone are insufficient.

**Conflict handling:** a pending collaborative/guided user code-review checkpoint blocks the next implementation increment, but not unrelated progress. An outdated `execution.md`, stale `state.md`, an unresolved conflict between governing decisions or surprising uncommitted code is a verification blocker, not a reason to guess completion. Check source and authoritative documents and choose the earliest genuinely actionable stage.

## INC-4 → INC-4.5 → INC-5 example (illustrative identifiers)

| Actual evidence | Next recommendation |
|---|---|
| A confirmed change after INC-4 modifies behavior; spec needs revision | `/brain-write-spec <feature>` |
| Established specification change affects component coverage | `/brain-decompose-feature <feature>` |
| Components current, binding implementation plan stale | `/brain-design-implementation <feature>` |
| Established plan change affects task definitions/dependencies | `/brain-write-tasks <feature>` |
| An **existing recorded** INC-4.5 is unblocked, governing decisions current, user has not yet requested implementation | `/brain-implement INC-4.5` (recommendation only) |
| INC-4.5 has verified code but an unresolved consequential decision | Resolve that decision before INC-5 |
| INC-4.5 verified and user-reviewed when collaborative/guided, INC-5 recorded and next unblocked | `/brain-implement INC-5` |
| INC-4.5 is **not actually defined** | Don't invent it; refer to real tasks or recommend the relevant plan/task-owning skill |

## Optional document reconciliation mode

Only a request explicitly asking to **update/reconcile** documents enables this mode. Default `/brain-next` stays read-only.

| Change | First owning skill | Revalidate descendants only where affected |
|---|---|---|
| Observable requirements, error semantics, compatibility, acceptance examples | `brain-write-spec` | `brain-decompose-feature` → `brain-design-implementation` → `brain-write-tasks` |
| Functional component boundaries and coverage, unchanged behavior | `brain-decompose-feature` | `brain-design-implementation` → `brain-write-tasks` |
| Binding architecture/API/threading/lifecycle, unchanged behavior | `brain-design-implementation` | `brain-write-tasks` |
| Task dependencies or acceptance evidence under unchanged design | `brain-write-tasks` | No obligatory earlier stage |
| Local illustrative helper or execution progress | No producer-document revision | Separately authorized `brain-implement` |
| Shared root knowledge, ADR or index | Separate explicitly user-invoked `brain-update` | Never called by reconciliation; normative feature documents remain producer-owned |

**Single-request reconciliation sequence:**
1. Determine the precise user-established change and compare it against actual governing documents/code/source. Reject invented requirements and ask once for any material unresolved decision before mutating affected scope.
2. Build the **minimum** owner route from the table. Omit any absent optional stage, unaffected descendant, or document that still satisfies the revised authority. Report the route once rather than prompting for approval of each document.
3. With explicit reconciliation authorization and an available Skill invocation tool, invoke each affected owner sequentially. Each producer writes its full Markdown file, preserves stable IDs, and validates structural references plus semantic coverage. Read the actual saved diff before deciding whether any downstream owner is affected; stop at the first real blocker and preserve already verified work.
4. Finish with updated paths, actual validation, untouched documents and unresolved issues. The next implementation is a separately authorized request. Never auto-call `brain-update` or silently write files on behalf of an unavailable owner. Do not create a new feature stage solely because the table lists it.

A confirmed conversation or `brain-brainstorm` direction supplies established decisions for later documents without a separate approval transition. Owners preserve stable IDs, `parents` and requirement coverage; use focused `amends`/`supersedes` where a material change warrants durable supersession. Never invent unresolved choices or maintain approval hashes. Preserve `execution.md` and verified increments. Don't use `brain-update` to rewrite owner documents.

For default read-only routing, provide a copyable next command and do not execute it. For an explicit reconciliation request, use the appropriate document-owning workflow if available and authorized; never shell out to `claude` to emulate unavailable tools.

Example: `/brain-next yaml-cli --reconcile unknown keys should warn rather than error`. Resolve any undecided semantics first, then update only affected docs via their owners and recommend the next **separately authorized** action.
