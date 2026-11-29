---
name: brain-brainstorm
description: Explore consequential requirements and architecture interactively; record decisions without approvals or automatic synchronization.
---

# Brainstorm

Preserve interactive, evidence-based brainstorming. Investigate actual code, decisions and technical sources before asking questions. Ask only unresolved consequential questions, in dependency order, with concrete tradeoffs and recommendations. Do not invent behavior; distinguish established decisions from assumptions. Confirm the chosen direction naturally with the user, not as a document approval gate.

When discussing an existing feature, identify affected specs/plans. Once the user settles a change, apply a narrow update directly to the relevant document, respecting existing identifiers and unrelated scope; for substantial changes during implementation prefer a focused amendment with explicit `amends`/`supersedes` links. Do not invoke a separate skill merely to update a known paragraph. Do not modify application code.

When a fresh session may implement the outcome without a spec, save a short authoritative decision note or optional `.brain/features/<feature>/handoff.md` referencing existing decisions; do not generate a full specification, require approval metadata, or call `brain-update`. Same-session implementation can rely on the current conversation. Unresolved important questions remain explicit.

Read `../brain-init/references/CLAUDE.local.md` and the feature contract. Read `references/brainstorm-details.md` for substantial or high-risk design, multi-component scope, significant failure/compatibility behavior, or any decision whose dependencies are difficult to resolve. Optional visual companion procedures remain on demand. Default inline; no automatic subagents. Keep output concise unless the user requests a detailed exploration.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

## Workflow

1. Read applicable project decisions, architecture, source and tests under `CLAUDE.local.md`. Note the objective, confirmed scope, binding design preferences and affected behavior.
2. Maintain a small decision table: `Established`, `Investigate`, `User decision`, `Deferred`. Resolve factual questions yourself. For user decisions, compare the smallest viable approach against materially different alternatives, including preservation of existing ownership.
3. Ask the smallest set of prerequisite-resolved questions (usually 1–3); state evidence, tradeoffs and a recommendation. Wait for answers. Do not invent extra requirements, decisions or speculative architecture.
4. Verify observable success/failure/boundary behavior and the user's intentional design choices. Mark unresolved consequential decisions explicitly; don't silently settle them as implementation details.

See `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md` for document rules and `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for safe CLI invocation.

**Read on demand:** `${CLAUDE_SKILL_DIR}/references/brainstorm-details.md` for dependency-order tables, complete output shape, architecture/data/API/failure decision lenses, complex behavioral coverage or the optional visual companion. Brainstorming never authorizes production code changes.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.
