# Next routing (v4)

Use `/brain-implement` for a clear authorized change, even without a previous brainstorm, spec, plan, task or update. Use `/brain-brainstorm` for unresolved consequential requirements. Recommend `/brain-write-spec`, `/brain-design-implementation`, decomposition, or tasks only when complexity or later resumption materially benefits.

When work is underway, inspect actual Git/test state and any optional `execution.md`; do not treat a checkbox as verified completion. Existing explicit focused amendments override only the identified anchors, and contradictory amendments require user reconciliation. In an explicit documentation reconciliation request, point to the narrow affected change; do not require approval-state transitions, reapproval, or automatic `brain-update`.

Return one concise next action. A recommendation is not authorization to invoke another skill or edit code.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Next-step routing and documentation reconciliation

`brain-next` recommends from **verified project state**; its default invocation is read-only. `CLAUDE.local.md` and the feature-document contract prevail over examples. No additional global progress file is needed.

## Sources and ownership

| Evidence | Use | Limitation |
|---|---|---|
| Git, code, diffs, tests | What is present and verified in the current branch/worktree | Facts about implementation, not authority to rewrite requirements |
| `pending/<branch>.md` / `planning/` | Current branch facts and longer-running investigation | Do not promote other branches' pending work into this feature |

**Feature selection:** explicit feature or existing task/increment wins. Resolve an increment identifier (e.g. `INC-4`) to actual work and its parent feature; do not create or infer missing IDs. Otherwise consult current conversation/branch/`state.md`. If two features are plausible, ask which rather than assume a global working state. Never traverse `.brain/.notes/` without explicit request.

## Default workflow and optional depth

Prefer `brain-brainstorm` (only for unresolved decisions) → `brain-write-spec` → `brain-design-implementation` → `brain-implement` **or `brain-pair-program` when explicitly preferred**. Tiny settled fixes can be implemented directly. Specifications can record simple responsibility boundaries; implementation plans can contain an ordered, verifiable increment checklist without separate components or task files.

Optional examples:
- `Next: /brain-implement messaging`; `Optional: /brain-write-tasks messaging — dependent increments will be delegated to multiple agents across sessions`. If chosen, write tasks **before** implementation.


## Recommend one next step

1. **Unresolved consequential behavior/design decision:** `brain-brainstorm` or a focused user question. A prior-session decision must be recorded or provided, not reconstructed.
2. **Changed/missing requirements or stale spec:** `brain-write-spec`. When a changed spec affects an existing component, the owning `brain-decompose-feature` skill revalidates it before dependent plans.
3. **Changed/missing component coverage:** require `brain-decompose-feature` for **existing affected components**; otherwise suggest it only as optional when separate ownership/traceability has real value.


## INC-4 → INC-4.5 → INC-5 example (illustrative identifiers)

| Actual evidence | Next recommendation |
|---|---|
| A confirmed change after INC-4 modifies behavior; spec needs revision | `/brain-write-spec <feature>` |
| Components current, binding implementation plan stale | `/brain-design-implementation <feature>` |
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


Where the Skill tool is not available, provide the exact copyable next command with feature/IDs/decision, **stop** and report the incomplete stage; never emulate invocation by writing files directly or shelling out to `claude`.

Example: `/brain-next yaml-cli --reconcile unknown keys should warn rather than error`. Resolve any undecided semantics first, then update only affected docs via their owners and recommend the next **separately authorized** action.
