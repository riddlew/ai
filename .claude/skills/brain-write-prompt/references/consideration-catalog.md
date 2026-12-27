# Software engineering prompt consideration catalog

Read the entire catalog for every prompt, including small tasks and existing-prompt audits. Each lens is an internal review question, not a mandatory user question or a required section in the output. Mark established, irrelevant, safe default, material choice or explicitly deferred; investigate facts when possible. Surface every material omission in one batch, combining related decisions. Extend the catalog with domain-specific concerns; it is a baseline, not a ceiling. Do not turn suggestions into approved requirements. Help compare and choose relevant design options when useful to prompt preparation, without taking over the downstream design or implementation workflow.

| Lens | Questions and potential omissions |
|---|---|
| Objectives | What outcome, motivation, user problem, measurable success and explicit non-goals? Is the deliverable a recommendation, plan, diagnosis, patch or review? |
| Scope | Which components, users, environments, files and behaviors are in/out? Limit unrelated changes; define what must remain unchanged. |
| Existing code | Surgical edits vs incremental refactor vs redesign; preserve ownership, interfaces, naming, structure, style and established patterns; reuse existing helpers and tests; minimize churn; justify unavoidable changes and request approval before scope expansion. |
| Architecture | Boundaries, responsibilities, state ownership, lifecycles, dependencies, layering, modularity, coupling, extension seams; preserve agreed architecture or compare alternatives before changing it. |
| Code quality | Readability, naming, duplication, complexity, maintainability, idiomatic language, repository conventions, generated code, formatting and meaningful comments; avoid drive-by cleanup. |
| Design philosophy | Simplicity/KISS, YAGNI, SOLID, DRY, explicit vs implicit behavior, composition vs inheritance, pragmatic exceptions; choose priority when principles conflict. |
| Compatibility | Public APIs, ABI, wire/file formats, schemas, CLI flags, error codes, existing consumers, runtime/platform versions, old/new interoperability and backwards/forwards compatibility; deprecation policy. |
| Dependencies | Reuse project-owned functionality vs new libraries/frameworks, versions, dependency upgrades, licensing, supply-chain risk, lockfiles, installation authority and dependency budget. |
| Requirements | Functional/non-functional behavior, business rules, invariants, exact inputs/outputs, acceptance examples, edge cases, exclusions, source-of-truth documents and requirement traceability. |
| Assumptions | What is verified, assumed, unknown or contradicted? Investigate from actual source/tests/docs; request user choices only where facts cannot settle intent. Validate assumptions before acting. |
| Alternatives | Compare smallest viable change with materially different approaches; trade-offs, rejected options, opportunity cost, feasibility, reversible experiments and decision rationale. |
| Testing strategy | Appropriate unit, integration, contract, system, end-to-end, smoke, regression, load/stress/soak, security, hardware or manual checks; choose the smallest effective mix; real dependencies vs fakes. |
| Test quality | Independent expected outcomes, meaningful assertions, boundary/negative cases, failure and recovery, characterization, property-based/fuzz, golden vectors, concurrency, mutation testing, deterministic fixtures, isolation and cleanup; avoid excessive mocking and tautological tests. |
| Test workflow | Collaborative coverage planning before nontrivial implementation, test-first red-green, baseline checks, regression cadence, existing test conventions, test data, test ownership and evidence; explicitly discuss meaningful exclusions and limitations. |
| Security | Threat model, trust boundaries, authentication, authorization, least privilege, input validation, injection, secrets, cryptography, tenant isolation, abuse cases, secure defaults, dependency vulnerabilities. |
| Privacy | PII, consent, minimization, retention/deletion, redaction, logs, test data, data residency, regulatory obligations and third-party disclosures. |
| Performance | Latency, throughput, memory, CPU, storage, network, scalability, hot paths, benchmarking baselines, realistic workloads and explicitly agreed budgets; do not invent targets. |
| Reliability | Retry policy, backoff, timeout, cancellation, idempotency, ordering, deduplication, concurrency, race conditions, deadlocks, resource lifecycle, fault tolerance and degradation. |
| Error handling | Validation, domain vs infrastructure failures, exceptions, propagation, retryability, recovery, cleanup, user-visible errors, exit codes and diagnostic context. |
| Observability | Logs, metrics, tracing, health checks, diagnostic commands, alerts, dashboards, correlation, sensitive log redaction and operator troubleshooting. |
| Data management | Persistence, transactions, consistency, constraints, indexes, migrations/backfills, data loss prevention, backups, restore, rollout/rollback and compatibility during transition. |
| User experience | Usability, accessibility, localization, interaction consistency, loading/empty/error states, keyboard navigation, responsive behavior, user workflows and feedback. |
| Configuration | Defaults, settings precedence, environment variables, validation, feature flags, per-environment behavior, secret separation, compatibility and documented examples. |
| Infrastructure | Deployment targets, CI/CD, reproducible builds, IaC, environment parity, release order, staged rollout, monitoring, service dependencies and operational ownership. |
| Implementation workflow | Increment size, sequencing, task dependencies, checkpoints, progress tracking, existing plan reuse, direct implementation for settled work, no unnecessary planning stages, stop conditions and recovery. |
| Collaboration | When to discuss options, review diffs, request approval, report progress, present evidence or pause; user availability and preferred question batching; do not confuse document approval with code review. |
| Autonomy | Collaborative, guided or explicitly selected autonomous execution; routine reversible choices vs consequential decisions; escalation thresholds and stop conditions. |
| Decision authority | Who decides product behavior, architecture, public contracts and ownership? What is delegated? Which changes require explicit authorization? Preserve established approval and authorship rules. |
| Git workflow | Existing branch/worktree, preserve uncommitted work, base revision, logical commit boundaries, tell user when to commit, draft conventional or repo-style commit messages, PR/MR title/body, review scope; distinguish drafting/suggesting from actual stage/commit/push/open/merge authority. |
| Documentation | README, usage, API reference, change log, migration guide, examples, diagrams, ADRs, feature documents, source references, inline comments; update only affected owned docs; no invented approval stages. |
| Verification | Exact relevant build/test/lint/type/format/static/security checks, CI, manual validation, baseline vs regression, expected evidence, unavailable checks; distinguish passed, failed, blocked and not run. |
| Code review | Self-review vs independent review, actual diff against correct base, requirement traceability, unintended changes, repository fit, severity, prioritization, re-review of fixes and ownership. |
| Delivery | Expected artifact(s), output format, copy-ready text vs files, code diff, report, examples, commands, acceptance evidence, handoff, PR/MR draft; concise final summary and unresolved issues. |
| Context management | Relevant files, symbols, sources, task/feature IDs, branch, existing plans, context boundaries, freshness, multi-session handoff and optional compaction; no wholesale context dumps or private notes access. |
| Agent orchestration | Inline default vs explicit subagent opt-in, independent review requirements, model/effort, parallelization, dependencies, isolation and pairing authorship; no automatic mode/model switches. |
| Tool restrictions | Read-only vs edit authorization, allowed commands, filesystem boundaries, network/external services, costly checks, production access, credential handling and permitted dependencies. |
| Risk management | Destructive/irreversible operations, data or availability impact, blast radius, approval gates, rollback, mitigation, recoverability, escalation and stop conditions. |
| Technical debt | Fix only directly necessary debt, document/defer unrelated issues, distinguish defects from preferences, avoid blanket refactors and track follow-up only when useful. |
| Future extensibility | Known future requirements, stable extension points, intentional limits, avoid speculative abstraction or redesign; distinguish actual requirements from possibilities. |
| Resource constraints | Time, cost, tokens, reasoning effort, model selection, build duration, runtime resources, budget for investigations and risk-proportionate depth. |
| Instruction precedence | Project policies, user-confirmed decisions, authoritative sources, task-specific constraints, conflicting records and supersession; avoid duplicating or contradicting inherited rules. |
| Completion behavior | Definition of done, when to stop, partial results, open decisions, blocked/unverified scope, final report and handoff; never claim unobserved success. |

## Software design principles, patterns and architecture

Use these lenses in addition to the general catalog. They are candidates to evaluate, not mandatory architecture or review findings. For relevant material decisions, read `design-options.md` and compare viable alternatives in the same clarification batch.

| Lens | Questions and potential omissions |
|---|---|
| Object-oriented design | SOLID in context, encapsulation, cohesion, coupling, information hiding, composition over inheritance, substitutability, interface segregation, dependency inversion, Law of Demeter, Tell Don't Ask, ownership and behavioral invariants. |
| Functional and data-oriented design | Pure functions, immutability, explicit effects, referential transparency, algebraic data types, composition, pipelines, explicit error values, data layout and performance; trade-offs against mutable state and idiomatic OO or procedural approaches. |
| Domain-driven design (DDD) | Strategic vs tactical DDD; domain complexity, ubiquitous language, subdomains, bounded contexts, context maps, anti-corruption layers, entities, value objects, aggregates, invariants, domain services/events and repositories; distinguish rich domain models from simple CRUD or transaction scripts. |
| Application architecture | Existing architecture, layered/N-tier, modular monolith, Clean Architecture, hexagonal architecture (ports and adapters), Onion Architecture, vertical slices, feature-first modules, MVC/MVP/MVVM; choose boundaries and dependency direction based on actual needs. |
| System architecture | Monolith vs microservices, service-oriented architecture, event-driven, message-oriented, client/server, serverless, pipelines and plugins; independent deployment, ownership, network failure, consistency, scale and operational cost. |
| Creational design patterns | Factory Method, Abstract Factory, Builder, Prototype, Singleton (global-state and testability risks), dependency injection; prefer direct construction where sufficient. |
| Structural design patterns | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy; identify the actual boundary, variation or composition problem before introducing indirection. |
| Behavioral design patterns | Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor; compare simple control flow or language-native constructs, avoid hypothetical extension points. |
| Enterprise application patterns | Repository, Unit of Work, Data Mapper, Active Record, Identity Map, Service Layer, Transaction Script, Domain Model, CQRS, Event Sourcing, Specification; evaluate actual transaction, query, persistence and domain constraints. |
| Integration and distributed patterns | Saga, transactional outbox/inbox, idempotent consumer, circuit breaker, bulkhead, retry/backoff, pub/sub, request/reply, API gateway, anti-corruption layer, strangler fig; consider delivery guarantees, failure, observability and operating complexity. |
| State and concurrency patterns | Explicit state machines, actors, producer/consumer, queues, ownership, locks vs immutable messages, structured concurrency, reactive streams and backpressure; lifecycle, cancellation, ordering and correctness. |
| Refactoring and evolvability | Characterization tests, incremental extraction, seams, feature toggles, branch by abstraction, strangler migration, duplication vs premature abstraction, design for change only where justified, migration/churn budget. |
| Pragmatic engineering practices | Design by contract, fail fast vs recovery, least astonishment, explicit contracts, separation of concerns, dependency management, secure defaults, testability, readability, convention over configuration; distinguish established rules from optional style preferences. |
| Design review criteria | Correctness, invariants, ownership, coupling/cohesion, architecture fit, pattern appropriateness, overengineering, maintainability, testability and evidence of concrete risks; distinguish defects, policy violations, design trade-offs and optional improvements. |

## Additional domain and lifecycle lenses

| Lens | Questions and potential omissions |
|---|---|
| Reproducibility | Exact versions, toolchain, package manager, seed, platform, fixtures, reproducible commands, environment prerequisites, build artifacts and generated files. |
| Protocol and interoperability | Byte order, units, encoding, framing, schema versions, unknown fields, compatibility matrix, conformance fixtures, authoritative specification sections and interop tests. |
| Distributed and asynchronous systems | Partial failure, duplicate/out-of-order events, eventual consistency, clock skew, backpressure, message delivery guarantees, cancellation, ordering, topology and recovery. |
| Migration and release | Expand/contract sequencing, backfills, mixed-version rollout, downtime budget, feature flags, reversible operations, rollback verification, release notes and consumers' migration instructions. |
| Accessibility and internationalization | Relevant accessibility criteria, locale/timezone, formatting, RTL, keyboard/screen-reader behavior, translation ownership and fallbacks. |
| Developer experience | Local setup, IDE/tooling, discoverability, diagnostics, API ergonomics, examples, generated clients, maintainable test fixtures and contributor conventions. |
| Operational ownership | On-call and support needs, runbooks, alert routing, incident recovery, capacity planning, SLOs, deployment and maintenance responsibility. |
| Compliance and licensing | Applicable regulatory, accessibility, contractual, audit, licensing and organizational requirements; consult authoritative policies instead of inventing constraints. |
| External integration | External API quotas, versioning, authentication, sandbox vs production, contract drift, vendor failure, retries, test doubles, cost and data sharing. |
| AI and data systems | Data quality/provenance, evaluation datasets, baselines, leakage, nondeterminism, model/version, privacy, prompt injection, drift, costs and fallback behavior. |
| Hardware and embedded | Device/firmware variants, timing, resource limits, physical safety, simulated vs real-device checks, calibration and protocol conformance. |
| Experimentation | Hypothesis, comparison baseline, metrics, controlled variables, representative inputs, acceptable risk, decision criteria and explicitly authorized spike boundaries. |

Do not ask the user to preselect every design or test detail if the intended prompt is for brainstorming. Instead, ensure the prompt asks the downstream agent to explore that area and preserve open decisions. For implementation prompts, genuinely unresolved consequential choices must be explicitly deferred with a consultation/stop condition or resolved by the user; never convert them into agent discretion implicitly.
