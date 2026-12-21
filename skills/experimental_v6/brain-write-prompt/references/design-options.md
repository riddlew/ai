# Comparing architecture, patterns and engineering practices

Use when a design-related choice or review criterion materially affects the requested prompt. This is a decision aid, not a design-pattern mandate, independent architecture review, or authorization to edit. Evaluate the design lenses in `consideration-catalog.md` even if this detailed guide is not needed. Do not ask about every named pattern or require design discussion for a small settled task.

## Establish what the choice actually concerns

- Identify the actual problem (e.g., changing business rules, multiple implementations, external integration boundaries, lifecycle ownership, persistence invariants, coupling or independently deployable services). Inspect current code, tests, architecture decisions, conventions, requirements and known constraints when accessible; label unknown facts instead of inventing them.
- Separate **principles** (SOLID, KISS, YAGNI, DRY, cohesion and coupling), **paradigms/modeling** (OO, functional, procedural, data-oriented, DDD), **architecture** (layered, modular monolith, hexagonal, distributed), **patterns** (Strategy, Adapter, Repository, etc.) and **implementation practices** (testability, incremental refactoring, contracts). These can complement each other rather than being mutually exclusive alternatives.
- Determine whether a decision is already binding, open, explicitly out of scope, or a review criterion. Do not reopen settled architecture merely because another pattern could be used; if a concrete issue conflicts with a binding decision, identify the conflict and request direction.

## Compare the meaningful alternatives

1. Include preserving the current architecture or the simplest direct solution as the baseline, unless it cannot meet a stated requirement (explain why).
2. Choose only credible alternatives for the actual problem, generally two or three plus the baseline where useful. Include an incremental option when redesign would cause churn. Do not force a named pattern if straightforward code solves the problem.
3. Compare each using the same relevant criteria: correctness/invariants, fit with existing architecture and conventions, complexity, maintainability, testability, coupling/cohesion, extensibility for demonstrated needs, performance, compatibility, migration/churn, operational cost, team expertise, and risk/reversibility. Identify prerequisites, downsides and what each fails to solve. Do not invent numeric scores, effort estimates or benchmarks.
4. Explain a recommendation and the evidence/assumptions behind it. State conditions under which another option would be preferable and what missing information would change the comparison. If options are not genuinely comparable (e.g., DDD and hexagonal architecture), explain how they can be combined and identify the actual independent choices.
5. Present the comparison as a numbered material decision in the same batched clarification response; offer explicit choices and a deferral option. The user chooses, rejects or explicitly defers. Bulk approval of the displayed recommendation can settle a choice; silence, generic delegation or unselected alternatives do not. No hidden architecture decision or automatic redesign.

## Common decision examples

| Problem | Credible comparisons | Important trade-offs |
|---|---|---|
| Business logic becoming complex | Transaction Script vs richer domain model vs selective tactical DDD | Invariant enforcement, domain vocabulary, domain complexity, ORM coupling, migration and ceremony. Strategic DDD may still help define boundaries without adopting every tactical pattern. |
| External dependency contaminates core logic | Direct dependency vs narrow Adapter/Facade vs port and adapter boundary | Test seams, dependency direction, number of implementations, existing ownership, layer overhead and migration scope. |
| Several interchangeable algorithms | Direct conditional vs Strategy via function or object vs polymorphic types | Actual variation, readability, language idioms, complexity, dependency injection, testability and future requirements. |
| Growing application modules | Existing layered design vs vertical slices vs modular monolith with explicit boundaries | Cross-feature coupling, shared invariants, team ownership, deployment and incremental migration. |
| Distributed services | Modular monolith vs service split; synchronous calls vs asynchronous events | Independent deployability, latency, consistency, failure modes, monitoring, data ownership and operations. |
| Complex persistence | Direct ORM/Active Record vs Repository/Data Mapper and Unit of Work | Transaction boundaries, domain isolation, query complexity, duplicate abstraction and framework conventions. |
| Distinct read/write workloads | Conventional CRUD vs CQRS read model; independently consider Event Sourcing only if history/replay requirements warrant it | Consistency, duplication, event evolution, recovery, operational overhead and testing. |
| Existing hard-to-change code | Surgical fix vs focused refactor vs broader redesign | Current risk, churn, behavior preservation, characterization coverage, compatibility and demonstrable benefit. |

## Apply to the target prompt

- **Brainstorming or design exploration:** carry agreed preferences into the prompt; if the user defers selection, ask the target to investigate and compare the alternatives, recommend a direction with evidence and wait for the user's decision on consequential choices. Do not require a complete design during prompt writing.
- **Implementation:** encode selected design constraints and the allowed scope; if consequential choices remain open, require the target to stop affected implementation and consult. Selecting a pattern does not authorize unrelated refactors or breaking changes.
- **Code or architecture review:** decide review lenses and expected evidence, not a replacement design in advance. Ask the reviewer to distinguish a concrete correctness, maintainability, architecture or policy issue from a stylistic preference; tie findings to actual code, invariants, requirements or agreed conventions. For significant issues compare the smallest viable remedy, alternative remedies and trade-offs; recommend without applying fixes. No findings solely for missing DDD, SOLID, a named pattern or a preferred architecture. Respect existing review scope and authorization.
- **Small settled tasks:** preserve existing conventions, make proportional recommendations, and omit unnecessary pattern or architecture discussion.

Keep agreed practices in the generated prompt as strict constraints only when they are binding or explicitly selected as requirements. Otherwise phrase them as preferences, review lenses or questions to investigate. Do not record an ADR or change persistent instructions from this skill.
