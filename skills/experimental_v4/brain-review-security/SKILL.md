---
name: brain-review-security
description: Read-only trust-boundary security assessment grounded in actual code.
---

# Security review

Default inline. Trace relevant entry points, trust assumptions, auth checks, sensitive data and output sinks using actual code/config/tests. Develop realistic threat hypotheses, attempt to disprove them, and report verified risks and mitigation with residual uncertainty. Do not access live secrets or run disruptive tests. Consult user before material security-boundary changes; no document approval workflow. Reports optional unless requested. Never automatically invoke `brain-update`. Read `references/security-review-details.md` whenever the assessment crosses multiple trust boundaries or concerns high-risk authorization, tenant isolation, sensitive data or security-critical contracts.

## Original v4 engineering procedure (without administrative gates)

These situational technical steps supplement the current workflow; they do not restore document approval states, automatic `brain-update`, mandatory plans, routine user checkpoints or execution-mode questions. Current instructions govern conflicts.

Assess an explicit security concern or a change affecting trust boundaries, authentication/authorization, secrets, untrusted input or sensitive data. Review the **complete relevant data/control flow**, not an arbitrary filename boundary.

## Workflow

1. Identify entry points, trusted/untrusted actors, data stores, sinks, enforcement points, failure conditions and applicable requirements. Inspect relevant code, configuration, tests and existing decisions.
2. Develop concrete threat hypotheses and trace exploit preconditions through validation, authority checks, canonicalization, output encoding, persistence, external interactions and sensitive-data flow. Try to disprove each; **do not invent vulnerabilities**.
3. Report actionable supported findings with evidence, impact, confidence and proportional mitigation. Clearly identify missing evidence, assumptions and residual risk; no categorical safety claim.

**Read when needed:** `${CLAUDE_SKILL_DIR}/references/security-review-details.md` for detailed threat modeling, vulnerability classes and report shape. Do not report an unverified hypothesis as a defect.
