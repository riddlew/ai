---
name: brain-brainstorm
description: Resolve consequential product and architecture decisions with the user through dependency-ordered questions and evidence-based recommendations, investigating discoverable facts independently. Use when a requested feature or change has unclear behavior, scope, or design direction that should be settled before writing a specification or code.
---

# Brainstorm

Settle genuinely consequential behavior and design decisions **before** writing a spec or implementing. Investigate discoverable facts; do not ask the user for them or reinterpret prior approvals.

## Workflow

1. Apply the shared automatic context rehearsal procedure in `${CLAUDE_SKILL_DIR}/../brain-init/references/context-rehearsal.md` before costly discovery. Read applicable project decisions, architecture, source and tests under `CLAUDE.local.md`. Note the objective, established scope, binding design preferences and affected behavior.
2. Maintain a small decision table: `Established`, `Investigate`, `User decision`, `Deferred`. Resolve factual questions yourself. For user decisions, compare the smallest viable approach against materially different alternatives, including preservation of existing ownership.
3. Ask the smallest set of prerequisite-resolved questions (usually 1–3); state evidence, tradeoffs and a recommendation. Wait for answers. Do not invent extra requirements, decisions or speculative architecture.
4. Verify observable success/failure/boundary behavior and the user's intentional design choices. For nontrivial or high-risk work, invoke `brain-test` planning inline (or read its skill and relevant reference when invocation is unavailable): investigate existing coverage, propose concrete expected outcomes, appropriate test types/techniques and meaningful gaps, and discuss coverage and tradeoffs with the user before affected implementation. Preserve settled test decisions in the brief when written; no per-test approval or mandatory separate test artifact. Mark unresolved consequential decisions explicitly; don't silently settle them as implementation details.
5. Show the final behavior/scope, intended changes, preserved behavior, assumptions, decisions and relevant source facts. When the user asks to write up a nontrivial direction or a durable brief would help a future session, scaffold `.brain/features/NNN-<stub>/01-brief/brief.md` via `brain-tool doc new --feature <stub-or-numbered-name> --kind brief` (allocates or resolves the numbered feature), then **write the established decisions and unresolved questions into the file**; keep stable IDs. Validate the written brief's metadata, decision coverage and real source links where tooling is available.
6. **Preserve meaningful architecture decisions.** Once an architectural choice is established and Brain writing is authorized, check `${CLAUDE_SKILL_DIR}/../brain-init/references/adr-authoring.md`; create a concise `.brain/adrs/NNNN-<slug>.md` **only when warranted** by meaningful alternatives and durable rationale. Reuse existing ADRs, link from the brief when present, record feature/branch applicability, and never invent approval or imply implementation. Report the path (or why creation was blocked). Advancing to the next skill accepts settled decisions without an approval-state step. Do not automatically invoke `brain-update`.

See `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md` for document rules and `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for safe CLI invocation.

**Read on demand:** `${CLAUDE_SKILL_DIR}/references/brainstorm-details.md` for dependency-order tables, complete output shape, architecture/data/API/failure decision lenses, complex behavioral coverage or the optional visual companion. Brainstorming never authorizes production code changes.


**Writing:** Follow `${CLAUDE_SKILL_DIR}/../brain-init/references/compact-writing.md` when recording Brain facts: concise, evidence-complete entries without duplicated narrative. Do not reformat unrelated existing files solely for style.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
