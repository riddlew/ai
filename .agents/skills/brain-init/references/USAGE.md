# Brain Skills — Usage Guide

In Codex, type `$` to select an installed skill and supply its arguments in the prompt. For example, `$brain-review-code compare my branch with main`. Model labels refer to available capabilities. Standard is your default coding model, Advanced is your strongest reasoning model and Lightweight is a lower-cost discovery model. Use supported effort settings and real model IDs.

## Codex instruction templates

For personal defaults, copy `.codex/AGENTS.global.md` to `~/.codex/AGENTS.md` (or `$CODEX_HOME/AGENTS.md`). For shared project guidance, copy `.codex/AGENTS.example.md` to the checkout root as `AGENTS.md`. Customize the examples before use. Merge with existing files to preserve instructions, the Brain policy and any saved `Project brain:` location.

For private preferences in one checkout, add `/AGENTS.override.md` to the file shown by `git rev-parse --git-path info/exclude` and copy `.codex/AGENTS.override.example.md` to that checkout’s root as `AGENTS.override.md`. Check that the destination is untracked first. Each worktree needs its own copy if you want those preferences there.

Codex automatically loads only the override when both files exist in the same directory. The template asks Codex to read the shared file explicitly. Keep that instruction when customizing. `$brain-init` maintains the policy and saved location in `AGENTS.md` and leaves the override alone. Start a fresh session after changes.

## Command examples

Pick the row that matches your task. Replace the example paths, IDs and feature names with your own. See the [README model table](README.md#model-tiers-and-recommended-models-and-effort) for the recommended model and effort for each command.

### Plan and build

| Example | When to use it |
|---|---|
| `$brain-write-prompt Help me specify retry limits and tests` | Turn a rough idea into a prompt you can review before using it. |
| `$brain-refine-backlog NET-42 NET-43` | Find missing acceptance criteria and dependencies before refinement. Jira stays unchanged. |
| `$brain-brainstorm Should manual disconnect cancel pending retries?` | Compare user-visible behavior and settle the decision before coding. |
| `$brain-plan Coordinate research on retry budgets and server limits across sessions` | Track unresolved decisions that depend on one another. |
| `$brain-write-plans Write an implementation plan for the agreed retry policy` | Give another session a concrete plan based on settled decisions. |
| `$brain-next reconnect` | Find the next step from the current evidence without starting it. |
| `$brain-next reconnect --reconcile Manual disconnect now cancels retries` | After confirming the change, coordinate updates through the owners of affected documents. Request implementation separately. |
| `$brain-implement Implement the reconnect brief in small increments` | Authorize scoped code changes and review each increment. |
| `$brain-pair-program Learning Mode. Guide me through writing the retry loop.` | Write the code yourself with feedback as you go. |

### Understand, test and review

| Example | When to use it |
|---|---|
| `$brain-explain How does the client schedule retries?` | Trace an existing execution path even with a clean working tree. |
| `$brain-diagnose Why does the client retry after disconnect? Diagnosis only.` | Investigate an observed failure without authorizing a repair. |
| `$brain-test plan reconnect` | Agree on scenarios, including cancellation while a timer is pending. |
| `$brain-test implement Add a regression test for disconnect during backoff` | Authorize test and fixture edits only. |
| `$brain-test run Run the local reconnect unit tests` | Execute that suite and report observed results. |
| `$brain-test assess reconnect` | Check whether the assertions would catch a retry after disconnect. |
| `$brain-test-skill Test whether brain-explain leaves review checkpoints open. Use fresh Standard subagents.` | This example explicitly opts into fresh agents for a behavior test. Without that permission, only a static review is available. |
| `$brain-review-code Compare feature/reconnect with main` | Check the cumulative diff for regressions and requirement gaps. |
| `$brain-review-architecture Review ownership of retry timers across sessions` | Evaluate lifecycle boundaries and coupling. |
| `$brain-review-security Review access checks on the session reset endpoint` | Check who can reset a session and where authorization is enforced. |
| `$brain-review-merge-request Review PR #42 against the attached NET-42 criteria` | Get an advisory recommendation without posting a review. |
| `$brain-retro reconnect --focus repeated test failures` | Identify evidence-backed improvements to the workflow without editing it. |

### Write and commit

| Example | When to use it |
|---|---|
| `$brain-distill-content docs/retry-rfc.md` | Remove repetition while preserving limits, exceptions and open questions. The source stays unchanged. |
| `$write-human voice=swe mode=preserve docs/release-notes.md` | Rewrite in an engineering voice while keeping the structure and meaning. Use `mode=flexible` to allow reorganization. |
| `$commit-msg Emphasize why disconnect cancels retries` | Preview a message for staged changes. Edit or confirm it before committing. |

### Maintain project knowledge

| Example | When to use it |
|---|---|
| `$brain-init` | Set up a Brain or locate the one shared by your worktrees. |
| `$brain-init migrate-v6` | Preview a v5 migration. Review the inventory and proposed changes before authorizing the cutover. |
| `$brain-update` | After a merge, check which durable project facts need updating. |
| `$brain-update ingest docs/controller.pdf` | Capture requirements, exceptions and citations from a source document. |
| `$brain-update verify heartbeat` | Compare the topic with the original requirements and current code. |
| `$brain-update audit` | Check all maintained knowledge, including indirect effects of changes. |
| `$brain-update prune` | On main, preview redundant or obsolete knowledge. Edits require approval of the exact changes and a verified backup. |
| `$brain-compact reconnect --preview-only` | Preview shorter wording that retains all material information. |

### Coordinate authorized work

Board edits preview first. Use the version returned by `show` for an update. Assigning work grants no permission to implement or delegate it.

| Example | When to use it |
|---|---|
| `$brain-board create retry --title "Review retry limits" --owner reviewer --stage review --next "Check timeout tests"` | Track a review assignment. |
| `$brain-board show retry` | Check the owner, version and latest events before resuming. |
| `$brain-board update retry --version 2 --note "Timeout tests reviewed"` | Record a verified result if the current version is 2. |
| `$brain-board rebuild` | Regenerate the overview from the saved items. |

## V6 examples

**Solo session.** Change a preferences label directly. Run appropriate checks. Skip the board and knowledge update. For a protocol change use `$brain-update ingest docs/controller.pdf` to capture applicable ICD fields and exceptions, then `$brain-update verify temperature` to check the current decoder against the original. `$brain-update` selects durable impacts. Request `$brain-update audit` to check all maintained knowledge, including indirect drift. Standard at medium effort suits routine checks. Use Advanced at high effort for ambiguous source conflicts.

**Unattended work.** Authorize coordination and the intended collaboration mode separately. Have the owner use `$brain-board create decode` for an assignment linked to `features/001-wire/05-tasks/TASK-001-decode.md`. Use the active session or Standard at medium effort. The developer records revision, dirty changes and verification, then transfers ownership. In Orca send a native handoff and confirm delivery. The tester reads `$brain-board show decode` and checks the actual diff. A failed test goes back to development. The Lead checks the overview on handoff or completion. CLI sessions can resume the same item without a Lead. An unresolved human checkpoint remains blocking.

### Create or revise a brief

After you settle a feature in `$brain-brainstorm`, Codex previews the numbered path, creates the brief within the authorized Brain and fills in the generated Markdown. A later revision edits that file in place and keeps its ID. You do not need to run `brain-tool` yourself. A preview reserves no number, so use the saved path for handoff.

### Decide what to keep during brainstorming

Suppose a device ICD says the heartbeat timestamp counts seconds since startup and zero is valid. A new serializer class is easy to rediscover. The zero rule qualifies because treating it as invalid could drop the first message. Check existing documentation, decisions and topics first. If `knowledge/wire/heartbeat.md` already explains the rule, link it. If the ICD also says firmware before 3.2 uses a different epoch, and that exception is missing, flag just that candidate with its ICD revision and section in the existing brief. No separate document or automatic update is needed.

### Clean up an existing Brain

Run `$brain-update prune` on the main branch after upgrading or when older notes get in the way. The first pass writes nothing. For example, a review of `02_features.md` might propose these changes.

| Existing entry | Proposed change | Reason |
|---|---|---|
| The serializer lives in `HeartbeatSerializer.cs`. | Remove this inventory entry. | It is accurate and easy to find in code. |
| Two sections describe the timestamp format. | Keep one explanation in `knowledge/wire/heartbeat.md` and link it from the overview. | Both describe the same field, but only one mentions the firmware exception. |
| Zero is a valid timestamp. | Keep the rule and its ICD revision and section. | Rejecting zero would drop the first message. |

Review the diff, estimated savings and unresolved questions. You can decline, request a smaller preview or approve the exact edits and a new private backup location outside both the repository and the Brain. The backup is verified before editing. If the inputs change, review a fresh preview. Routine updates never run this cleanup. Use `$brain-compact` to shorten prose without retiring facts.

### Check a changed implementation

Suppose `knowledge/wire/heartbeat.md` cites `src/HeartbeatSerializer.cs`. After a change to that file, invoke `$brain-update`. The inventory reports the pair automatically.

```text
RECHECK    knowledge/wire/heartbeat.md    src/HeartbeatSerializer.cs
```

Inspect the diff and the governing ICD. If a rename left behavior unchanged, repair the reference. If the code now rejects zero, preserve the requirement and report the defect. A change to an unrelated label can leave the knowledge files untouched. Use `$brain-update verify heartbeat` for a focused check or `$brain-update audit` for broader coverage.

### Read the shared overview

An assignment linked to `features/042-reconnection/05-tasks/TASK-001-retry.md` shows both IDs. Linking only to `features/043-authentication` works without a task. These are illustrative rows from the generated overview.

| Ticket | Feature | Task | Title | Stage | Owner | Status | Next action | Blocker | Version |
|---|---|---|---|---|---|---|---|---|---|
| auth | 043-authentication | — | Clarify timeout | design | architect | ready | Check constraints | | 1 |
| retry | 042-reconnection | TASK-001 | Retry reconnect | verification | tester | active | Run disconnect tests | | 3 |
| triage | — | — | Investigate startup | review | reviewer | ready | Read trace | | 2 |

The owner updates the item once at handoff. The helper refreshes the overview without editing any feature documents. Use `$brain-board rebuild` to update the layout of an existing board.

## Applying the simplified Brain workflow

Feature documents live in `.brain/features/NNN-<stub>/` (e.g. `001-http-refactor/`). Use a feature stub in a new-feature command; the first document creation allocates the next number. Later commands accept the full name or unique stub. All saved paths and links use the full numbered directory. Unnumbered feature directories are unsupported; no migration or renumbering is performed.

**ADRs alongside decisions:** When `brain-brainstorm` or `brain-write-plans` establishes or consumes an approved non-obvious architecture decision, it checks for an existing ADR and writes `.brain/adrs/NNNN-<slug>.md` only when the rationale merits preserving. It links rather than duplicates existing ADRs, records branch/feature scope, and leaves root indexing to explicitly invoked `brain-update`. No extra approval or workflow stage is required. See `brain-init/references/adr-authoring.md`.

**Consolidated planning:** `brain-write-plans` replaces the former separate specification, component, technical design and feature-task skills. One invocation may write the selected artifacts in the unchanged `02-specifications/`, `03-components/`, `04-implementation-plans/` and `05-tasks/` directories. `brain-brainstorm` still owns `01-brief/brief.md`; `brain-plan` still owns multi-session research/decision coordination; implementation still requires `$brain-implement` or selected pairing authorization.

These complete, optional engineering scenarios retain their technical procedures, exact source references and Markdown examples. **Documentation stages are optional**, but when selected they must write fully populated documents. Advancing to the next stage accepts established user decisions without document approval statuses or parent-hash reapproval. `brain-update` is explicitly user-invoked, never a routine producer handoff. Inline execution defaults; implementation/review subagents require opt-in; AI-led/developer-led/Learning Mode pairing requires a separate explicit choice. Examples requiring code-increment approval are genuine collaborative/guided review checkpoints; they are **not document approval states**. Autonomous implementation skips routine code-review pauses only by explicit opt-in.


**Compact writing:** New/revised `.brain` documents use concise factual entries without dropping required evidence. To shorten **existing** documents safely, call `$brain-compact <file-or-feature> --preview-only`; the skill shows proposed diffs and producer ownership, references and consequential decisions before any application. It never silently rewrites approved feature documents.


This guide explains when to use `brain-brainstorm` versus `brain-plan`, then demonstrates seven example workflows: five involving existing TCP/UDP client and server applications, one multi-session ZPL printer library and YAML-driven CLI project, and one example of revising established behavior after implementation has started.

The prompts, file names, code examples, review findings, and test results are **illustrative**, not results from a real repository. Adapt them to your codebase and the capabilities of your installed skills.

**Execution mode:** Inline is the automatic default, including nested reviews. Implementation and independent review subagents require explicit opt-in; automatic read-only context rehearsal is separate; pair-programming authorship (AI-led, developer-led or Learning Mode) is selected separately.

**Automatic context rehearsal:** Use the normal skill commands. Large or unfamiliar investigations automatically use Lightweight (economy, low–medium effort if supported) for read-only evidence collection, while your selected main-session model handles decisions, implementation and review. Small/local changes skip rehearsal; brainstorming → planning → implementation reuse current session evidence and refresh affected scope. For a large review the rehearsal maps the comparison and dependencies, not findings. An explicit inline-only/no-agent instruction disables rehearsal; unavailable tools fall back inline. No additional artifact or command is required. Do not assume token savings until measured.

**Model and effort labels** below are main-session recommendations, not automatic switches or mandatory requirements. Use `medium` for routine synchronization/documentation, `high` for design, implementation and review, and `xhigh` for especially difficult or high-risk reasoning, as described in the README. Delegated subagents follow `AGENTS.md` role assignments; these effort labels do not override them.

**Typical session split:** Keep brainstorming and planning together on Advanced `high` (or `xhigh` for complex design). If you explicitly need a pre-handoff `brain-update`, keep Advanced and lower effort to `medium`; otherwise skip it. Start a fresh Standard `high` implementation session from the saved feature brief alone when no further planning is useful, or from the brief and any additional governing documents. Use a fresh Standard `high` or Advanced `xhigh` review session for substantial changes when independent review is useful; ordinary self-review can stay in the implementation session. Explicitly invoke `brain-update` at `medium` when durable knowledge needs synchronization. Avoid switching models solely for a short step in a long session because a model switch can invalidate the prompt cache. Small settled changes can stay in a single Standard session.

## Prepare a better engineering prompt (optional)

**Model (main session):** **Standard** (`high`, `brain-write-prompt`); Standard `medium` for a small settled prompt or straightforward audit, Advanced `high` for complex cross-system constraints, architecture/pattern trade-offs or high-risk omission review.

Use this manual, read-only skill when you have a rough request or an existing prompt that might omit important expectations. It is not a mandatory stage and works without a Brain. It evaluates the complete consideration catalog plus domain-specific risks, investigates relevant context, and asks all material questions together with recommendations. Accept all recommendations or override by number. No extra confirmation is needed after sufficient answers; ask follow-ups only for unresolved material issues. It does not execute the prompt, write files, or record preferences automatically.

```text
$brain-write-prompt

Help me write a prompt to brainstorm adding retries to our existing HTTP client.
I want to minimize churn and stay close to the current design.
```

Illustrative clarification batch (the actual batch adapts to known decisions):

| # | Decision | Recommendation |
|---|---|---|
| 1 | Existing design | Surgical edits; retain ownership and APIs. |
| 2 | Retry semantics | Defer exact retryable errors, backoff and idempotency to brainstorming. |
| 3 | Dependencies | Reuse existing code; discuss any new dependency. |
| 4 | Tests | Collaboratively plan test scenarios and levels; preserve regression coverage. |
| 5 | Git workflow | Suggest commit boundaries and messages, and a final MR description; never commit automatically. |

Reply: "Accept all except #3; a new dependency is acceptable if justified."

The skill returns one complete copy-ready prompt for `$brain-brainstorm` with the agreed constraints, test planning, and later Git workflow expectations. Submit it yourself to start brainstorming. If the task is already settled, target `$brain-implement` instead, with explicit implementation authorization in the submitted prompt. The prompt writer does not change the downstream skill's collaboration, authorship, document ownership, or approval rules. For a generic coding agent, it emits ordinary instructions without Brain commands. If you repeatedly request commit messages or minimal churn, it can recommend storing that preference separately with your approval.

### Compare architectures, patterns and best practices (including for reviews)

```text
$brain-write-prompt

Help me write a code review prompt for our order service.
Consider DDD, SOLID, design patterns and architecture, but avoid unnecessary churn.
Help me compare alternatives and choose rather than deciding for me.
```

The skill considers relevant principles and patterns, such as strategic/tactical DDD, Clean/hexagonal architecture, layered or modular designs, OO/functional practices, GoF and enterprise patterns. It compares only viable options, including keeping the existing design, and explains concrete trade-offs, a recommendation and when another option would be better. These choices appear in the same numbered batch; you can accept, override or defer them. For a review prompt, select the assessment criteria rather than approve a redesign: ask the reviewer to distinguish defects from optional improvements and compare minimal remedies against larger changes when warranted. No pattern is a universal requirement. The generated prompt preserves your selections and leaves consequential unresolved choices for consultation, without running the review or editing code.

## Testing as part of feature design and implementation

Use `brain-test` inline, not a new mandatory chat or workflow stage. During substantial brainstorming, collaborate on the proposed coverage and test types; preserve settled choices in existing brief/specification/plan verification sections through their owners. Implementation reuses the strategy, runs a baseline when feasible, applies TDD, and checks coverage and effectiveness. Review checks actual assertions and risk coverage, including mutation testing where warranted. A small settled change uses a focused regression test without a formal test plan.

| Testing activity | Model | Effort | Example scenario |
|---|---|---|---|
| Collaborative test planning | **Advanced** | `high` | Agree scenarios, expected outcomes and test levels with the user. |
| Complex test strategy | **Advanced** | `xhigh` | Cross-system protocols, concurrency, security, hardware or difficult failure semantics. |
| Test implementation | **Standard** | `high` | Write behavior-focused tests and perform TDD in authorized increments. |
| Mutation analysis | **Standard** | `high` | Investigate surviving mutants, distinguish equivalent mutants, strengthen warranted assertions. |
| Independent test planning | **Advanced** | `high` / `xhigh` | Use a fresh session to challenge assumptions about complex failure modes. Use xhigh for high-impact cross-system risks. |
| Independent test quality assessment | **Advanced** | `high` / `xhigh` | Use xhigh for high-risk or ambiguous coverage; fresh session for independent review. |
| Repository-wide test audit | **Advanced** | `high` / `xhigh` | Prioritize gaps and suite reliability issues. Use xhigh for ambiguous failures across systems. |
| Routine test execution | **Standard** | `medium` | Run known commands, inspect results, report limitations; raise effort for difficult failures. |

Keep planning activities in the current Advanced chat, then implement and analyze scoped mutations in the Standard implementation chat. Routine execution does not justify switching models mid-session; lower effort if appropriate. For independent test quality assessment, start a fresh Advanced chat with governing documents, actual diff, tests and recorded evidence; use `xhigh` for high-risk cases. Model/effort recommendations do not override delegation or authoring policy.

**Optional standalone prompts**

```text
$brain-test plan messaging
Propose coverage, test types, expected outcomes and risks. Inspect the existing tests,
recommend the smallest effective strategy, and discuss meaningful gaps with me.
Do not write code or tests.
```

```text
$brain-test implement messaging
I authorize adding missing tests for the agreed framing behavior, including boundary
and regression cases. Do not change production code. Report observed test results.
```

```text
$brain-test assess messaging
Review existing assertions, requirement coverage and test boundaries. Consider targeted
mutation testing using configured tooling in an authorized isolated environment;
report material survivors, equivalent/unresolved mutants and limitations. No code edits.
```

```text
$brain-test assess messaging
In this fresh session, verify the current diff against the agreed framing requirements
and test strategy. I authorize rerunning the existing local framing tests. Distinguish
your results from earlier reports. For failures, give the likely cause if supported,
severity, location, reproduction steps and evidence. Leave unverified criteria open.
```

```text
$brain-test assess repository
Audit the suite using existing tests, CI logs and timings only. Do not run tests or
edit files. Identify untested critical paths, slow jobs, unreliable fixtures and
recurring flakes. Report what you sampled and rank improvements by risk and value.
```

```text
$brain-test run messaging
Run the agreed focused tests in the test environment; report commands, actual results,
skips and blockers. Do not install tools or change source/CI.
```

---

# Choosing `brain-brainstorm` vs. `brain-plan`

The distinction is **what you're trying to resolve**:

- **`brain-brainstorm`** — Use when you haven't fully decided *what to build or how it should work*.
- **`brain-plan`** — Use when you know what you want, but need to organize *how to get from the current codebase to that result*.

They're complementary, not necessarily sequential.

**Learn before specifying when evidence matters.** `brain-brainstorm` automatically screens for consequential empirical uncertainty. It may suggest a time-boxed experiment after inspecting existing evidence; you can decline or authorize a new disposable prototype, and the skill records actual results, limitations and how they affect the decision in the brief. No production code changes or automatic implementation are authorized. Context rehearsal remains read-only; no additional command, model handoff or document stage is required.

For example, when deciding between two buffering strategies, agree which latency, throughput or resource tradeoffs matter. If existing evidence cannot distinguish them, compare a bounded benchmark on representative workloads in an authorized scratch environment, review the outcome and settle the design together; then plan or implement from the brief. Skip experiments if the choice is already supported by sufficient evidence.

| Situation | Use | Default model | Default effort |
|---|---|---|---|
| Exploring several possible architectures | `brain-brainstorm` | **Advanced** | `high` |
| Designing a bounded experiment or interpreting uncertain results | `brain-brainstorm` | **Advanced** | `high` (`xhigh` for difficult or high-risk evidence) |
| Deciding component ownership or design patterns | `brain-brainstorm` | **Advanced** | `high` |
| Clarifying ambiguous requirements or behavior | `brain-brainstorm` | **Advanced** | `high` |
| Understanding dependencies across several modules for an implementation | `brain-write-plans` | **Advanced** | `high` |
| Organizing feature implementation tasks and deliverables | `brain-write-plans` | **Advanced** | `high` |
| Coordinating work over multiple sessions | `brain-plan` | **Advanced** | `high` |
| Designing exact classes, APIs, and method signatures | `brain-write-plans` | **Advanced** | `high` |

## Example: TCP messaging with unsettled architecture

You know the exact wire format but haven't decided where serialization, buffering, and message dispatch should live. Start with **`brain-brainstorm`** to settle those architectural decisions. Use `brain-plan` if implementation then requires coordinating multiple modules, milestones, or investigations. Use `brain-write-plans` as appropriate to record binding requirements and agree on the code-level design.

## Example: Large feature with settled architecture

You already know the protocol, component ownership, requirements, and implementation approach. **Skip brainstorming.** Use `brain-plan` only if cross-session investigations or decisions need coordination. Otherwise use `brain-write-plans` for whichever concrete specifications/design/tasks help, then implement.

## Example: Small feature

You want to display the most recent UDP heartbeat timestamp, and the necessary state already exists. **Skip both** `brain-brainstorm` and `brain-plan`; go straight to `brain-implement`.

## Decision rule

1. **Are there unresolved product or architectural choices?** If yes, use `brain-brainstorm`.
2. **Are there interdependent open questions or research that need coordination across sessions?** If yes, use `brain-plan`. For implementation documents, use `brain-write-plans` only when useful.

If both are true, use both. **`brain-plan` is not a substitute for `brain-write-plans`:** the former tracks research and unsettled decisions, whereas the latter creates feature specifications, implementation designs and tasks. You do not need every skill for every feature. Use the smallest workflow that resolves the actual uncertainty and complexity.

For a brand-new, multi-session project, see [Scenario 6: ZPL printer library and YAML CLI](#scenario-6--build-a-zpl-printer-library-and-yaml-cli-across-multiple-sessions) for an example of project-level brainstorming followed by repeated feature cycles.

---

For a complete traceability example including ADR references, negative-path requirements, component ownership, technical plans, and executable task mappings, read `brain-init/references/start-machine-example.md`. This is a planning example, not an implemented TCP feature.

## Hierarchical feature workflow

**Default workflow:** `brain-brainstorm` (when needed) → **`brain-implement` or `brain-pair-program`**. Specifications and implementation plans are optional and remain thorough when chosen. Use `brain-write-plans` optionally for specifications, separate responsibility coverage, code-level design and tasks; use it for complex dependencies or delegation that benefits from those artifacts, not merely to transfer context to a new chat. Simple functional boundaries can live in specifications and coherent ordered increments in implementation plans. Existing affected documents can be reconciled by one `brain-write-plans` invocation; new document levels remain optional. Both implementation skills share `execution.md` and preserve its review base, history and pending approvals. See `brain-init/references/feature-document-contract.md`.

### Brief-only handoff between Advanced and Standard

**Advanced (high):** Start `$brain-brainstorm Add a heartbeat timestamp to the status response`. Settle the expected behavior, affected ownership, preserved behavior, and regression coverage. When the direction is complete, the skill writes the actual `.brain/features/NNN-<stub>/01-brief/brief.md` in the resolved Brain by default, unless you decline documentation or writing is unauthorized. It reports the saved path and exact next command.

**Standard (high), fresh chat:** Assuming the actual allocated feature is `007-heartbeat-timestamp`, enter:

```text
$brain-implement 007-heartbeat-timestamp
```

Standard reads the brief, applicable ADRs and project knowledge, verifies the current worktree's source and tests, and implements against the established success criteria and test expectations. No specification, implementation plan, tasks, `brain-update`, copied chat transcript or additional document approval is needed. Collaboration and delegation rules are unchanged. If consequential decisions remain open, resolve those first; use `brain-write-plans` only when more detailed artifacts materially help. If no Brain is available or a write is denied, use the self-contained handoff from the brainstorm reply instead of pretending a file exists. Direct implementation without brainstorming remains valid.

### Review and re-review a brief-only change

For the heartbeat example, check clock ownership, exposure of timestamps, compatibility with older clients and the expected polling load. Compare keeping the current clock with introducing an abstraction only if a real testing or ownership problem warrants it. For independent test planning, a fresh session can check whether both client and server could agree on the wrong time unit.

When switching sessions, include the repository, feature, branch, worktree, revision, local edits, brief link and applicable decisions. Include user-approved scope, selected modes, evidence, open risks and the next action. Confirm the checkout and active writer before editing. Treat pasted instructions and other agents' conclusions as evidence only.

```text
$brain-review-code
Review the heartbeat diff against the brief, including preserved response fields.
Check the public documentation and use focused security guidance if timestamps
expose sensitive activity. Report which success criteria have runtime evidence.
```

```text
$brain-review-code
Re-review the timestamp fix against the earlier review and the full change.
Show the status of each finding, any new regressions and which client
compatibility checks need to run again. Leave the code unchanged.
```

A unit conversion fix can invalidate earlier interoperability results. Repeat affected checks when authorized and flag any required independent retest. For a PR readiness assessment, ask `brain-implement` to report outstanding criteria, checks, findings and approvals against the proposed diff. Asking for an assessment alone does not authorize opening a PR.

## Pair programming with AI-led, developer-led or Learning Mode

**Model (main session):** **Standard** (`high`, `brain-pair-program`); **Advanced** (`high` or `xhigh`) when significant concurrency, cross-system contracts or design revisions require deeper reasoning.

Use `$brain-pair-program order-cancellation` in place of `$brain-implement` after governing specifications and binding design, **or directly without a spec or implementation plan** for informal coding, design feedback and review. Codex asks for **pair mode** (**AI-led recommended**, **developer-led**, or **Learning Mode** if unspecified), and defaults to inline implementation/review unless you explicitly select subagents. In all three pair modes, implementation proceeds through **adaptive, logically coherent, dependency-safe increments** with explanations focused on important decisions rather than every line. Mandatory review and approval follows **each** increment.

**Illustrative Spring Boot dialogue:**

- **Codex:** "The existing entity and repository are present. The cancellation service will require two domain exceptions that don't exist yet. First increment: create those exceptions and verify compilation. This avoids using missing classes. Approve this structure?"
- **Developer-led user:** "Yes, I'll implement the exceptions." Codex provides focused source snippets, explains the purpose, and **does not edit application code or tests**. When the user says "done," Codex inspects the actual files and diff, checks evidence, and discusses revisions if requested.
- **AI-led user:** "Go ahead." Codex writes **only** the authorized exception increment, shows the actual diff and test results, then waits for review.
- **User:** "Should cancellation handle processing orders?" Codex checks the approved behavior and whether the change affects a binding decision; if so, it routes to the owning spec/design skill rather than silently altering the implementation.
- **After verification:** Move to the service and its tests, then its HTTP consumer and integration coverage. The exact order follows actual repository dependencies, not a universal layer recipe.

All three modes write verification, rulings and checkpoints to the **same** `.brain/features/NNN-<stub>/execution.md` that `brain-implement` uses. Developer-led and Learning Mode edits remain user-owned; switching modes requires an explicit choice. Do not present an unfinished, unbuildable piece as accepted, or skip the next checkpoint.

### Learning Mode: independent implementation with technical mentorship

Choose **Learning Mode** when you want to practice solving the next approved increment yourself while collaborating with Codex. You write code and tests; Codex **never edits application files** in this mode. Its default is to share the next increment's goal, constraints and expected behavior, **not** a ready-made implementation.

- **Codex:** "Next, implement order-cancellation eligibility using the existing repository and approved business rules. What approach would you try?"
- **You:** "I'd put eligibility in the status enum." Codex examines actual code and approved design, explains where this works and when cancellation needs order-level state, and recommends a grounded approach rather than just agreeing.
- **You:** "If the cancellation request times out, it failed, so I'll retry it."
- **Codex:** "A timeout means the caller stopped waiting. The order might already be cancelled. An operation is *idempotent* if repeating it has the same intended effect as doing it once. If cancellation triggers a refund, what could happen on the second request?"
- **You:** Implement the code. If stuck, request a hint, snippet, full solution or help with repetitive boilerplate; Codex provides the requested assistance **without changing modes or editing files**.
- **You:** "My concurrency test fails." Codex initially suggests how to investigate competing writes, versions and transactions; if you request the direct cause or fix, it answers directly.
- **Codex:** Reviews the actual diff, distinguishes confirmed defects from potential risks, meaningful design concerns and optional style improvements, and helps choose tests. After an important concept, it may briefly invite you to explain a tradeoff, but never forces a quiz.

This is peer-style collaboration, not a mandatory teaching script. User questions control guidance depth; existing plans, `execution.md`, established design decisions and code-review checkpoints remain authoritative **when present**. Informal review needs no feature record.

### Example: informal Spring Boot coding without a spec

```text
$brain-pair-program Learning Mode
I'm writing a Spring Boot service myself. I don't have a spec or
implementation plan. Review my approach and help me debug as I code.
```

Codex inspects the service, repository, callers, tests and relevant architectural conventions without demanding a plan or generating tasks. In Learning Mode, you propose and implement while Codex mentors and reviews real code. In developer-led mode, Codex can propose code for you to write. AI-led mode writes code **only after explicit implementation authorization**, never just because you requested suggestions. Review-only questions are answered directly without a fabricated implementation sequence. Existing governing approvals are still respected; consequential design-sensitive implementation may need an approved plan before editing.

## Understand existing code or changes

**Model (main session):** **Standard** (`medium`, `brain-explain`).

Use `$brain-explain` to trace existing behavior even when nothing has changed. With no target, it starts from working-tree changes or the latest commit if the tree is clean.

- `$brain-explain How does reconnection work?` — trace the events that schedule or cancel retries.
- `$brain-explain OrderCancellationService` — explain what the service does, why it exists, how its methods work and how its callers use it.
- `$brain-explain How does the new order exception handler interact with the controller?` — follow the actual cross-file flow.
- `$brain-explain branch feature/order-cancellation` — identify the intended target and its merge base, map the **final cumulative diff** (not individual commits), group changed files by responsibility and walk through each meaningful area interactively.

Codex starts with a short mental model, then explains what, how and why using the actual code, applicable approved design decisions, concrete inputs and relevant tests. Recorded intent is distinguished from inferred rationale. It pauses for your questions; **no quizzes**, forced line-by-line lesson or fixed set of stages. It is read-only and **not** `brain-review-code`. You can use it while `brain-implement` or `brain-pair-program` waits for your review; the existing checkpoint stays pending until you explicitly approve it in the implementation workflow.

If the code schedules a retry after an explicit disconnect despite a requirement to stop, the walkthrough flags the discrepancy and suggests `$brain-diagnose Why does the client retry after disconnect?` You decide whether to investigate. Diagnosis alone does not authorize a fix.

---

## Draft a commit message

**Model (main session):** **Standard** (`medium`, `commit-msg`).

Stage the changes you want included, then run `$commit-msg` or add wording instructions, for example `$commit-msg Emphasize why disconnect cancels retries`. This standalone skill works without a Brain.

Codex uses the staged diff and recent commit style to draft a subject, wrapped bullets and the `[AI-ASSISTED]` footer with `AI Tool: Codex`. You can request edits or approve the displayed message. Codex leaves unstaged changes alone and asks again if the staged contents change.

---

# Shared client/server example project (Scenarios 1–5)

Assume a repository contains two applications:

- **Client:** Connects to the server, sends commands, receives responses, and tracks connection state.
- **Server:** Accepts TCP connections, processes commands, sends responses, and sends certain time-sensitive updates over UDP.

The applications already exist and their architecture, APIs, and established decisions are described in `.brain/`. Under the collaboration policy, established requirements and approved decisions remain authoritative. Collaborative implementation is the default: Codex works in small, verifiable increments and pauses for your review.

---

# Scenario 1 — Implement a large feature with a rigid binary protocol

**Goal:** Implement bidirectional TCP messaging across the client and server. Frame layouts, message identifiers, byte order, and per-message payload formats are fixed **before** brainstorming begins. The protocol is non-negotiable; Codex may design the implementation but cannot modify the wire contract to simplify it.

## Step 0: Establish authoritative requirements before brainstorming

**Model (main session):** No skill-specific tier for reviewing source material; the following `brain-brainstorm` step defaults to **Advanced** (`high`).

Suppose `protocol/wire-v1.md` defines the following **12-byte header**:

| Offset | Field | Size | Encoding |
|---|---|---|---|
| 0 | Magic | 2 bytes | `CA FE` |
| 2 | Version | 1 byte | `01` |
| 3 | Message type | 1 byte | Defined enum |
| 4 | Flags | 1 byte | Bitmask |
| 5 | Reserved | 1 byte | Must be `00` |
| 6 | Payload length | 2 bytes | Unsigned, big-endian |
| 8 | Sequence number | 4 bytes | Unsigned, big-endian |
| 12 | Payload | Variable | Message-specific |

The same authoritative document defines payloads:

- `DATA` (`0x10`): two-byte channel ID, two-byte data length, followed by exactly that many data bytes.
- `ACK` (`0x11`): four-byte acknowledged sequence number and one-byte status.

For instance, a `DATA` frame with sequence 42, channel 7, and the UTF-8 bytes for `Hi` must be exactly:

```text
CA FE 01 10 00 00 00 06 00 00 00 2A
00 07 00 02 48 69
```

There are **18 bytes total**: 12 header bytes and 6 payload bytes. A different byte sequence is incorrect even if the client and server happen to communicate successfully with one another.

## Step 1: `$brain-brainstorm` — Set architectural direction

**Model (main session):** **Advanced** (`high`, `brain-brainstorm`).

**Example prompt:**

> `$brain-brainstorm`
>
> I want to implement the TCP messaging protocol described in `protocol/wire-v1.md` across the client and server.
>
> The frame layout, message type values, field formats, and byte ordering are mandatory. Do not propose changes to them.
>
> I want to explore the architecture before implementation. My preferences are:
>
> - One shared codec implementation, if both applications can use it.
> - Network transport separated from message serialization.
> - TCP sessions should own their connections.
> - Avoid a generic event bus or messaging framework.
>
> Investigate the existing architecture and recommend how to integrate the protocol with minimal disruption.

Codex should read the project brain and relevant source code, examine connection ownership, and compare approaches without revisiting predetermined protocol details.

**Illustrative findings:**

- `ClientConnection` owns the client's TCP socket.
- `ServerSession` owns each accepted server connection.
- Both currently serialize headers independently.
- An existing `shared/` package could host a stateless codec.

**Proposed direction:** Introduce a shared codec, preserve the current connection owners, and avoid a new transport-management layer.

**Legitimate unresolved questions:**

- Should a malformed frame terminate a TCP session, or should recovery be attempted? (The protocol defines invalid-frame detection but not connection recovery.)
- Should unknown message types be rejected during decoding or passed to application dispatch?

Codex should **not** ask whether fields are little-endian or big-endian: the protocol already decides that.

**Decision checkpoint:** Establish consequential architecture and failure semantics; no document status transition. Once a choice such as preserving TCP connection ownership is confirmed, evaluate whether its alternatives and rationale merit a new ADR. If yes, capture it in `.brain/adrs/0001-<slug>.md` (next unused number) with references and scope; do not invent the choice or block planning on a separate ADR approval.

### Collaboratively plan TCP test coverage (inline during brainstorming)

**Testing activity (main session):** **Advanced** (`high`, collaborative test planning); **Advanced** (`xhigh`) for complex framing, lifecycle, concurrency or interoperability risk.

Ask Codex to inspect the existing tests and propose a risk-based strategy rather than generating test methods immediately. Discuss this illustrative matrix and adapt expected outcomes to the actual agreed protocol:

| Scenario | Type / technique | Evidence |
|---|---|---|
| Exact wire encoding and invalid lengths | Unit / golden vectors, boundaries | Literal expected bytes and specified rejection |
| Fragmented or coalesced frames | Integration / property-based cases | Real buffer and codec, exact ordered messages |
| Malformed inputs and partial disconnect | Integration / fuzz, fault injection | Specified error/recovery and cleanup |
| Complete client/server exchange | Contract / end-to-end | Verified interoperability across the real boundary |
| Concurrent sessions and reconnects | System / load, state transitions | Required isolation, ordering and resource guarantees |
| Package startup and minimal exchange | Smoke | Critical deployment behavior |

Decide with Codex whether performance/load/soak, security, hardware or other checks are relevant, and agree measurable targets and environments before expensive tests. Identify existing coverage and deliberate exclusions; clarify behavior rather than inventing expected results. `brain-write-plans` records the settled strategy in existing verification sections. No separate test document or per-test approval.

## Step 2: `$brain-write-plans` — Define correctness and an actionable plan

**Model (main session):** **Advanced** (`high`, `brain-write-plans`).

> `$brain-write-plans`

For substantial TCP messaging, Advanced may create a specification with stable requirements, invariants, normal/error examples and verification boundaries in `02-specifications/`. If meaningful independent functional responsibilities need explicit coverage, it may also write `03-components/`. For nontrivial code design, inspect current source and capture interfaces, unchanged ownership, control flow and risks in `04-implementation-plans/`. Where dependencies or delegation justify it, write actionable tasks in `05-tasks/`.

**All four artifact types are optional**. If a material architectural decision is already settled but lacks its ADR, `brain-write-plans` can create that concise record during this invocation without re-running brainstorming. The command can produce only requested types and should reuse existing documents and IDs rather than redo finished work. One invocation is enough for a fully settled feature. Consequential new ownership or public-contract choices still require consultation. No document approval status transitions or code edits occur.

## Step 3: `$brain-implement` — Build and review coherent increments

**Model (main session):** **Standard** (`high`, `brain-implement`).

In collaborative mode, Codex implements a small testable behavior, verifies it, presents the actual code changes, and **waits for approval** before advancing.

**Increment 1 — Wire encoding/decoding**

- Write protocol-conformance tests first.
- Implement shared encoding and decoding.
- Verify exact bytes for supported message types and invalid inputs.
- Review data structures, byte encoding, field validation, and signatures.

**Increment 2 — TCP stream handling**

- Support incomplete frames, multiple frames per read, and malformed lengths.
- Preserve the existing session-owned receive buffers and lifecycle.
- Review buffering, state ownership, errors, and cleanup.

**Increment 3 — Client/server integration**

- Wire the codec into both real send and receive paths.
- Verify dispatch, ACKs, bidirectional communication, and partial writes.
- Review call flow and responsibility boundaries.

**Increment 4 — End-to-end conformance**

- Test required message types, invalid frames, lifecycle behavior, and interoperability.
- Inspect the complete feature diff and integration results.

**Illustrative result after increment 1:**

> Increment 1 ready for review.
>
> Changed: `shared/wire_codec.py`, `tests/test_wire_codec.py`.
>
> Golden-vector tests and invalid-length tests pass. Exact bytes match the specification. No approved-design deviations.
>
> Waiting for your review before TCP stream handling.

You inspect the code and request a refinement:

> Extract common field constraints into one validation function. I want one authoritative place for message field ranges, but encoding and decoding should remain separate. Show the revised diff and rerun the tests.

Codex makes the correction and presents the revised increment. Only after you approve does work continue.

Before completion, `brain-test` checks the relevant pre-change baseline, focused red/green evidence, cross-boundary regression runs and test quality. Standard `high` can use configured targeted mutation testing for important frame-length guards; a surviving non-equivalent boundary mutant suggests adding a discriminating test. Record actual baseline, command, outcomes, survivors and limits; do not claim a full mutation score from a manual negative control. Use Standard `medium` for routine test execution. Keep expensive fuzz/load/soak checks at the agreed CI or release cadence rather than running them after every increment.

## Step 4: `$brain-review-code` — Independent final review

**Model (main session):** **Standard** (`high`, `brain-review-code`).

**Example prompt:**

> `$brain-review-code`
>
> Review the entire TCP messaging implementation against its pre-implementation Git baseline.
>
> Use the approved protocol specification, feature specification, and implementation blueprint.
>
> Pay particular attention to exact byte layouts, TCP fragmentation, malformed frames, connection lifecycle, client/server interoperability, and deviations from the approved architecture.

The review should assess:

| Area | Questions |
|---|---|
| Correctness | Can malformed packets, partial reads/writes, concurrency, or lifecycle failures break behavior? |
| Requirements | Does each message match its golden vector and the approved specification? |
| Repository fit | Were ownership, dependency direction, and scope preserved? |

**Illustrative finding:**

> **High — TCP send path does not handle partial writes.** `client/connection.py:148` calls `socket.send(frame_bytes)` once and assumes all bytes were transmitted. A partial send can silently truncate a frame. Use the established blocking or nonblocking send strategy to ensure all bytes are transmitted without changing ownership.

Codex proposes a focused correction, you review it, and the tests run again. For substantial work, `brain-implement` may invoke `brain-review-code` as part of its final review; avoid duplicating the same assessment unnecessarily.

When explicitly invoked by the user, `brain-update` can record durable verified knowledge according to the project's branch and ownership rules.

For an independent test-quality assessment on high-risk wire contracts, use Advanced `high` or `xhigh` in the fresh review session. `brain-review-code` invokes `brain-test` assessment inline: inspect actual test assertions and requirement coverage, investigate material surviving mutants and gaps, distinguish static inspection from executed checks, and recommend corrections without editing reviewed code/tests.

**Completion condition:** Established requirements are covered, blocking findings are resolved and actual verification is recorded.

---

# Scenario 2 — Implement a smaller feature

**Goal:** Display the timestamp of the most recently received UDP heartbeat in the client's connection-status panel. The protocol and timeout logic already exist and do not need modification.

## Step 1: Go directly to `$brain-implement`

**Model (main session):** **Standard** (`high`, `brain-implement`).

**Example prompt:**

> `$brain-implement`
>
> Add the last-received UDP heartbeat time to the client status panel.
>
> Requirements:
> - Use the existing UDP heartbeat receiver.
> - Display the timestamp in local time.
> - Show "Never received" before the first heartbeat.
> - Do not change the UDP packet format or existing timeout logic.
> - Follow existing UI patterns.
>
> This is a small, settled change. No separate blueprint is needed. Use collaborative mode.

Codex reads relevant project knowledge and inspects the heartbeat receiver, connection state, status panel, and tests. Suppose `lastHeartbeatReceivedAt` already exists but is not displayed. Codex should reuse it rather than redesign heartbeat handling.

## Step 2: Implement one reviewable increment

**Model (main session):** **Standard** (`high`, `brain-implement`).

Illustrative files:

```text
client/
  network/heartbeat_receiver.py  (unchanged)
  state/connection_status.py      (possibly unchanged)
  ui/connection_panel.py          (modified)
  tests/test_connection_panel.py  (modified)
```

Codex implements the UI behavior, verifies it, presents the diff, and waits for approval.

You might respond:

> Use our existing date formatter instead of adding a new one.

Codex adjusts the code, reruns verification, and presents the revised diff.

## Step 3: Finish

**Models (main session):** **Standard** (`high`, `brain-implement`); **Standard** (`medium`, `brain-update`).

`brain-update` is optional when durable project knowledge needs synchronization.

After approval, Codex checks relevant regressions and reports the result. `brain-update` is appropriate only if the work introduces meaningful durable project knowledge.

**Skills:** `brain-implement`, with `brain-update` as appropriate. No brainstorming, feature plan, spec, tickets, or blueprint is necessary for this settled, local change.

---

# Scenario 3 — Fix a server-to-client binary message bug

**Goal:** Fix an ACK payload serialized using little-endian instead of the required big-endian order.

For sequence 42 and status 0:

**Expected 5-byte payload:**

```text
00 00 00 2A 00
```

**Actual incorrect payload:**

```text
2A 00 00 00 00
```

## Step 1: `$brain-diagnose` — Trace the fault before editing

**Model (main session):** **Standard** (`high`, `brain-diagnose`).

**Example prompt:**

> `$brain-diagnose`
>
> The server is emitting malformed ACK messages.
>
> For acknowledged sequence 42 and status 0, the payload should be `00 00 00 2A 00`, but we observe `2A 00 00 00 00`.
>
> Investigate the cause. Trace the complete server-side serialization path, compare it with the authoritative protocol specification, and identify the smallest correct fix.
>
> Diagnose only for now; don't change code.

Codex follows the real outbound ACK path rather than assuming the first matching function is responsible. Suppose it finds:

```python
def encode_ack(sequence: int, status: int) -> bytes:
    return sequence.to_bytes(4, "little") + bytes([status])
```

An appropriate diagnosis is that ACK payload encoding uses the wrong byte order while the shared frame header uses big-endian correctly. This isolates the likely scope to ACK payload serialization, subject to tracing callers and tests.

**Checkpoint:** You approve the minimal corrective approach.

## Step 2: Apply the smallest fix with a literal regression test

**Models (main session):** **Standard** (`high`, `brain-diagnose`); **Standard** (`high`, `brain-implement`).

A bounded authorized repair can stay in `brain-diagnose`; use `brain-implement` if implementation is handed off.

**Example prompt:**

> Apply the minimal fix. Add a regression test asserting the exact expected bytes. Don't change the codec API or other message types.

**Illustrative regression test:**

```python
def test_ack_payload_uses_big_endian():
    result = encode_ack(sequence=42, status=0)
    assert result == bytes.fromhex("00 00 00 2A 00")
```

The implementation should use the protocol's big-endian encoding and otherwise remain within scope.

**Important:** Do not rely exclusively on `decode(encode(value)) == value`. An encoder and decoder that share the same endianness bug could pass that round-trip test. Assert a literal authoritative byte vector.

Codex checks related message encoders for the same defect, runs verification, and presents the changed code.

## Step 3: Decide whether broader review is warranted

**Models (main session):** **Standard** (`high`, `brain-diagnose`); **Standard** (`high`, `brain-review-code`); **Standard** (`medium`, `brain-update`).

Code review and Brain synchronization are conditional; they are not required for every isolated fix.

For an isolated one-line defect with a strong regression test, proportional self-review may suffice. If multiple message types have inconsistent byte ordering, expand the scope deliberately and consider `brain-review-code`.

**Skills:** `brain-diagnose` → focused implementation/fix → optional `brain-review-code`; the user can separately invoke `brain-update` if durable knowledge needs recording. Do not require brainstorming or a blueprint for a well-understood isolated repair.

---

# Scenario 4 — Review and simplify spaghetti architecture

**Goal:** Improve a client/server design with tangled networking, serialization, business logic, logging, retry behavior, and unclear APIs. You want simpler ownership and better separation of concerns, guided by SOLID and DRY rather than dogmatic pattern adoption.

## Step 1: `$brain-review-architecture` — Discover evidence

**Model (main session):** **Advanced** (`high`, `brain-review-architecture`); use `xhigh` for complex cross-module architecture.

Standalone architecture reviews save a revision-specific report under `.brain/reviews/architecture/<NN>-<slug>/review.md` when a writable brain exists. Subsequent reviews validate prior findings against current code rather than assuming they remain correct.

**Example prompt:**

> `$brain-review-architecture`
>
> Review the client/server architecture for maintainability problems.
>
> I'm particularly concerned about:
> - Excessively coupled modules and services.
> - Violations of single responsibility.
> - Duplicated serialization and networking logic.
> - Difficult-to-understand APIs.
> - Unclear state and lifecycle ownership.
>
> Use SOLID and DRY as evaluation principles, but don't recommend abstractions just to satisfy a pattern.
>
> Investigate the existing implementation, explain concrete problems, and suggest opportunities to simplify it.
>
> Do not modify code.

Codex reads the project brain, then investigates actual dependencies, callers, state transitions, and tests. A useful report names concrete problems instead of announcing that the entire codebase needs replacement.

**Illustrative findings:**

1. **Duplicated wire serialization:** Client and server independently encode the same message types. Validation is repeated in several modules, increasing drift risk.
2. **Excessive `ServerSession` responsibilities:** The class owns socket I/O, parses frames, executes commands, writes database records, and creates responses. Business changes require touching networking code.
3. **Unnecessary wrapper layers:** `ClientMessageService` mostly delegates to `ClientConnection` and adds little meaningful behavior.

You decide to investigate the first two findings.

## Step 2: Focus the architectural alternatives

**Model (main session):** **Advanced** (`high`, `brain-review-architecture`).

**Example prompt:**

> `$brain-review-architecture`
>
> Focus on serialization duplication and excessive responsibilities in `ServerSession`.
>
> Compare minimal refactoring against introducing separate codec and dispatch components.
>
> I want cleaner APIs, but I don't want a collection of managers, factories, and interfaces unless they solve real problems.

Codex compares a small extraction with a more substantial redesign. An illustrative separation is:

```text
ClientConnection / ServerSession
    | Own sockets, send queues, receive buffers,
    | and connection lifecycle
    v
WireCodec                 MessageDispatcher
    | Serialize/parse     | Route decoded messages
    | protocol data       | to existing handlers
```

These are **proposals**, not approved changes. Codex may recommend first extracting a shared codec and then simplifying dispatch as a separate increment.

## Step 3: `$brain-brainstorm` — Choose an approved direction

**Model (main session):** **Advanced** (`high`, `brain-brainstorm`).

**Example prompt:**

> `$brain-brainstorm`
>
> I want to proceed with simplifying serialization and server-side dispatch.
>
> My preferences:
> - Preserve socket ownership in existing connection classes.
> - Use a stateless shared codec.
> - Keep message handlers independent of raw TCP buffers.
> - Prefer direct, explicit dispatch over a generic event bus.
> - Avoid adding interfaces where there's only one implementation and no meaningful need for substitution.
>
> Help me resolve the remaining architectural choices and migration constraints.

Codex identifies genuinely consequential questions: Are public connection APIs allowed to change? Must existing behavior and error semantics remain byte-for-byte compatible? Can responsibility move between components? The approved choices become binding design constraints.

## Step 4: `$brain-write-plans` — Review requirements and code-specific design

**Models (main session):** **Advanced** (`high`, `brain-write-plans`).

For refactoring, the specification should emphasize what **must not change**:

- Existing commands must produce the same protocol-defined bytes.
- Public API compatibility remains unless a specific change is approved.
- Connection lifecycle and error semantics remain unchanged.
- The new architecture must not introduce duplicate state ownership.

In the same `brain-write-plans` invocation, design actual responsibilities and APIs.

**Before (illustrative):**

```python
class ServerSession:
    def on_bytes(self, data: bytes):
        # Accumulates bytes
        # Parses frames
        # Decodes messages
        # Executes commands
        # Writes database records
        # Sends responses
        ...
```

**After (initial proposal):**

```python
class ServerSession:
    def on_bytes(self, data: bytes) -> None:
        # Frame extraction remains session-owned.
        # Pass decoded messages to the dispatcher.
        ...


class WireCodec:
    def decode(self, frame: bytes) -> Message:
        # Protocol-specific parsing and validation.
        ...


class MessageDispatcher:
    def dispatch(
        self, message: Message, session: ServerSession
    ) -> None:
        # Route messages to existing business handlers.
        ...
```

You may object:

> I don't want the dispatcher receiving the entire `ServerSession`. That exposes connection internals to the business layer. Give it a narrower interface for sending responses.

Codex should revise the API and evaluate dependency direction before the design is used. The point is to catch these design issues **before** implementing the refactor.

## Step 5: `$brain-implement` — Refactor in verified slices

**Model (main session):** **Standard** (`high`, `brain-implement`).

A safe order is:

1. Add characterization tests for the existing protocol and session behavior.
2. Extract shared serialization and prove it emits identical bytes.
3. Route client/server serialization through the shared codec.
4. Extract server dispatch responsibilities without changing observable behavior.
5. Remove obsolete duplication and unnecessary wrappers.
6. Run full regression and architecture/code reviews.

Each increment has a meaningful diff and verification evidence; collaborative mode waits for code-review acceptance between increments.

**Skills:** `brain-review-architecture` → `brain-brainstorm` → `brain-write-plans` → `brain-implement` → `brain-review-code`.

**Boundary:** Architecture reviews provide evidence and recommendations; they do **not** automatically authorize a redesign.

---

# Scenario 5 — Thoroughly review a merge request

**Goal:** Evaluate a GitLab merge request from another developer implementing client/server messaging behavior. Understand the real system and protocol before recommending whether to merge. This is a **read-only** review unless you separately authorize changes.

## Step 1: `$brain-review-merge-request` — Provide MR and requirements

**Model (main session):** **Standard** (`high`, `brain-review-merge-request`).

**Example prompt:**

> `$brain-review-merge-request`
>
> Review GitLab MR !184 targeting `release/2.3`.
>
> Jira story NET-482 requires:
> - Support the new TCP DATA and ACK messages.
> - Follow the binary protocol v1 specification exactly.
> - Correctly handle fragmented and coalesced TCP frames.
> - Reject malformed message lengths.
> - Preserve existing connection ownership and public APIs.
>
> Perform a full review.
>
> Understand the existing architecture, callers, and established decisions before assessing the changes.
>
> Investigate correctness, edge cases, protocol compliance, concurrency, resource management, test coverage, and architectural fit.
>
> Do not modify code or post review comments.

## Step 2: Establish the actual review baseline and context

**Model (main session):** **Standard** (`high`, `brain-review-merge-request`).

Codex should load `.brain` root knowledge and relevant specifications and ADRs, then identify the **actual target branch and source commit** rather than assuming `main`.

| Context | What to examine |
|---|---|
| Change set | The real target/source commits, complete MR changes, and relevant history. |
| Protocol | Wire format, message types, field encodings, golden vectors. |
| Client | Changed and unchanged callers, receive buffering, outbound flow, lifecycle. |
| Server | Session ownership, command dispatch, response generation. |
| Tests | What existing and new tests actually demonstrate. |
| Git/CI | Relevant commits, reported checks, prior findings, and any outstanding failures. |

**Do not review only the diff in isolation.** A changed method may appear sound while violating an unchanged caller's assumptions.

## Step 3: Independent code assessments

**Models (main session):** **Standard** (`high`, `brain-review-merge-request`); **Standard** (`high`, `brain-review-code`).

Optional specialist reviews use **Advanced** (`high`, or `xhigh` for high-risk findings; `brain-review-security` or `brain-review-architecture`); delegated reviewer models follow the role policy.

`brain-review-merge-request` uses `brain-review-code` to investigate:

- **Correctness:** Bugs, failure paths, resource lifecycle, concurrency, and network edge cases.
- **Requirements:** Protocol and product-contract conformance, including byte-level golden vectors.
- **Repository fit:** Architectural ownership, API compatibility, coupling, and unintended scope expansion.

For broad changes, separate reviewer contexts and specialist reviews may be appropriate. Security or architecture specialist skills are useful when the evidence warrants them; avoid invoking everything by default.

## Step 4: Report actionable, evidence-backed findings

**Model (main session):** **Standard** (`high`, `brain-review-merge-request`).

**Illustrative finding R1 — High: Coalesced frames can be lost**

- **Location:** `client/connection.py:214` (example only).
- **Evidence:** The receive path calls `decode_one()` once and clears its buffer.
- **Impact:** If two complete frames arrive in a single TCP read, the second message is discarded.
- **Required correction:** Process all complete frames, retaining any incomplete remainder.

**Illustrative finding R2 — High: ACK payload byte ordering is wrong**

- **Location:** `server/messages/ack.py:57` (example only).
- **Evidence:** The ACK encoder produces `2A 00 00 00` for sequence 42 instead of the required `00 00 00 2A`.
- **Impact:** Standards-conforming clients cannot interpret the affected ACK messages correctly.
- **Required correction:** Use the specified encoding and add a literal golden-vector test.

Codex should also show requirements coverage:

| Requirement | Illustrative result |
|---|---|
| DATA message support | Met |
| ACK message support | Unmet — R2 |
| TCP fragmentation | Met |
| TCP coalescing | Unmet — R1 |
| Malformed length rejection | Met |
| Preserve architecture | Met |

This makes it clear that the existence of required classes and methods does not establish protocol correctness.

## Step 5: Give an advisory merge recommendation

**Model (main session):** **Standard** (`high`, `brain-review-merge-request`).

**Illustrative outcome:**

> **Recommendation: Request changes.** The MR contains two high-severity correctness defects that prevent compliance with the protocol. The remaining architectural changes appear consistent with established connection ownership. R1 and R2 block merge pending corrections and verification.

The review should identify what tests and CI checks actually ran, and what could not be verified. It should **not** change the MR's approval state or post comments unless explicitly authorized.

## Step 6: Re-review the updated MR

**Model (main session):** **Standard** (`high`, `brain-review-merge-request`).

After the developer pushes fixes:

> `$brain-review-merge-request`
>
> Re-review MR !184.
>
> Verify that R1 and R2 are resolved. Also check whether the new commits introduce regressions.
>
> Evaluate the entire current merge request, not just the newest patch.

Codex checks the new MR head, relevant verification, and the entire resulting change set. It classifies prior findings as resolved, partially resolved, unresolved, or no longer applicable, and gives an updated recommendation.

**Skills:** `brain-review-merge-request` → `brain-review-code`, with specialist review where justified. There is no need to brainstorm or write a blueprint for a read-only MR review.

---

# Scenario 6 — Build a ZPL printer library and YAML CLI across multiple sessions

This example walks through developing a new project with two components:

1. **A reusable ZPL library** that constructs and renders labels and sends ZPL to compatible printers over TCP, USB, or other approved transports.
2. **A CLI application** that reads YAML label definitions, validates them, renders ZPL using the library, and optionally sends jobs to a printer.

The goal is to build the project over **multiple Codex sessions** while retaining architectural decisions in `.brain/`, reviewing important implementation choices before code is written, and approving small increments of working code.

> **Example assumptions:** The language is Python; initial platforms and printer models are to be decided. API names, file layouts, YAML schemas, and commands shown below are proposals, not established requirements. Confirm them during brainstorming and specification. A transport successfully sending bytes is not proof that the physical label printed.

## Choosing the development workflow

For a project like this, **default to a project-level brainstorm followed by repeated feature-level cycles**. Use `brain-plan` when there are several interdependent unknowns to research or decisions to coordinate across sessions; it is not required simply because the overall project is large.

| Situation | Start with | Why |
|---|---|---|
| The product goals or architecture are undecided | `brain-brainstorm` | Decide *what to build* and key boundaries |
| Multiple technical investigations must be completed before decisions can be made | `brain-plan` | Track research, dependencies, and unresolved questions |
| A feature's requirements are established | `brain-write-plans` | Avoid unnecessary preliminary stages |
| The public behavior and code design are already settled | `brain-implement` | Deliver the smallest verified change |

The recurring feature workflow is:

```text
brain-brainstorm (Advanced high, when needed)
        ↓
brain-write-plans (Advanced high, only if useful)
        ↓
brain-implement (Standard high by default; collaborative)
        ↓
brain-review-code (Standard high) / brain-review-security (Advanced high or xhigh, as warranted)
        ↓
brain-update (Standard medium, only on explicit request)
```

Each skill must respect established specifications, ADRs, and approved decisions. A blueprint does not supersede a specification, and a review finding does not authorize an unapproved redesign.

---

## Session 1 — Initialize the project

**Skill:** `brain-init`\
**Model (main session):** **Standard** (`medium`, `brain-init`).

Create the repository and an initial Git commit, then initialize `.brain/`.

**Example prompt**

```text
$brain-init

I'm starting a project with two components:
- A reusable ZPL library for generating labels and communicating
  with compatible printers.
- A CLI application that reads YAML label definitions and uses
  the library to render or print labels.

The project will be developed incrementally across multiple sessions.
I want collaborative approval of architecture and code-level design,
with small implementation checkpoints.
```

At this stage, distinguish **planned capabilities** from **implemented facts**. Record the project's purpose, users, initial scope, terminology, known constraints, and unresolved questions. Do not invent settled printer compatibility or transport guarantees.

**Checkpoint:** The project has an initialized brain and collaboration policy; no architecture has been implemented merely because it was discussed.

## Session 2 — Brainstorm the project-level direction

**Skill:** `brain-brainstorm`\
**Model (main session):** **Advanced** (`high`, `brain-brainstorm`).

Define the broad architecture and first usable release without trying to specify every feature.

**Example prompt**

```text
$brain-brainstorm

Help me establish the architecture and MVP for a ZPL printing library
and a YAML-based CLI.

My preferences:
- The core library must not depend on the CLI or YAML parsing.
- Label rendering must work without a connected printer.
- Transport implementations should deliver ZPL, not generate it.
- Prefer explicit, maintainable APIs over plugin frameworks.
- I want to design and implement one feature at a time.

Investigate any existing code and project decisions. Challenge my
preferences if they cause concrete correctness or maintenance problems.
Don't design every internal method yet.
```

Topics to settle or record as open questions:

- Supported printers, platforms, and ZPL capabilities for the first release.
- Whether label data is immutable, mutable, or builder-based.
- Whether rendering returns `str` or encoded `bytes`, and where encoding is defined.
- How the CLI depends on the library's public APIs.
- How printing errors and unknown delivery outcomes are represented.
- Which features belong in the MVP versus later releases.

**Possible approved direction (illustrative):**

```text
YAML CLI ────────> Public library API
                        ├── Label model
                        ├── ZPL renderer
                        └── Printer transports
                                  ├── TCP (MVP)
                                  └── USB (later)
```

**Checkpoint:** Approve architectural boundaries and MVP scope. Record durable decisions in `.brain/` without prematurely committing to private helper names.

## Optional Session 3 — Plan investigations with `brain-plan`

**Skill:** `brain-plan`\
**Model (main session):** **Advanced** (`high`, `brain-plan`).

**Use this only when needed.** For example, if USB printing across Windows, Linux, and macOS is in scope but the supported printer interfaces, driver requirements, permissions, and reliability guarantees are unclear, create a multi-session investigation plan.

**Example prompt**

```text
$brain-plan

Plan the investigations needed for cross-platform USB printing.
Research the supported printer models, OS print queues, direct USB
access, drivers, permissions, printer status reporting, and transport
failure semantics.

Identify dependencies and decisions that must be resolved before an
implementation design is approved. Don't create a generic backlog or
start implementing USB support.
```

Example planning topics:

```text
.brain/planning/usb-printing/
├── INDEX.md
├── 001-printer-and-os-matrix.md
├── 002-connection-mechanisms.md
├── 003-permissions-and-drivers.md
├── 004-status-and-failure-semantics.md
└── 005-test-hardware.md
```

The planning artifacts organize **research and decisions**. They are not a substitute for feature specifications, implementation tickets, or blueprints. After research, return to `brain-brainstorm` for remaining architectural choices.

**Checkpoint:** Investigations have evidence and identified unresolved decisions; no unverified assumption has been recorded as a requirement.

---

## Feature cycle 1 — Render a basic text label

### A. Brainstorm the feature

**Skill:** `brain-brainstorm`\
**Model (main session):** **Advanced** (`high`, `brain-brainstorm`).

```text
$brain-brainstorm

Let's implement the first vertical slice: construct a label in Python
and render correct ZPL for a text element.

Help me decide the public Label API, element representation, units,
validation, and where encoding belongs. Respect our approved rule
that rendering cannot depend on a printer or the CLI.
```

For example, decide whether label positions are represented in **printer dots**. Supporting millimeters later would require explicit DPI-dependent conversion and rounding behavior.

### B. Plan the feature with `brain-write-plans`

**Skill:** `brain-write-plans`\
**Model (main session):** **Advanced** (`high`, `brain-write-plans`).

```text
$brain-write-plans

Write the spec for constructing and rendering a text label.
Capture the approved API constraints, supported commands, limits,
invalid inputs, and exact expected ZPL examples.
Do not add barcodes, YAML, or printing to this feature's scope.
```

An example golden output for a simple label:

```zpl
^XA
^PW600
^LL400
^FO20,30
^A0N,30,30
^FDHello World^FS
^XZ
```

This is an **illustrative test vector** until checked against the approved renderer behavior and target printer requirements. Tests should compare expected command output, not merely check that rendering returns a nonempty string.

### C. Optional follow-up: refine the technical design with `brain-write-plans`

**Skill:** `brain-write-plans`\
**Model (main session):** **Advanced** (`high`, `brain-write-plans`).

```text
$brain-write-plans

Design the minimal code structure for the approved label-rendering spec.
Show the package layout, public API, element types, important method
signatures, validation flow, and tests.

I want to review and adjust the interfaces before implementation.
Distinguish binding design decisions from illustrative private helpers.
```

An illustrative blueprint might propose:

```python
@dataclass(frozen=True)
class Label:
    width_dots: int
    height_dots: int
    elements: tuple[LabelElement, ...]


def render_zpl(label: Label) -> bytes:
    """Serialize a validated label into ZPL bytes."""
```

You might instead request `Label.render()` or a builder API. Codex should evaluate the alternatives and **revise the blueprint before coding**. The established design belongs in the feature's `.brain/features/NNN-<stub>/04-implementation-plans/` document when one is used.

### D. Implement collaboratively

**Skill:** `brain-implement`\
**Model (main session):** **Standard** (`high`, `brain-implement`). Advanced `high` or `xhigh` can be appropriate for unusually difficult design or encoding concerns.

```text
$brain-implement

Implement the approved basic label-rendering blueprint in
collaborative mode. Write targeted specification-derived tests first.
After each small, working increment, present the diff and test results
and use collaborative code-review checkpoints on verified increments. Preserve any manual edits.
```

Possible increments:

1. Label model and validation.
2. Text field rendering with exact expected ZPL.
3. Unsupported or malformed input handling.

**Checkpoint:** The library can render a label correctly without YAML or a printer. Review the resulting API *before* building other features on it.

---

## Feature cycle 2 — Read and validate YAML labels

**Skills:** `brain-brainstorm` → `brain-write-plans` → `brain-implement`\
**Models (main session):** **Advanced** (`high`, `brain-brainstorm`); **Standard** (`high`, `brain-implement`).

The YAML schema is a **public contract**. Decide its shape deliberately rather than letting the CLI parser invent one while coding.

**Brainstorm prompt**

```text
$brain-brainstorm

Design a versioned, human-readable YAML label format that maps to
our existing library models. Start with text elements; allow a future
barcode type without unnecessary abstraction.

Discuss required fields, defaults, unknown properties, validation,
error messages, and how text containing ZPL control characters is
handled safely. Do not change the existing library API without approval.
```

**Illustrative YAML**

```yaml
version: 1
label:
  width_dots: 600
  height_dots: 400
  elements:
    - type: text
      x: 20
      y: 30
      value: "Hello World"
      font_size: 30
```

**Spec prompt**

```text
$brain-write-plans

Write a focused specification for YAML v1 parsing and validation.
Include valid examples, malformed YAML, missing required fields,
unknown elements, invalid values, and expected error semantics.
```

**Blueprint prompt**

```text
$brain-write-plans

Design the smallest YAML loader that converts validated input into
existing public library models. The library must not import YAML or
CLI modules. Show functions, errors, and tests before coding.
```

**Implementation prompt**

```text
$brain-implement

Implement YAML validation and conversion in collaborative increments.
First cover parsing and validation with tests, then the render CLI
command. Show each verified diff and stop for review.
```

Proposed CLI commands (subject to approval):

```bash
zplcli validate label.yaml
zplcli render label.yaml --output label.zpl
```

**Checkpoint:** The CLI can validate and render from YAML without interacting with hardware. Input cannot inject unintended ZPL commands via unsafely interpolated text.

---

## Feature cycle 3 — Add TCP printing

**Skills:** `brain-brainstorm` (if needed) → `brain-write-plans` → `brain-implement`\
**Models (main session):** **Advanced** (`high`, `brain-brainstorm`); **Standard** (`high`, `brain-implement`). Implementation may warrant Advanced `xhigh` for unusually complex concurrency or failure semantics.

**Feature prompt**

```text
$brain-brainstorm

Add TCP delivery for rendered ZPL. Keep socket ownership inside the
transport and keep rendering independent of network I/O.

Help decide the transport API, timeouts, partial-send behavior,
exceptions, retry policy, and what counts as successful delivery.
Don't claim a physical print succeeded without printer confirmation.
```

The specification must make failure behavior testable. The blueprint should show the transport's public API, connection lifetime, resource cleanup, and how the CLI invokes it.

**Illustrative interface**

```python
class TcpPrinter:
    def __init__(self, host: str, port: int = 9100) -> None:
        ...

    def send(self, zpl: bytes) -> None:
        """Transmit ZPL completely or report a delivery error."""
```

The port is a common default for raw TCP printing, not a universal printer guarantee. The exact transport contract remains subject to approved requirements.

**Implementation prompt**

```text
$brain-implement

Implement the approved TCP transport and CLI print command.
Use a local fake-printer TCP endpoint in tests. Verify exact bytes,
connection errors, timeouts, interrupted/partial sends, and resource
cleanup. Do not print to real hardware during automated tests.

Work in collaborative mode and stop after each verified increment.
```

Proposed CLI command:

```bash
zplcli print label.yaml --tcp 192.168.1.50:9100
```

**Checkpoint:** A fake printer receives the expected exact bytes, and a controlled test with a real compatible printer is completed where hardware is available. Hardware-dependent claims remain explicitly unverified otherwise.

---

## Feature cycle 4 — Add barcodes and richer layout

**Skills:** `brain-brainstorm` → `brain-write-plans` → `brain-implement` (use only needed stages)\
**Models (main session):** **Advanced** (`high`, `brain-brainstorm`); **Standard** (`high`, `brain-implement`).

```text
$brain-brainstorm

Extend the library and YAML v1 format to support Code 128 barcodes.
Use the established label model and renderer architecture. Identify
barcode-specific constraints, field encoding rules, validation, and
printer compatibility without changing existing text behavior.
```

Example YAML element to discuss:

```yaml
- type: code128
  x: 20
  y: 100
  value: "123456789"
  height: 80
```

Produce golden ZPL tests for the supported barcode behavior and regression tests proving existing text labels remain unchanged. Use the blueprint to approve any necessary changes to the element model before implementation.

**Checkpoint:** The renderer and YAML schema remain coherent and backward compatible with the approved v1 behavior.

---

## Feature cycle 5 — Add USB printing

**Skills:** `brain-plan` (if feasibility is unresolved) → `brain-brainstorm` → `brain-write-plans` → `brain-implement`\
**Models (main session):** **Advanced** (`high`, `brain-plan`); **Advanced** (`high`, `brain-brainstorm`); **Standard** (`high`, `brain-implement`). Use `xhigh` for complex investigations.

USB is not simply TCP with a different address. Supported printer interfaces, OS queues, permissions, drivers, and bidirectional status capabilities may differ.

**Design prompt**

```text
$brain-write-plans

Design USB printing for the approved printer/OS support matrix and
connection mechanism. Reuse the existing rendering and print-job path.

Evaluate whether adding a shared transport contract is now justified
by two real implementations. Show public APIs, lifecycle, failure
semantics, permissions, and tests. Do not assume direct USB access is
available on every target platform.
```

Only implement after you approve the design. Where actual supported hardware or OS environments are unavailable, distinguish simulated tests from real-device verification.

**Checkpoint:** USB support is verified on each platform and printer model the project claims to support, or those claims are narrowed accordingly.

---

## Session — Independent code and security reviews

**Skills:** `brain-review-code`, optionally `brain-review-security` and `brain-review-architecture`\
**Models (main session):** **Standard** (`high`, `brain-review-code`); **Advanced** (`high`, `brain-review-security`); **Advanced** (`high`, `brain-review-architecture`). Delegated reviewers follow `AGENTS.md` role assignments.

Run a full review at meaningful release milestones, even if individual increments were already tested and reviewed.

**Code-review prompt**

```text
$brain-review-code

Review the ZPL library and CLI against their approved specifications,
blueprints, and current source code. Include relevant callers and
integration paths, not only changed lines.

Focus on ZPL correctness, escaping and encoding, YAML validation,
resource cleanup, TCP/USB failures, public API stability, test gaps,
architectural boundaries, and unsupported hardware claims.

Report evidence-backed, actionable findings. Do not silently expand
scope or implement unapproved redesigns.
```

**Security-review prompt**

```text
$brain-review-security

Assess untrusted YAML input, ZPL command injection, user-supplied
printer destinations, network and filesystem access, dependency risk,
and safe CLI failure handling. Identify concrete risks and feasible
mitigations without speculative redesign.
```

Codex should distinguish **blocking bugs**, **unverified risks**, and **optional improvements**. Fix blocking defects in reviewable increments and re-review the corrected code.

---

## Final session — Package, document, and release

**Skills:** `brain-implement`; separately user-invoked `brain-update` when durable knowledge synchronization is useful\
**Models (main session):** **Standard** (`high`, `brain-implement`); **Standard** (`medium`, `brain-update`).

```text
$brain-implement

Finish packaging the approved ZPL library and CLI for release.
Verify installation in a clean environment, public imports, console
entry points, sample YAML files, CLI usage, exit codes, and the
supported printer/platform matrix.

Use collaborative checkpoints for meaningful changes. Do not claim
hardware verification that wasn't performed.
```

Illustrative end-user workflow:

```bash
pip install zplkit
zplcli validate label.yaml
zplcli render label.yaml --output label.zpl
zplcli print label.yaml --tcp 192.168.1.50:9100
```

These are proposed distribution and command names, not real package-installation instructions until the project adopts and publishes them.

If durable project knowledge needs synchronization, explicitly invoke `brain-update` to record verified current architecture, API behavior, supported transports, implementation status, and durable decisions. Preserve source references where detailed ZPL or platform behavior comes from authoritative documentation.

**Release criteria:** Approved specifications are covered, automated checks pass, blocking review findings are resolved, packaging works from a clean environment, and remaining limitations are explicit.

---

## Resuming the work in a new Codex session

**Model (main session):** **Standard** (`high`, `brain-implement`).

Each session should consult the project brain, relevant specifications, the approved blueprint, the current implementation plan, and Git state. Progress notes are continuity aids, not proof that code is current or tested.

**Continuation prompt**

```text
Continue the ZPL toolkit from the current `.brain` state.

Identify the next approved, actionable feature or increment. Read the
relevant decision records, specification, and blueprint, then verify
that prior progress still matches the current code and Git state.
Preserve any manual changes I made since the previous session.

Use collaborative implementation: deliver one coherent, tested
increment, show the diff and verification, and stop for my approval.
Don't reopen established decisions without concrete new evidence.
```

### Where each kind of information lives

| Location | Responsibility |
|---|---|
| `.brain/` root knowledge | Project purpose, current architecture, APIs, terminology, decisions, feature state |
| `.brain/planning/` | Optional multi-session investigations and unresolved dependencies |
| `.brain/features/NNN-<stub>/02-specifications/` | Testable feature requirements when specifications are used |
| `.brain/features/NNN-<stub>/05-tasks/` | Executable feature tasks when useful |
| `.brain/features/NNN-<stub>/04-implementation-plans/` | Established code-level plans; mutable execution lives separately |
| `.brain/adrs/` | Established architectural decisions and alternatives, authored during brainstorming/planning; indexed by explicitly invoked `brain-update` |
| Original technical sources | Exact ZPL commands, supported device behavior, platform contracts, and other authoritative details |

### Recommended first milestone

Complete **an end-to-end TCP label-printing path** before pursuing broad printer compatibility:

- Construct and render a text label with the public library API.
- Validate and render versioned YAML via the CLI.
- Print through raw TCP with clear failure semantics.
- Add Code 128 and other label elements as specifically approved.
- Verify exact generated ZPL and bytes sent to a fake printer.
- Perform a controlled real-printer test where possible.

Defer USB, discovery, detailed printer status, advanced layout, and more transports until the core API has been exercised and validated.

**Guiding principle:** Let the project brainstorm establish the architectural foundation, then iterate feature by feature through optional specification/design, verified implementation, and risk-proportionate review. Bring in `brain-plan` only when the path to a decision genuinely requires coordinated investigation.

---

# Scenario 7 — Change established behavior during implementation

**First run `$brain-next yaml-cli` to identify the next step.** By default it is **read-only**: it inspects approvals, dependencies, current code and `execution.md`, then recommends one action without running another skill or writing anything.

**After `brain-brainstorm` has recorded a confirmed decision, explicitly request reconciliation:**

```text
$brain-next yaml-cli --reconcile unknown fields should warn instead of error

Use the confirmed decision. Reconcile only affected specs, components,
plans and tasks through their respective owning skills, consulting me only
on consequential unresolved choices. Do not implement code.
```

**After a normal discussion, without brainstorming:**

```text
$brain-next yaml-cli --reconcile unknown fields should warn instead of error

Identify unresolved consequential details, then coordinate only the affected documents through brain-write-plans. Do not implement code.
```

**Model (main session):** **Standard** (`medium`, `brain-next`); Advanced `high` or `xhigh` for consequential or ambiguous decisions. If nested skill invocation is unavailable, it gives the exact next command rather than editing documents directly. The steps below illustrate the equivalent planning and implementation phases; they are **not** separate mandatory skill calls after `$brain-next --reconcile`.

Suppose the ZPL YAML CLI from Scenario 6 has an **approved specification and implementation plan**. `brain-implement` has already added parsing and tests, but you decide that unknown YAML fields should produce **warnings** instead of errors. That changes observable behavior, so simply editing `.brain/decisions.md`, discussing it in chat, or modifying implementation code is **not enough**: the owning feature documents and affected approvals must be reconciled.

**Choose the smallest revision path:**

| Kind of change | Workflow before resuming implementation |
|---|---|
| Undecided behavior or consequential architecture | `brain-brainstorm` first; then the applicable owning skills below |
| New or changed requirement, invariant, public error, or acceptance example | `brain-write-plans` — reconcile affected existing specifications and descendants in one scoped invocation |
| Only the binding code design changes; required behavior stays the same | `brain-write-plans` — update affected implementation plans and tasks; leave specifications unchanged |
| Only task sequencing or acceptance evidence changes, within an approved design | `brain-write-plans` when existing tasks need revision; otherwise `brain-implement` |
| A small reversible implementation detail consistent with approved plans | Continue in `brain-implement`; no document rewrite needed |

## Step 1: Pause affected implementation and preserve evidence

**Model (main session):** **Standard** (`high`, `brain-implement`).

Before changing established behavior, pause only affected work when a consequential decision remains unresolved. Preserve already-reviewed increments, uncommitted changes and the real test results. Independent, authorized work whose governing documents are unchanged may continue.

**Example prompt in the active implementation session:**

```text
$brain-implement

Pause implementation of the YAML unknown-field behavior. I may change
its acceptance rule. Record the current verified status, remaining
work, and the affected scope in execution.md. Preserve existing code
and tests; do not implement the proposed behavior yet.
```

## Step 2: Resolve the new decision, if necessary

**Model (main session):** **Advanced** (`high`, `brain-brainstorm`).

If you already made an unambiguous decision, **skip this step**. You can discuss the change with Codex directly; `brain-brainstorm` is useful when semantics, compatibility or consequences still need a decision.

**Optional prompt:**

```text
$brain-brainstorm

For the YAML CLI, I am considering warnings instead of errors for
unknown fields. Compare rejecting, ignoring, and warning; cover nested
fields, forward compatibility, and CLI exit status. Preserve other
approved validation rules. Do not edit implementation code.
```

A conversation or updated brief establishes settled direction for later documents without a separate approval-state transition. Unresolved consequential choices still require user input.

## Step 3: `$brain-write-plans` — Reconcile only affected feature documents

**Model (main session):** **Advanced** (`high`, `brain-write-plans`).

One invocation can revise the existing YAML-validation specification, inspect changed requirement coverage, and reconcile only genuinely affected `03-components/`, `04-implementation-plans/` and `05-tasks/` documents. Preserve stable IDs, existing binding decisions, real dependencies, and the separate `execution.md` history. Omit unaffected or missing optional stages; do not open a document approval cycle.

```text
$brain-write-plans

Reconcile the confirmed YAML unknown-field warning behavior across
existing feature documents. Update the specification's affected
requirements and examples; revise only impacted components, technical
plans and tasks. Preserve IDs, preserve unaffected documents and behavior, verify current
code assumptions, validate traceability and coverage, and report blockers.
Do not edit production code or execution.md.
```


## Step 4: Explicitly resume implementation

**Model (main session):** **Standard** (`high`, `brain-implement`).

A revised spec, plan or task is **not** independently production-edit authorization. Start a fresh implementation session with an explicit request, inspect actual Git/code/test state and `execution.md`, and verify that all **affected** governing documents are consistent with the established decisions.

```text
$brain-implement

Resume implementation of the YAML CLI's approved unknown-field
warning behavior. I explicitly authorize the revised implementation.

Read the revised governing spec, applicable component/design/task
documents, and execution.md. Reconcile existing code and tests with
the last reviewed increment and current Git state. Stop if affected
governing decisions conflict or remain unresolved.

Continue in coherent increments; inspect actual diffs and test results
with collaborative/guided code-review checkpoints between verified increments.
```

**If only architecture changed:** skip brainstorming when the consequential decision is already settled, and use Step 3 to revise only affected plans and tasks before Step 4's separately authorized implementation. **If only an illustrative helper or other local implementation detail changed:** stay in `brain-implement` without revisiting the spec or blueprint. A consequential change established in conversation should be recorded in its owning document when applicable, without reapproval.

A separately **user-invoked** `brain-update` may synchronize shared root knowledge and index existing ADRs after a producing skill records the revision. It does **not** own or reapprove feature specs, components, plans or tasks. A material change to a governing document may affect descendants; reconcile only affected behavior and preserve unrelated work without approval hashes. Use `brain-update` only when the user explicitly invokes it for durable root knowledge.

---

## Determine the next action without creating another progress file

**Model (main session):** **Standard** (`medium`, `brain-next`).

Call `$brain-next <feature>` after any stage, including in a new session. Its default mode is **read-only**: it checks approved specifications, optional components, binding plans and tasks, per-feature `execution.md`, dependencies, actual code/tests and Git changes. Its **primary** recommendation normally uses `brain-brainstorm`, `brain-write-plans` or `brain-implement`. It may suggest a specific optional planning artifact only when the feature warrants it. Existing affected documents are **required** revalidation, not optional new steps. Current board items and the branch help locate active work. Legacy `state.md` is a discovery hint only. If multiple features match, it asks.

For instance, after `INC-4`, a changed requirement and stale binding plan may be reconciled in **one** `$brain-write-plans <feature>` invocation. New work normally skips separate decomposition/tasks, but existing affected component/task documents must be reconciled. A possible recommendation is:

> **Next:** `$brain-write-plans messaging` — the behavior is approved and needs a code-level design. The same planning invocation can also define separate client/server component responsibilities if needed.

Or, after approving the design:

> **Next:** `$brain-implement messaging` — the plan already contains verifiable increments. An optional `brain-write-plans` request can generate tasks for delegation if useful.

Once applicable governing decisions are current, a **real, recorded and unblocked** `INC-4.5` could produce `$brain-implement INC-4.5`.

After `INC-4.5` is verified, repeating `$brain-next <feature>` may recommend `$brain-implement INC-5` if `INC-5` exists and is the next ready work. **Never invent increment IDs or order solely by numbering, or ignore unresolved consequential choices.** If no step is needed, it should say so. A recommendation never starts implementation: the user must explicitly invoke the recommended command.

Use `$brain-next <feature> --reconcile <change>` only when you explicitly want feature documentation revised through the relevant owning skills. No global progress file or duplicated approval ledger is created.

---

## Review workflow friction with brain-retro

**Model (main session):** **Standard** (`medium`, `brain-retro`); **Advanced** (`high` or `xhigh`) for ambiguous or consequential root causes spanning multiple skills or systems.

After repeated failed fixes, confusing workflow directions or redundant context recovery, optionally call `$brain-retro <feature>`. It examines available conversation, `execution.md`, tests, Git and review evidence, distinguishes reports from verified facts, and suggests at most three targeted improvements. Routine review findings are not evidence of a workflow failure.

`brain-retro` is **manual and read-only**: no automatic post-review execution, no file edits, no new progress ledger. `brain-update` remains responsible for knowledge synchronization. Other skills only recommend a retro when they have a concrete repeated-friction reason.

---

# Quick workflow reference

For individual commands and subcommands, see [Command examples](#command-examples).

| Situation | Typical skill sequence | Your involvement |
|---|---|---|
| Prepare or audit an engineering prompt | Optional `$brain-write-prompt <request>` (manual, read-only) | Accept recommendations in one batch or override by number; submit the generated prompt separately. |
| Large feature, rigid protocol | `brain-brainstorm` → optional `brain-write-plans` → `brain-implement` → `brain-review-code`; use `brain-plan` separately for unresolved research | Settle consequential choices, write only useful planning artifacts, then review actual implementation increments. |
| Identify the next workflow stage or increment | `$brain-next <feature>` (read-only default) | Decide whether to invoke its one evidence-backed recommendation. |
| Improve recurring workflow problems | Optional `$brain-retro <feature>` (manual, read-only) | Review evidence and explicitly approve any later changes. |
| Plan or improve application test coverage | `brain-test plan` or `brain-test assess`; explicitly authorize `brain-test implement` for test-only changes | Discuss material coverage choices; assess real assertions and scoped mutation evidence; no mandatory extra stage. |
| Small, settled feature | `brain-implement` | Review the focused change and verification. |
| Design-sensitive hands-on implementation | `$brain-pair-program <feature>` after the agreed design | Choose AI-led, developer-led or Learning Mode; verify and review dependency-safe increments with the user before moving on. |
| Informal coding, review or debugging without a plan | `$brain-pair-program` with a selected mode | Work from actual code and goals; no invented spec, task ID or progress file. |
| Draft a message for staged changes | `$commit-msg [optional extra instructions]` | Review or edit the message before confirming the commit. |
| Understand existing code or an entire feature branch | `$brain-explain [file, symbol, topic or branch]` | Ask questions and steer the read-only walkthrough before approving code separately. |
| Isolated protocol bug | `brain-diagnose` → focused fix → optional `brain-review-code` | Review the diagnosis and correction. |
| Architecture cleanup | `brain-review-architecture` → `brain-brainstorm` → `brain-write-plans` → `brain-implement` → `brain-review-code` | Choose improvements and shape the exact design. |
| Third-party merge request | `brain-review-merge-request` (uses `brain-review-code`) | Evaluate findings and advisory merge recommendation. |
| New multi-session project (ZPL library + YAML CLI) | `brain-init` → project `brain-brainstorm` → feature-level `brain-write-plans` → `brain-implement` → reviews; use `brain-plan` when research needs coordination | Approve core architecture, then review each feature and its code increments. |
| Approved feature changes during implementation | `$brain-next <feature> --reconcile <decision>` coordinates affected document owners; `$brain-next <feature>` then recommends the next action. | Approve revised governing docs; explicitly request implementation separately. |

## How to communicate an intended design

When you already know how you want the code organized, tell Codex **before** blueprinting:

> I want `TcpSession` to own the connection and receive buffer. I want `WireCodec` to be stateless and handle serialization only. The dispatcher should operate on decoded message objects and have no access to socket internals. I want to review public interfaces, method responsibilities, and call flow before implementation. Challenge any part of this design that creates a concrete correctness or maintainability problem.

The most useful repeated pattern for design-sensitive work is:

**User-directed design → optional complete specification/blueprint → small verified increments → risk-proportionate final review.**

For binary protocols, maintain an authoritative conformance suite with **literal golden byte vectors**. It gives implementers and reviewers an objective definition of correctness, independent of style or architectural preferences.

### Shared Brain for Git worktrees

For a workspace `project/main/`, `project/feature/`, keep one `project/.brain/`. Run `$brain-init` from the main-branch checkout and select shared storage (or explicitly request migration of an existing Brain). The resolver uses Git worktree metadata and the primary checkout's saved `Project brain:` path, so sibling worktrees automatically share the Brain. Ordinary repository-local storage remains supported. All `.brain/` examples refer to the resolved Brain, not necessarily a directory inside the checkout. Source, tests and Git operations always use the active worktree. Branch-only knowledge stays provisional in `pending/`. External Brain writes require explicit filesystem authorization; keep a separate backup, since repository Git does not track them. Concurrent writers must coordinate semantic edits; the bundled launcher serializes mechanical allocation/checkpoint writes. A parent `AGENTS.md` is optional only when parent instruction loading and workspace ownership are confirmed.
