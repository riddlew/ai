# Scenario guidance and target selection

The catalog applies to every scenario; these are additional lenses, not a replacement checklist. Select the intended downstream activity when clear. Never automatically invoke it; drafting its command is not execution authorization.

| Intended task | Focus of recommendations | Brain target when useful |
|---|---|---|
| Brainstorm a feature or design | Problem, desired behavior, non-goals, domain constraints, existing ownership, alternatives, compatibility, risks and collaborative test planning. Defer actual unresolved product/architecture decisions to brainstorming. | `/brain-brainstorm` |
| Small settled bug or feature | Preserve existing design, minimal change, precise reproduction or success case, affected behavior, focused regression, stop at scope. No mandatory spec/plan. | `/brain-implement` |
| Substantial implementation | Governing requirements, dependency order, minimal affected code, explicit scope/authorization, collaboration cadence, test strategy, rollback, review and Git boundaries. Optional plans only if useful. | `/brain-implement` |
| Design-sensitive pairing | Authorship (AI-led, developer-led or Learning Mode), what suggestions vs edits are allowed, review cadence and learning goals, separate inline/subagent selection. | `/brain-pair-program` |
| Technical planning | Settled decisions, selected useful artifacts, sources, requirement traceability, risk, dependency and handoff needs; no mandatory hierarchy or extra approval gates. | `/brain-write-plans`; `/brain-plan` for multi-session investigation/decision coordination |
| Refactor or modernization | Behavior preservation, surgical vs redesign, explicit boundaries, characterization tests, performance baselines, API/migration compatibility and incremental rollout. | `/brain-brainstorm` if direction open; `/brain-implement` if settled |
| Debugging or investigation | Reproduction, evidence, logs, version/environment, competing root causes, authorized experiments, fix at source, avoid masking symptoms; investigation is not fix authorization. | `/brain-diagnose` |
| Application test strategy/quality | Coverage scenarios, expected outcomes, test levels, fixtures, isolation, mutation, existing coverage, verification limits; assessment vs test-only edits vs execution. | `/brain-test plan\|implement\|run\|assess` (choose actual activity) |
| Code, architecture, security or MR review | Read-only assessment vs explicit scoped fixes, actual diff/base and requirements, review dimensions, severity, evidence, independent review only with opt-in, report format and re-review. | `/brain-review-code`, `/brain-review-architecture`, `/brain-review-security`, `/brain-review-merge-request` |
| Data/schema/API migration | Compatibility window, migration/backfill, mixed-version behavior, rollback, verification, consumers, data safety, operational ownership. | Brainstorm or implement according to settled decisions |
| Infrastructure/CI | Environment, credentials, deployment and downtime, blast radius, authorized tooling, reproducibility, rollback, cost, dry run, test cadence. | Brainstorm, diagnose or implement according to intent |
| Performance/reliability | Measurable baseline, realistic workloads, SLOs, stress/failure scenarios, constraints, instrumentation, validation and no invented targets. | Diagnose, brainstorm, test or implement according to intent |
| UI/UX | User flow, design references, layout, accessibility, loading/error/empty states, responsive behavior, performance and visual/manual validation. | Brainstorm or implement |
| Documentation or explanation | Audience, source authority, desired format, fidelity, actual vs planned behavior, code examples and ownership. | `/brain-explain-changes`, `/brain-write-plans` or `/brain-update` only for their applicable responsibilities |
| AI skill development | Trigger, scope, authority, behavioral pressure scenarios, RED/GREEN comparisons, actual agent evidence vs static contracts, authorized fresh-agent testing. | `/brain-test-skill` for behavioral testing, not application tests |

For generic agents, omit Brain-specific commands and express requirements directly. Preserve the user's intended workflow and never require a Brain to create a prompt. When the target is uncertain, include it in the batch with a recommendation rather than starting a separate interview. Keep prompt generation separate from the downstream skill's own decision and verification workflow.
