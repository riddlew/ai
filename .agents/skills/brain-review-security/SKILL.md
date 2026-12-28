---
name: brain-review-security
description: Examine a specific security-sensitive change, data flow, or trust boundary using current repository evidence and realistic threat scenarios. Use for authorization, credentials, untrusted input, sensitive-data processing, external integrations, or suspected vulnerabilities.
---

# Security Review

Resolve `${SKILL_DIR}` to this `SKILL.md` directory, including in references. Substitute its absolute path in commands before execution. Codex does not set this shell variable.

Assess an explicit security concern or a change affecting trust boundaries, authentication/authorization, secrets, untrusted input or sensitive data. Review the **complete relevant data/control flow**, not an arbitrary filename boundary.

## Workflow

1. Identify entry points, trusted/untrusted actors, data stores, sinks, enforcement points, failure conditions and applicable requirements. Inspect relevant code, configuration, tests and existing decisions.
2. Develop concrete threat hypotheses and trace exploit preconditions through validation, authority checks, canonicalization, output encoding, persistence, external interactions and sensitive-data flow. Try to disprove each; **do not invent vulnerabilities**.
3. Report actionable supported findings with evidence, impact, confidence and proportional mitigation. Clearly identify missing evidence, assumptions and residual risk; no categorical safety claim.
4. Never access production secrets, run disruptive tests or copy raw secrets/personal data into prompts or reports. Changes that alter security boundaries or contracts require an established user decision.
5. Deliver findings in the conversation. Save only if requested/required at `.brain/reviews/security/<NN>-<short-slug>/review.md` using `${SKILL_DIR}/../brain-review-code/references/report-storage.md` with `TYPE=security`; never automatically invoke `brain-update`.

**Read when needed:** `${SKILL_DIR}/references/security-review-details.md` for detailed threat modeling, vulnerability classes and report shape. Do not report an unverified hypothesis as a defect.

Return findings and outstanding review checkpoints tied to the reviewed revision and diff. A read-only participant reports to the owner. Only a separately authorized coordinator updates `brain-board`. Preserve report defaults.

**Recommended next step:** End the final user-facing reply with one concise, evidence-based next action, naming the appropriate skill or command when useful. If blocked, identify the missing information, prerequisite, or consequential decision instead of advancing; if complete, say no further action is needed. A recommendation is not authorization to execute another step. Keep it outside copy-ready deliverables.
