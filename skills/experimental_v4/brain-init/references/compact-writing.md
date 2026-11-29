# Compact Brain writing (v4)

Preserve all material meaning with the least useful prose. Keep exact contract fields, negative constraints, distinctive decisions, source identity/version/section, relevant actor/date and verified evidence. Prefer a stable reference to copying an entire requirement, plan or source. Use concise lists/tables when useful, not a fixed size limit.

Each consequential decision has one authoritative home; handoffs, progress and topic maps reference it. Preserve document IDs, `parents`, requirement refs, `depends_on`, and explicit amendment `amends`/`supersedes`. Historical v4 `status` and `parent_hashes` may remain as archival metadata but are not generated, validated for approval, or updated on editorial changes.

Do not remove evidence or combine distinct test outcomes merely to shorten a document. Do not silently convert proposals to established choices. For substantive changes, clarify consequential user choices and write a narrow amendment when useful; do not require an approval-only interaction. `brain-compact` remains opt-in, preview-first.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Compact writing rules for Brain Markdown

All Brain document producers use this standard for **new** content and the passages they revise. The separate, user-invoked `brain-compact` skill previews changes to **existing** records. Reducing word count is secondary to accuracy.

- **Write atomic, information-dense statements.** Prefer `decision → effect → basis` to narrating a conversation. Use concise bullets for isolated events, tables for repeated fields, and clear headings when needed. Avoid filler, duplicate background and cryptic shorthand.
- **Use grounded references, not copied context.** Reuse stable IDs, `SPEC-ID#REQ-ID` and source/ADR links to avoid repetition, but keep normative requirements, acceptance examples, binding constraints and exclusions **self-contained** where necessary. Don't replace an essential rule with only a reference.
- **Record deltas, not repeated histories.** Put each decision and verification in its owning document. Later updates can cite the earlier entry if its evidence remains accessible and complete; avoid repeating whole sessions. A linked summary is not authority to discard unique evidence.
- **No arbitrary word or token limits.** Longer text is justified for an exact protocol, failure path, API contract, or consequential rationale. Do not trade clarity for abbreviations.

## Compact examples

**Ruling and basis:**
`- **2026-11-20 · user · INC-7:** Decision: "ignore" stale PLAN-001 runner notes (\`compose down\`, old helpers/line refs); no plan refresh requested. Basis: second 2026-11-20 execution refresh + current \`run.sh\` (not PLAN-001 line refs).`


**Requirement and example:**
`- REQ-004: Unknown YAML fields produce warnings; exit 0 if no other error.`
`- E3: Given one unknown YAML field, running the CLI reports that key on stderr and exits 0.`

**Verified increment:**
`- **INC-7 · 2026-11-20 · verified, awaiting user review:** \`test_yaml_warning.py -q\` PASS at `<revision>` (E3).`
