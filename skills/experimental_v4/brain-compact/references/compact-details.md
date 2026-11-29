# Manual compaction procedure (v4)

Only on explicit request. Identify the selected documents and their authoritative requirements, architecture, exact source references, decisions, amendments and execution evidence. Preserve each meaningful unique fact, qualifier, negation, requirement/example ID, actor/date where material, source/version and provenance.

1. Read target documents and necessary authoritative references; exclude private `.brain/.notes/`.
2. Propose a concise rewrite and preview unified diffs, highlighting removed redundancy and any ambiguous wording. Do not use an arbitrary token/character quota.
3. Apply **only when explicitly instructed to apply the preview**; do not insist on a separate approval ceremony or another skill solely to apply editorial changes.
4. Confirm that the diff preserves normative behavior, source citations, supersession, constraints and important chronology. Do not silently alter substantive requirements or merge independent verification events.
5. Respect write scopes, ownership and project version. No parent-hash refresh, descendant reapproval or automatic `brain-update`.

For major substantive edits rather than compaction, consult the user and use the relevant document owner or a focused amendment.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Preview-first compaction procedure


## Procedure

1. Select a single file by default, or one feature-sized batch for explicit wide scope. Never access `.brain/.notes/`.
2. Identify owner, status, current text, traceability, authoritative parents and potential affected children. Preserve original content for a before/after comparison; preview only.
7. Report applied versus merely proposed changes, real checks and remaining dependencies; do not report invented token savings or validation.

## Example: execution ruling

**Before:**
`- Ruling(user, 2026-11-20): PLAN-001's stale runner wording (\`compose down\`, old helper names, moved line anchors) is ignored: "ignore". \`brain-design-implementation\` is not asked to refresh it. INC-7 is built from this record's 2026-11-20 second refresh and the current \`run.sh\`, not the plan's line numbers.`

**Preview:**
`- **2026-11-20 · user · INC-7:** Decision: "ignore" stale PLAN-001 runner notes (\`compose down\`, old helpers, moved line refs); no design-plan refresh requested. Basis: this record's second 2026-11-20 refresh + current \`run.sh\` (not PLAN-001 line refs).`


## Producer routing

| File | Owner |
|---|---|
| `01-brief/` | `brain-brainstorm` |
| `02-specifications/` | `brain-write-spec` |
| `03-components/` | `brain-decompose-feature` |
| `04-implementation-plans/` | `brain-design-implementation` |
| `05-tasks/` | `brain-write-tasks` |
| `features/<feature>/execution.md` | `brain-implement`, documentation-only |
| `planning/` and reviews/diagnoses | Their respective producing skill |
