# Security review details (v4)

> For complicated or high-risk work in this area, also load `../../brain-init/references/high-risk-engineering.md` as a **situational** checklist. It preserves technical safeguards, not old approval or automatic synchronization steps.

Trace the complete relevant trust boundary, identities/roles, inputs, persistence, authorization enforcement, validation and output sinks through actual code, configuration and tests. Consider realistic injection, unsafe deserialization, authentication/authorization gaps, exposure of secrets and sensitive data, replay/concurrency, and unsafe defaults only when relevant. Try to disprove suspected vulnerabilities before reporting them.

Provide precise evidence, exploit conditions, impact and proportionate mitigation, and identify untested assumptions/residual risks. Never access production secrets or perform destructive testing without authorization. User decisions are required for consequential security-boundary changes, but there is no document-approval ceremony. Save a report only when useful/requested and never automatically invoke `brain-update`.

## Comprehensive security-review protocol (when the scope is high risk)

1. **Bound the system and assets:** identify actual actor privileges (including unauthenticated/other-tenant actors), sensitive assets, entry points, enforcement locations and relevant deployment/configuration. Follow the *complete relevant* trust boundary across callers, middleware, database and outbound sinks, even when code crosses the requested component.
2. **Trace data and authority:** untrusted input to validation and execution sinks; identity/session to authentication and resource-level authorization; state and tenant ownership across services; secrets injection/use/rotation/logging; external API and model/tool/connector transmission; serialization and persistence. Inspect actual tests and config. Never copy raw credentials, sensitive payloads or production secrets into reports.
3. **Hypothesize realistic abuse:** for each candidate give actor/prerequisites, controllable input or privilege, reachable path, absent or bypassable control, impact and expected defense. Consider injection, unsafe deserialization, access-control gaps, privilege escalation, leakage, replay, race conditions, insecure defaults and denial of service only where the code permits the scenario.
4. **Attempt disproof:** trace guards at all relevant layers; inspect supported platform/library versions and authoritative semantics where the claim depends on them; use safe local targeted tests or fixtures when authorized. A hypothetical flaw without a reachable chain is not a confirmed vulnerability.
5. **Report accurately:** distinguish confirmed vulnerability, credible risk under explicit assumptions and insufficient evidence. For each supported finding give exact path/line, trust boundary, exploit conditions, severity/impact, minimal mitigation and a verification/negative test. Identify verified controls and residual risks; do not declare the system categorically secure.
6. **Mitigate proportionately:** preserve existing security ownership and avoid unnecessary layers; require user consultation for consequential authentication, authorization, persisted data or product behavior decisions. Never access live secrets or perform disruptive/exploit testing without authorization.

This remains an optional specialized read-only review, not a mandatory v4 approval gate or blanket review on every implementation. Store a report only when useful or explicitly requested; never automatically invoke brain-update.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Detailed workflow — brain-review-security

Open only for the conditional modes identified in the current primary skill. This preserves the pre-simplification procedure; the current primary skill and shared policy have precedence on revised ordinary steps.


# Security Review

**Mechanical report storage:** When a durable security report is requested or required, use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --kind review --report-type security` for collision-free numbering and a blank report. Do not confuse file creation with evidence of security. See `${CLAUDE_SKILL_DIR}/../brain-init/references/deterministic-tooling.md` for the command contract, preview/authorization safeguards, and runtime fallbacks.


**Project context (current rule):** Follow `CLAUDE.local.md` §Project brain loading; read governing core decisions, feature evidence and related technical/source material. Search by behavior and source paths; when coverage is uncertain, broaden. Existing mandatory root/context-map instructions are superseded.

Evaluate credible threats to a **bounded, real system**. Follow `CLAUDE.local.md`. This is a focused security assessment, not a general code review (`brain-review-code` owns that) and not permission to modify code, permissions, credentials, configuration, or deployed systems.

Use it when security is an explicit concern or a change materially affects authentication, authorization, tenant isolation, secret handling, untrusted input, or sensitive-data flow, not as a mandatory stage for low-risk edits.

## 1. Establish the boundary

From the request and current repository evidence, identify:

- the behavior, change, component, or data flow under review;
- protected assets and sensitive information;
- actors and their actual privileges, including unauthenticated actors;
- entry points, trust boundaries, and enforcement points;
- deployment assumptions, configuration, and existing controls;
- applicable requirements, `.brain` root files, and ADRs.

Inspect only enough adjacent code and infrastructure to follow the **complete relevant trust boundary**. If the requested scope ends before an important enforcement point or sink, explain the needed extension rather than auditing the whole repository.

Separate **verified facts**, **documented design claims**, **unverified assumptions**, and **security questions**. An intended safeguard is not proof of enforcement; missing documentation is not proof of a vulnerability.

## 2. Trace the relevant flows

Trace untrusted input, privilege, credentials, and sensitive data from origin to decision points and sinks. Inspection points, as they apply:

- authentication and session identity;
- authorization at the operation or resource boundary, including ownership and tenant isolation;
- validation, parsing, canonicalization, and output encoding;
- privilege changes, external calls, and service-to-service trust;
- logging, telemetry, persistence, caches, backups, and deletion;
- secret injection, use, rotation, and exposure;
- model, tool, and connector transmission, including untrusted instructions;
- error responses and other disclosure paths.

These are places to look, not a checklist of findings. Do not assume a control is present or absent without evidence.

Do not copy raw secrets, tokens, personal data, or sensitive payloads into prompts or reports; record locations and control behavior instead. Do not access production secrets or run disruptive tests.

## 3. Develop and validate threat hypotheses

For each plausible issue, answer:

1. **Actor:** who can cause it, with what starting privileges?
2. **Reachability:** how does that actor reach the code or data?
3. **Failed boundary:** which control is bypassed or missing?
4. **Consequence:** which asset or guarantee is compromised?
5. **Evidence and counterevidence:** what supports or weakens the scenario?
6. **Validation:** what safe observation or test would confirm or reject it?

Use existing tests, targeted static inspection, local fixtures, non-destructive environments, and authoritative documentation. When a claim depends on library, platform, or protocol behavior, identify the installed version and verify against primary sources when available.

Classify each concern:

- **Confirmed vulnerability** — current evidence establishes a reachable security failure under stated conditions.
- **Credible unverified risk** — a realistic scenario exists, but a material premise or control cannot yet be established.
- **Assumption / missing evidence** — a security-relevant fact is unknown, without enough evidence to assert a specific risk.

Reject weak hypotheses rather than padding the report. If nothing material is supported, say so **within the inspected boundary and evidence**; never declare the system categorically secure.

## 4. Recommend proportional mitigations

For each confirmed vulnerability or credible material risk, propose the **smallest mitigation** that closes the boundary, using existing security ownership and project patterns. Distinguish necessary mitigation from optional defense in depth, and say how to verify the fix (authorization or tenant-isolation tests, malformed-input tests, disclosure checks, configuration or deployment verification). If mitigation requires a consequential product, security, or architectural decision, compare the real alternatives and ask the user to choose.

## 5. Report

Order findings by **practical risk**: plausible impact weighed against attacker prerequisites and reachability, not theoretical worst case. Severity is a reasoned project assessment, not a CVSS score unless one was calculated.

Format findings per `${CLAUDE_SKILL_DIR}/../brain-review-code/references/findings.md`, with:

- **Category:** Confirmed vulnerability | Credible unverified risk
- **Evidence and failure scenario:** include the actor, prerequisites, and reachability; distinguish observation from inference.
- Added fields: **Asset and trust boundary** (what is protected and where the failure occurs) and **Verification** (safe checks that would confirm the concern and validate a fix).


## Output

Deliver the review in the conversation. Write a durable report only when the user requests one or a workflow needs it for continuation.

Follow `${CLAUDE_SKILL_DIR}/../brain-review-code/references/report-storage.md` when saving: each report goes in `.brain/reviews/security/<NN>-<short-slug>/review.md`, never directly in the parent folder. Recheck relevant prior findings for repeat reviews. Redact sensitive values; include sources, scope limits, and the assessment date when claims are version-dependent. The report records evidence at the time of inspection; later fixes belong in the implementation plan (`.brain/impl_plans/`) or a new review.


Report the saved path when a file is created.
