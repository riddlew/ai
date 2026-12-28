# Compact writing rules for Brain Markdown

All Brain document producers use this standard for **new** content and the passages they revise. The separate, user-invoked `brain-compact` skill previews changes to **existing** records. Reducing word count is secondary to accuracy.

- **Write atomic, information-dense statements.** Prefer `decision → effect → basis` to narrating a conversation. Use concise bullets for isolated events, tables for repeated fields, and clear headings when needed. Avoid filler, duplicate background and cryptic shorthand.
- **Use grounded references, not copied context.** Reuse stable IDs, `SPEC-ID#REQ-ID` and source/ADR links to avoid repetition, but keep normative requirements, acceptance examples, binding constraints and exclusions **self-contained** where necessary. Don't replace an essential rule with only a reference.
- **Preserve all relevant facts.** Keep actor, date, scope, explicit wording of decisions/rulings, supplied rationale or risks, approval, status, dependencies, negative constraints, provenance/versions, commands and **actual results with revision**. Keep unresolved uncertainty visible. Never merge distinct historical events, erase checkpoints, or turn a reported outcome into a verified test.
- **Record deltas, not repeated histories.** Put each decision and verification in its owning document. Later updates can cite the earlier entry if its evidence remains accessible and complete; avoid repeating whole sessions. A linked summary is not authority to discard unique evidence.
- **No arbitrary word or token limits.** Longer text is justified for an exact protocol, failure path, API contract, or consequential rationale. Do not trade clarity for abbreviations.
- **Keep stable structural identity and authority.** Preserve IDs, genuine parents, requirements, governing decisions, source provenance and verified results. Historical status and parent hashes are inert; editorial changes require no child reapproval.

## Compact examples

**Ruling and basis:**
`- **2026-11-20 · user · INC-7:** Decision: "ignore" stale PLAN-001 runner notes (\`compose down\`, old helpers/line refs); no plan refresh requested. Basis: second 2026-11-20 execution refresh + current \`run.sh\` (not PLAN-001 line refs).`

Check whether ignored text is illustrative. If it is binding plan content, consult the user for unresolved material design instead of editing away the conflict.

**Requirement and example:**
`- REQ-004: Unknown YAML fields produce warnings; exit 0 if no other error.`
`- E3: Given one unknown YAML field, running the CLI reports that key on stderr and exits 0.`

**Verified increment:**
`- **INC-7 · 2026-11-20 · verified, awaiting user review:** \`test_yaml_warning.py -q\` PASS at `<revision>` (E3).`

Never merge independent later test runs or approvals into this checkpoint.

## Selecting durable knowledge

A candidate must meet at least one condition.

- It establishes required behavior the implementation alone cannot establish.
- It explains a consequential decision, trade-off or rejected approach.
- It would be expensive to rediscover repeatedly.
- Misunderstanding it could cause a serious defect.
- It constrains multiple components or future features.
- It captures an applicable obligation or exception from an important external authority.

Before adding a fact, check the relevant project documentation, decisions, ADRs, source maps and existing topics for equivalent coverage. If a current source already explains it adequately, link to the exact location only where a pointer helps. If coverage is partial, add only the missing constraint, applicability, consequence and evidence. Report conflicting authorities and preserve unresolved discrepancies. Never copy an existing explanation or create a parallel record.

Skip routine features, code inventories and obvious implementation details. Correct stale entries even when no new fact qualifies. Preserve material facts during compaction, distillation and migration.
