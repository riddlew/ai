# Claude Code Skills

The distribution includes **24 Claude Code skills** and one optional compatibility entry point (`orca-coordination`). Brain v6 keeps project constraints discoverable, preserves original sources and supports shared work across sessions.

[Commands, models and effort](#model-tiers-and-recommended-models-and-effort) · [Skill catalog](#skills) · [Command examples](USAGE.md#command-examples)

The skills are **tools to use when needed**, not a mandatory pipeline. Small changes should stay small; complex or multi-session work can use more structure.

## Automatic context rehearsal (experimental v6)

No new command or skill is needed. Project-aware skills automatically reuse valid context, skip rehearsal for small or familiar tasks, and use a read-only economy exploration agent (Haiku when available) for costly discovery. The main session loads a short orientation and requests focused evidence or reads original sources as needed. Context packs are transient session evidence, not Brain documents; changes to scope, Git state, source or governing documents require revalidation. Explicit no-agent instructions and stricter skill policies win; unavailable read-only tools fall back inline. Implementation and independent review still require explicit subagent opt-in, and collaboration modes are unchanged. `brain-update` runs inline and defaults to selective review. Use `/brain-update audit` for full coverage. See `brain-init/references/context-rehearsal.md`.

The skills include the commands needed for routine work. The bundled `brain-tool` reads the Markdown templates, allocates numbered paths and checks document relationships. Claude fills the resulting files. The full CLI guide is for troubleshooting. No separate setup or model change is needed.

## Current workflow policy

**Default:** `brain-brainstorm` when consequential decisions remain unsettled, then an explicitly requested `brain-implement`. Completed feature brainstorming saves `01-brief/brief.md` by default (unless declined or writing is unauthorized), so a new Sonnet session can implement from the brief alone; additional planning remains optional. During authorized brainstorming or planning, record established, consequential architecture choices as **short ADRs** when their alternatives and rationale would otherwise be lost; no new skill, approval gate or mandatory intermediate stage. Specifications, components, implementation plans and task documents are optional quality aids, not prerequisites. When used, preserve their complete Markdown structure, requirement/example traceability, source evidence and validation. Historical document `status` and `parent_hashes` are inert; user decisions remain authoritative. No approval-only `brain-update` calls or routine per-increment acceptance pauses. Inline execution defaults, while pairing authorship must be selected separately. The detailed examples below remain available on demand; old approval checkpoint wording describes substantive decisions rather than document status gates.

**Conditional experimentation:** During `brain-brainstorm`, when evidence could change a material choice, Claude suggests a bounded investigation, benchmark, disposable prototype or mockup before settling the direction. It starts with existing evidence and skips low-value experiments. New disposable prototypes require authorization and isolation from production code; findings and limitations inform recommendations and are saved in the existing brief. User decision authority, implementation authorization and read-only context rehearsal are unchanged. No additional skill, document type or required stage.

## Hierarchical feature documentation (current architecture)

For new feature work the canonical document structure is `.brain/features/NNN-<stub>/01-brief/`, `02-specifications/`, `03-components/`, `04-implementation-plans/`, and `05-tasks/`, with optional historical evidence in `execution.md`. The hierarchy is optional. Feature directories use stable three-digit numbers, allocated on first document creation, e.g. `001-http-refactor/`. Commands accept a full numbered name or unique stub; saved paths use the full name. Unnumbered directories are unsupported; no automatic migration or renumbering. Document IDs and inner folders are unchanged. `brain-write-plans` produces only useful specifications, components, implementation plans and executable tasks, without a required order or approval gate; never create placeholder documents. There is no legacy feature-document layout support. The normative contract, templates, and worked example ship at `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`, `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-templates.md`, and `${CLAUDE_SKILL_DIR}/../brain-init/references/start-machine-example.md`.

## Install

Copy each skill directory into the project's `.claude/skills/` directory, then run `/brain-init`. **When upgrading, remove the retired `brain-write-spec/`, `brain-decompose-feature/`, `brain-design-implementation/` and `brain-write-tasks/` directories** after installing `brain-write-plans/`. Remove any older `brain-blueprint/`, `brain-decompose/`, or `brain-write-tickets/` aliases too, so retired slash commands do not remain installed. Existing feature documents in `.brain/features/` keep their paths and IDs. It installs or merges `CLAUDE.local.md`, and copies its bundled `USAGE.md` and `README.md` into the selected project brain (normally `.brain/`). These guides are installed from `brain-init/references/`, so installation works even when the skill is installed independently:

```text
project/
├── CLAUDE.local.md
├── .brain/                       # created by brain-init
│   ├── USAGE.md                  # workflow examples (reference only)
│   └── README.md                 # skill catalog (reference only)
└── .claude/
    └── skills/
        ├── brain-board/                # optional shared coordination
        ├── orca-coordination/          # optional compatibility adapter, requires brain-board
        ├── brain-brainstorm/            # SKILL.md + lenses/ + references/ + scripts/
        ├── brain-compact/               # SKILL.md + references/compact-details.md
        ├── brain-next/                  # SKILL.md + references/next-routing.md
        ├── brain-pair-program/          # SKILL.md + references/pair-program-details.md
        ├── brain-diagnose/
        ├── brain-distill-content/
        ├── brain-explain/                 # SKILL.md (read-only)
        ├── brain-implement/             # SKILL.md + references/
        ├── brain-init/                 # SKILL.md + references/{CLAUDE.local.md,USAGE.md,README.md}
        ├── brain-plan/
        ├── brain-write-prompt/           # SKILL.md + references/ (optional, manual)
        ├── brain-write-plans/            # SKILL.md + references/; stages 2–5
        ├── brain-refine-backlog/        # SKILL.md + references/
        ├── brain-review-architecture/
        ├── brain-review-code/           # SKILL.md + references/{findings.md,report-storage.md}
        ├── brain-retro/                 # SKILL.md + references/retro-details.md
        ├── brain-review-merge-request/
        ├── brain-review-security/
        ├── brain-test/                  # SKILL.md + references/testing-details.md
        ├── brain-test-skill/            # SKILL.md + references/scenario-format.md
        ├── brain-update/                # SKILL.md + references/ + scripts/
        ├── commit-msg/                  # standalone Git commit messages
        └── write-human/
```

The bundled `CLAUDE.local.md` holds the current Brain decision authority and loading policy, so the project's own `CLAUDE.md` stays about the project. When upgrading an older Brain installation, `/brain-init` **replaces obsolete Brain-managed policy sections as a unit** with the new bundled policy while retaining the saved Brain location and unrelated project instructions. It previews ambiguous customizations for user approval rather than overwriting them silently; the deterministic CLI alone does not migrate an existing customized policy. `/brain-init` installs it from `${CLAUDE_SKILL_DIR}/../brain-init/references/CLAUDE.local.md` and preserves project-specific instructions when merging into an existing file; it asks before resolving conflicting instructions. It excludes an untracked file locally through Git's `info/exclude` (a tracked file remains tracked), and also saves a `Project brain:` line there when you specify an external brain. Claude Code loads it from the working directory and every folder above it, so worktrees inside the checkout, such as `.claude/worktrees/`, use it too. Keep `brain-init/references/CLAUDE.local.md` in sync when changing the policy. Keep `brain-init/references/USAGE.md` and `brain-init/references/README.md` in sync with the distribution guides when updating their content.

`brain-brainstorm/scripts/` is an optional browser companion for mockups. It needs Node.js, has no npm dependencies, and makes no network request beyond localhost. It is adapted from obra/superpowers (MIT; see `brain-brainstorm/scripts/LICENSE` and `brain-brainstorm/scripts/README.md`).

`brain-review-architecture`, `brain-review-security`, and `brain-review-merge-request` read the shared finding format and review-storage rules from `${CLAUDE_SKILL_DIR}/../brain-review-code/references/findings.md` and `${CLAUDE_SKILL_DIR}/../brain-review-code/references/report-storage.md`, so install them together with `brain-review-code`. Likewise, `brain-init` uses `brain-update`'s root-file rules and templates, so install the two together.

Install `brain-test` alongside brainstorming, planning, implementation, pairing and code review skills for inline application testing. It uses the shared finding format from `brain-review-code` and `brain-diagnose` for deeper failure investigation. `brain-test-skill` remains for testing agent/skill behavior.

Skills labeled **manual** use `disable-model-invocation: true` and must be explicitly invoked (for example, `/brain-review-merge-request`). Other skills may be selected when relevant, and can also be invoked explicitly.

`tests/` contains development fixtures and scenarios; it is not an installed Claude Code skill. Copy only the `brain-*` directories into `.claude/skills/`. Use `brain-test-skill` for behavioral verification (see [Verification](#verification)).

See `USAGE.md` for example workflows, when to use `brain-brainstorm` and `brain-plan`, and how `/brain-next` determines the next step or explicitly reconciles documents. `/brain-init` can also be rerun to install or reconcile the policy and missing guides in a project whose brain already exists. It never overwrites a changed `.brain/USAGE.md` or `.brain/README.md` without permission. The guides are referenced selectively rather than loaded automatically.

## Upgrading from v5

Use one version at a time. Back up affected files and stop existing writers. Request `/brain-init migrate-v6` for a read-only inventory and a reviewed cutover. See `brain-init/references/migration-v6.md` for the migration and rollback procedure. Existing projects can retain legacy filenames. A normal session never initiates migration.

For an existing Brain, try `/brain-update prune` once after upgrading and again only when duplication builds up. It previews proposed cuts, links, topic consolidation and estimated token savings. Applying reviewed changes requires Python 3.10+, your explicit approval and a verified backup outside the repository and Brain. Feature records, decisions, ADRs, verification evidence and private notes stay intact. Use `/brain-compact` when every fact should remain.

## The project brain

```text
.brain/
├── 00_index.md          Constraints, topic links, inventory cursor and full audit baseline
├── USAGE.md             Bundled workflow guide; reference only
├── README.md            Bundled skill reference; reference only
├── 01_about.md, 02_architecture.md, decisions.md (only when useful)
├── glossary.md          Canonical terminology
├── open_questions.md    Outstanding user decisions
├── board/               Optional items/ and generated board.md
├── adrs/                Established, durable architecture decisions
├── sources/             Mappings of authoritative technical sources
├── knowledge/           Topic-oriented technical context
├── planning/            Multi-session decision/research tickets
├── reviews/             <type>/<NN>-<slug>/review.md
├── diagnoses/           Investigation records when needed
├── pending/             Branch-specific knowledge pending merge
└── features/
    └── NNN-<stub>/
        ├── 01-brief/brief.md
        ├── 02-specifications/<name>.md
        ├── 03-components/<name>.md
        ├── 04-implementation-plans/<name>.md
        ├── 05-tasks/TASK-<NNN>-<name>.md
        └── execution.md
```

The five numbered feature folders remain stable; completed feature brainstorming saves the brief by default, while further levels remain optional. `brain-brainstorm` owns briefs, `brain-write-plans` owns specifications, components, technical plans and tasks, and implementation or pairing can preserve detailed evidence in `execution.md`. No legacy feature-document paths or automatic migration are supported.

**Reading:** Start with the compact index and governing constraints. Find relevant decisions, active work and source-linked knowledge. Follow dependencies and expand when coverage is uncertain. A fresh session need not load every root or workflow guide.

**Writing:** All producers use `brain-init/references/compact-writing.md` for new or substantively revised content; `/brain-compact` previews optional rewrites of existing files and routes explicitly authorized edits through the file owners. It never automatically rewrites governing documents. `brain-init` installs the project brain, policy, and bundled guides. `brain-update` owns root knowledge, source maps, and the document index; `brain-brainstorm` owns briefs and `brain-write-plans` owns levels 2–5. **Both may author accepted ADRs** in `adrs/` using the shared `brain-init/references/adr-authoring.md` contract; `brain-update` only indexes and links them on explicit sync. `brain-implement` owns `execution.md`. `brain-update` reports problems with producer-owned documents without rewriting them.

**Git and worktrees:** Repository-local `.brain/` is untracked by default, using the repository's local `info/exclude`. For sibling worktrees, shared parent storage is recommended; `/brain-init` can create it directly or migrate existing storage on explicit request. An external Brain requires independently authorized access; its location alone does not grant write permission. `brain-update` keeps main-branch project facts separate from pending feature-branch changes under `pending/`.

**Authoritative sources:** Designated protocol or external specification documents remain authoritative. `brain-update` indexes them under `sources/` and organizes verified topic details under `knowledge/`; those summaries do not override original requirements.

**What to keep.** Apply the six conditions in `compact-writing.md` and check for existing coverage first. Brainstorming can flag reusable knowledge in a brief. Only an explicit update promotes it to project knowledge. The Git inventory automatically flags citations to changed code for verification. See the heartbeat example in `USAGE.md`.

**Board overview.** The generated Feature and Task columns come from an item’s existing link. Standalone assignments need neither a feature nor a task. Use `rebuild` to refresh a previously generated overview without changing any assignments.

## Collaboration rules

`CLAUDE.local.md` contains the decision policy, which the skills reference instead of restating:

- **Investigate facts independently.** Read code, tests, configuration, documentation, and the brain rather than asking questions the repository can answer.
- **Respect established decisions.** Follow established specifications, architectural decisions, ADRs, and the decisions recorded in `.brain/decisions.md`.
- **Make routine local choices.** Naming, private helpers, and ordinary test details do not need repeated approval.
- **Consult on consequential choices.** Changes to product behavior, ownership, lifecycle, public contracts, persistence, or meaningful architecture require a recommendation and your decision *before* implementation.
- **Preserve your code design.** Confirmed preferences for patterns, component owners, interfaces, and exact signatures are respected. A blueprint exposes implementation structure for review; illustrative examples are allowed to evolve without pretending every helper was prescribed.
- **Review code incrementally by default.** `brain-implement` uses collaborative mode unless you explicitly select guided or autonomous. The collaboration mode (approval frequency) is separate from inline/subagent execution mode.

For example, a request to extend communication in an existing `Session` does not authorize silently moving connection ownership into a new `ConnectionManager`. Claude should explain the concrete reason for such a change, compare it with extending `Session`, and ask you which design to adopt.

**Private notes:** `.brain/.notes/` is user-owned. Brain skills and discovery tools must ignore it; only read specifically requested notes when the user explicitly directs that access. Never modify these notes.

## Model tiers and recommended models and effort

`CLAUDE.local.md` is the **authority for role-to-model assignments**: economy = Haiku (automatic read-only discovery only within Brain workflows), standard tier = Sonnet and strongest tier = Opus. The recommendations below are **starting points for the main session**, not hard requirements or overrides of the policy. Use the latest available model in each family; do not pin these recommendations to a version. Existing skill rules govern whether Claude suggests a `/model` switch, and delegated subagents continue to use the explicit assignments in `CLAUDE.local.md` (including Sonnet implementers/reviewers and Opus final review/fix roles).

| Command | Default main-session model | Default effort | When to deviate |
|---|---|---|---|
| `/brain-init` | **Sonnet** | `medium` | Use **Opus** for unfamiliar repositories, conflicting documentation or a complex `migrate-v6` cutover. |
| `/brain-board` | **Sonnet** | `medium` | Use the active session for `create`, `show` and `update`. The `rebuild` script needs no model. The Orca adapter uses the same tier. |
| `/brain-update` | **Sonnet** | `medium` | Use the default for routine `ingest`, `verify`, `audit` and `prune` requests. Use **Opus** at `high` effort for dense specifications, conflicting or safety-critical sources, complex rebases or broad re-verification after history changes. |
| `/brain-brainstorm` | **Opus** | `high` | **Sonnet** if requirements and ownership are already settled and only a narrow, low-risk choice remains; **Opus** `xhigh` for difficult hypothesis design or interpreting ambiguous, high-risk experimental evidence. Keep the same main-session model for bounded experiments. |
| `/brain-compact` | **Sonnet** | `medium` | **Opus** if preserving nuanced, conflicting or safety-critical normative content needs difficult cross-document reasoning; never skip producer ownership or consequential user decisions. |
| `/brain-next` | **Sonnet** | `medium` | **Opus** for consequential or ambiguous requirements, cross-system decisions or conflicting execution evidence; in explicit reconciliation mode follow the relevant producer-skill guidance. |
| `/brain-diagnose` | **Sonnet** | `high` | **Opus** for intermittent concurrency bugs, distributed client/server failures, intricate lifecycle issues, or evidence supporting several competing root causes. |
| `/brain-distill-content` | **Sonnet** | `medium` | **Opus** for lengthy, deeply interdependent technical or protocol material where losing a qualification could change the meaning. Check exact contractual wording regardless of model. |
| `/brain-explain` | **Sonnet** | `medium` | **Opus** for unusually intricate cross-file execution paths, distributed behavior or complex concurrency; keep the explanation direct and interactive regardless of model. |
| `/brain-implement` | **Sonnet** | `high` | **Opus** for tightly coupled multi-system changes, byte-exact protocol work, concurrency/state-machine correctness, risky migrations, or repeated design/test failures. Merely changing many files does not itself require Opus. In **subagent-driven** execution, keep the main coordinator on Sonnet as the policy specifies; explicit subagent/final-review roles follow the policy table. |
| `/brain-pair-program` | **Sonnet** | `high` | **Opus** when explaining or revising complex concurrency, protocols or architectural choices with the developer; use the explicitly selected pair and execution modes regardless of model. |
| `/brain-plan` | **Opus** | `high` | **Sonnet** when the architecture and requirements are settled and the work is primarily sequencing known tasks and maintaining planning state. |
| `/brain-write-prompt` | **Sonnet** | `high` | **Sonnet** `medium` for a small settled prompt or simple wording audit; **Opus** `high` for complex cross-system requirements, architecture or design-pattern comparisons, conflicting constraints or high-risk omission audits. No automatic model switch. |
| `/brain-write-plans` | **Opus** | `high` | **Sonnet** for straightforward documentation of settled requirements, small designs or simple task breakdowns; retain Opus for consequential, cross-system planning. |
| `/brain-refine-backlog` | **Sonnet** | `high` | **Opus** for ambiguous cross-service requirements, major compatibility constraints, or complex dependency and acceptance-criteria conflicts. |
| `/brain-review-architecture` | **Opus** | `high` | **Sonnet** for a narrow, well-understood module or interface assessment with few architectural tradeoffs. |
| `/brain-review-code` | **Sonnet** | `high` | **Opus** for broad, high-risk changes involving multiple interacting services, concurrency, security boundaries, exact wire contracts, or hard-to-trace regressions. Delegated assessment subagents remain Sonnet unless the central policy is changed. |
| `/brain-retro` | **Sonnet** | `medium` | **Opus** for ambiguous, consequential process causes across multiple skills or subsystems; always read-only and manual. |
| `/brain-review-merge-request` | **Sonnet** | `high` | **Opus** for large, consequential MRs/PRs with substantial cross-module behavior, protocol/security impact, migration risk, or difficult requirement reconciliation. |
| `/brain-review-security` | **Opus** | `high` | **Sonnet** only for a narrowly scoped, well-understood check with explicit threat assumptions; retain Opus for consequential trust-boundary, authentication, authorization, or cryptographic decisions. |
| `/brain-test` | **Sonnet** | `high` | Opus `high` for collaborative coverage planning; Opus `xhigh` for complex strategy/high-risk independent assessment; Sonnet `medium` for routine runs. See activity guidance below. |
| `/brain-test-skill` | **Sonnet** | `high` | **Opus** when designing subtle adversarial scenarios or interpreting ambiguous, high-impact behavior failures. Test agents should still run at the tier of the role being tested, as defined in the policy. |
| `/commit-msg` | **Haiku** | `default` | The standalone skill selects Haiku and leaves effort unset. If the diff mixes unrelated changes, narrow the staged set first. |
| `/write-human` | **Sonnet** | `medium` | **Opus** for lengthy, high-stakes, or technically dense prose where preserving nuanced qualifications and exact meaning requires careful cross-reference checks. Neither tier may invent or alter facts. |

### Testing activity recommendations

| Activity | Model | Effort | When to use |
|---|---|---|---|
| Collaborative test planning | **Opus** | `high` | Agree scenarios, expected outcomes and test levels with the user. |
| Complex test strategy | **Opus** | `xhigh` | Cross-system protocols, concurrency, security, hardware or difficult failure semantics. |
| Test implementation | **Sonnet** | `high` | Write behavior-focused tests and perform TDD in authorized increments. |
| Mutation analysis | **Sonnet** | `high` | Investigate surviving mutants, distinguish equivalent mutants, strengthen warranted assertions. |
| Independent test planning | **Opus** | `high` / `xhigh` | Use a fresh session to challenge assumptions about complex failure modes. Use xhigh for high-impact cross-system risks. |
| Independent test quality assessment | **Opus** | `high` / `xhigh` | Use xhigh for high-risk or ambiguous coverage; fresh session for independent review. |
| Repository-wide test audit | **Opus** | `high` / `xhigh` | Prioritize gaps and suite reliability issues. Use xhigh for ambiguous failures across systems. |
| Routine test execution | **Sonnet** | `medium` | Run known commands, inspect results, report limitations; raise effort for difficult failures. |

These are main-session starting points, not automatic switches or subagent assignments. Keep Opus for collaborative test design in the planning chat and Sonnet for test implementation and mutation analysis in the implementation chat; use an independent review session when warranted. Do not change models just for a routine test run inside a longer session.

**Effort selection:** These are quality-oriented starting points for current Opus and Sonnet models (including the 5.5 generation), not measured optima or enforced skill settings. Use `medium` for bounded reading, synchronization and routine documentation; `high` for consequential reasoning, implementation and review. Escalate a `medium` task to `high` when evidence is difficult to reconcile. Reserve `xhigh` for unusually complex architecture, cross-system planning, difficult debugging or implementation, and high-risk security, concurrency, protocol or data-integrity reviews. For straightforward work, `medium` may also suffice for skills listed at `high`. Select effort independently of model and use only levels supported by the installed model.

**Session selection:** For substantial features, keep `brain-brainstorm` and `brain-write-plans` together on Opus at `high` (or `xhigh` when warranted). If an explicitly invoked `brain-update` is useful before handoff, keep the current model and use `medium` rather than switching models just for synchronization; skip it if the producer documents already preserve everything needed. Start implementation in a fresh Sonnet session at `high`, using the saved feature documents and current repository evidence. For substantial or risky changes, use a fresh session for an independent review (Sonnet `high` or Opus `xhigh` as warranted); routine changes can rely on the implementation skill's proportionate self-review. Run `brain-update` at `medium` in the session containing the relevant decisions or verified changes when synchronization is useful, preferably on main after a verified merge for main-branch implementation facts. A model switch can invalidate the prompt cache; prefer keeping the model within a phase, or switching at a durable handoff. Small settled tasks can stay on Sonnet throughout.

**Selection rule:** Prefer Sonnet for bounded execution, mechanical documentation, and routine review; use Opus when a mistake is costly and success requires reconciling ambiguous requirements, architecture, or interacting subsystems. Escalate for **reasoning difficulty and consequence**, not just feature size or file count. For a fixed task, a stronger model does not replace exact specifications, golden-vector tests, appropriate tool checks, or independent review. Keep risk-proportionate verification regardless of model; no routine approval checkpoint is required. See [Anthropic's model-selection guidance](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) for current model capabilities.

## Skills

| Skill | Purpose | Use when | Typical output |
|---|---|---|---|
| `brain-init` | Installs or merges `CLAUDE.local.md`, copies the bundled `USAGE.md` and `README.md` guides, then creates the project brain when needed. For an existing brain, installs any missing guides and saves a supplied brain path without rebuilding project knowledge. | A project has no brain yet, its brain lives elsewhere, or its workflow guides need installing. | `CLAUDE.local.md`, `.brain/` root knowledge and reference guides, or a `Project brain:` line. |
| `commit-msg` | Drafts a commit message from staged changes in the repository’s style. | You want to review the wording before committing. | A draft with Claude Code attribution. Commits only after confirmation. |
| `write-human` **(manual)** | Rewrites prose in your chosen voice while preserving meaning. | You want to keep the structure or allow reorganization. | Revised text in `preserve` or `flexible` mode. |
| `brain-board` | Maintains linked assignments and handoffs. | Shared work has been authorized. | `board/items/` and generated `board/board.md`. |
| `brain-update` | Selects durable constraints and checks drift on demand. It builds section maps, ADR indexes and topic-based knowledge with exact source references. | You explicitly request synchronization, source ingestion or a cleanup preview with `/brain-update prune`. Other skills never call this automatically. | Updated root knowledge, ADR index entries, `.brain/sources/`, and `.brain/knowledge/` (no ADR body editing). |
| `brain-brainstorm` | Resolves open requirements and design decisions through a visible decision table, lens-guided options, and dependency-ordered questions. Every behavior you could observe is your decision. It resolves consequential choices before concluding, and lists each change as current → new with the reason, plus what stays unchanged and any assumptions for you to confirm. For a decision you would look at, such as a page layout or a diagram, it offers a browser tab with mockups. | Behavior, constraints, or architectural direction is unclear. | A confirmed direction and saved brief by default, with its actual numbered feature and next command; no automatic update. |
| `brain-compact` **(manual)** | Previews compact, information-preserving rewrites of existing `.brain` documents and coordinates application through their owning skills. Preserves established decisions, history, evidence and references; no parent-hash reapproval. | When an existing feature or project knowledge document is wordy. | Proposed before/after diff with owner and dependency impact; approved owner-applied changes when possible. |
| `brain-next` **(manual)** | Recommends one evidence-based next action: brainstorm if choices remain, write only useful planning artifacts, or implement directly. `--reconcile` coordinates affected planning documents through one producer. | After any stage or when requesting documentation reconciliation. | One primary next command plus optional steps with concrete reasons; no extra progress ledger. |
| `brain-diagnose` | Investigates failures using reproduction and discriminating hypotheses; applies a bounded fix only when authorized. Reproduces the failure before fixing, traces root causes to their source, changes diagnostic approach when repeated fixes fail, and uses a red-flags list. | A failure, regression, or intermittent issue needs explanation. | Diagnosis in conversation; `.brain/diagnoses/` only on request. |
| `brain-distill-content` **(manual)** | Removes verbosity from technical documents while preserving all material information and accuracy, reorganizing where that reads more clearly. | AI-generated docs, MR descriptions, or RFCs are padded. | The distilled document. |
| `brain-explain` | Explains existing behavior and design decisions from source. Uses the final cumulative diff for branch walkthroughs. | You want to understand a function, subsystem or change. For a suspected failure, use `brain-diagnose`. | Read-only walkthrough in conversation; preserves implementation review checkpoints. |
| `brain-implement` | Implements explicitly requested work with or without specs/plans in small verified behavioral increments, preserving actual diffs/tests with collaborative user **code-review checkpoints by default**, guided larger checkpoints or opt-in autonomous execution. Inline/subagent execution is independent. Proposes commits but commits only if explicitly asked. Performs proportionate final review. | You are ready to change code, with or without a formal spec; complex/high-risk work needs deeper reasoning but no mandatory blueprint. | Code changes and verification; optional `execution.md` for multi-session progress, separate from governing plans/tasks. |
| `brain-pair-program` | Planned or informal pair programming and code feedback with adaptive, dependency-safe increments, design explanations, verification and user acceptance after each coherent code increment, with no document approval statuses. **AI-led (recommended)**: Claude edits; **developer-led**: user edits from Claude's proposals; **Learning Mode**: user proposes and implements, with Claude mentoring, debugging guidance and prioritized code feedback. Asks when unspecified. | You want to shape implementation piece by piece and discuss design choices while the code is being written. | One verified increment at a time; optional shared feature `execution.md` as `brain-implement`, not a new ledger. |
| `brain-plan` | Tracks multi-session research and decision planning with dependency-aware investigation tickets. | An initiative has interdependent unresolved decisions across sessions. | `.brain/planning/<feature>/INDEX.md` and planning tickets. |
| `brain-write-prompt` **(manual)** | Creates, improves or audits engineering prompts using a comprehensive consideration catalog and one batched clarification round by default; recommends defaults and accepts numbered overrides. | You want help discovering missing constraints, workflow preferences or verification expectations before submitting a request. | Copy-ready prompt or audit findings; no execution, file edits or mandatory handoff. |
| `brain-write-plans` | Produces or reconciles only useful specifications, functional components, code-specific implementation plans and verifiable tasks; records missing, established architecture ADRs when warranted. | Feature requirements are settled and additional planning artifacts would reduce implementation risk or coordinate complex dependencies; a session/model switch alone needs only the saved brief. | Selected files in `02-specifications/`–`05-tasks/`, retaining existing IDs and metadata. |
| `brain-refine-backlog` | Reviews Jira stories for refinement readiness without changing them. | Preparing for backlog refinement. | Suggested gaps, draft acceptance criteria, and questions. |
| `brain-review-architecture` | Discovers architectural friction **or** assesses a selected boundary, checks relevant previous reviews, and records coverage and finding dispositions. | You want improvement candidates or a focused design evaluation. | Findings in conversation; standalone reviews save `.brain/reviews/architecture/<NN>-<slug>/review.md` by default when a brain is writable. |
| `brain-review-code` | Assesses a bounded change set for correctness, requirement fit, and repository fit, inline or with explicitly authorized subagents (no automatic assessment delegation based on size). | A substantive change needs review, or you request one. | Three-section findings report and requirements coverage table; optional `.brain/reviews/code/<NN>-<slug>/review.md`. |
| `brain-retro` **(manual)** | Analyzes evidenced workflow friction and suggests up to three durable improvements; never edits files or runs automatically. | After repeated avoidable rework, context loss, confusing instructions or an explicit request. | Read-only proposals with evidence, confidence and verification ideas. |
| `brain-review-merge-request` **(manual)** | Reviews an MR/PR against Jira acceptance criteria using `brain-review-code`, adding coverage, tests, performance, and a merge recommendation. Read-only except requested report export. | You want an advisory merge assessment. | Consolidated findings and Approve / Request changes; optional `.brain/reviews/merge-request/<NN>-<slug>/review.md`. |
| `brain-review-security` | Examines realistic threats, trust boundaries, access control, credentials, and sensitive-data flows. | Work changes a security boundary or you request an audit. | Findings in conversation; optional `.brain/reviews/security/<NN>-<slug>/review.md`. |
| `brain-test` | Collaboratively plans application coverage, writes/runs explicitly authorized tests, and assesses assertion quality and effectiveness, including scoped mutation testing. | During nontrivial feature planning, implementation, independent review or standalone suite improvement. | Proposed scenarios and strategy in existing owner documents, test changes and observed verification, or evidence-backed assessment findings. No new mandatory file. |
| `brain-test-skill` | Tests whether a skill changes what an agent does by running it in fresh agents on throwaway fixtures, before and after a change, with pressure scenarios for rules an agent may skip. It reports pass or fail per criterion with verbatim quotes, and never reports a reading of the skill as a test result. | You want to know whether a skill's rule holds, or you are creating a skill or changing what one does. | Per-criterion results in conversation, also recorded in the project's scenarios file when a skill changed. |

## Prepare a better engineering prompt (optional)

Invoke `/brain-write-prompt <rough request or existing prompt>` before brainstorming, implementation, diagnosis, testing or review when you want help communicating expectations. The skill evaluates the entire catalog plus domain-specific risks, then presents all relevant unresolved choices together with recommendations. Accept all or override individual numbers; a fully specified prompt needs no questions. It can suggest surgical edits, preservation of existing design, collaborative test planning, commit boundaries/messages and PR/MR descriptions, among many other considerations. It also evaluates applicable design principles, DDD, object-oriented and functional practices, architecture styles, enterprise and other design patterns. For material choices it compares credible alternatives against the existing or simplest design, recommends with trade-offs and lets you choose or defer; reviews assess contextual fit rather than enforce named patterns. It separates personal, project and task-specific preferences and never saves them automatically. The output is a copy-ready Brain or portable prompt; submit it separately to the intended agent. Existing skill responsibilities and approval rules remain unchanged.

## Testing workflow

For nontrivial features, `brain-brainstorm` calls `brain-test` planning inline to discuss behavior, scenarios, suitable test levels, techniques and gaps. `brain-write-plans` records the strategy in existing verification sections when useful. `brain-implement` and `brain-pair-program` use it for test-first increments, baseline/regression checks and effectiveness assessment. `brain-review-code` assesses actual test coverage and assertion quality, considering scoped mutation testing for meaningful logic and high-risk behavior. A small settled bug still goes directly to implementation with a focused regression test. No separate mandatory testing stage, per-test approval, or new document hierarchy.

Standalone examples: `/brain-test plan messaging`, `/brain-test assess messaging`, `/brain-test implement messaging` (explicitly authorized test-only edits), `/brain-test run messaging` (authorized checks). Assessment remains read-only for code/tests; adding infrastructure or production changes needs separate authority. Mutation testing is risk-based, not a universal score gate. See the USAGE guide for concrete scenarios and the testing activity model/effort recommendations above.

Use `/brain-test assess messaging` to verify the implementation against agreed behavior and coverage. Use a fresh session for independent verification. Use `/brain-test assess repository` to prioritize high-risk gaps, recurring failures and slow tests using available evidence. Neither assessment grants permission to execute tests or make changes.

## Compacting existing Brain documentation

Use `/brain-compact .brain/features/NNN-<stub> --preview-only` to **preview**, without modifying files, a reduced-prose version of one feature's documents. Review the diff and authoritative references; request an owner-applied edit only when normative meaning, provenance and verification history are preserved. Historical parent hashes do not require descendant reapproval. A broad `/brain-compact .brain` request works in reviewed batches, never a bulk silent rewrite. All new documents use the same concise-writing rules automatically.

## Improve the workflow after friction

Invoke `/brain-retro <feature>` only when needed: it examines repeated preventable rework, unclear skill instructions or duplicated context retrieval and recommends up to three targeted fixes. It is **manual and read-only**; `brain-implement`, `brain-review-code` and `brain-next` may suggest it **optionally**, never call it automatically. `brain-update` still synchronizes knowledge. A normal review does not need a retro.

## Pair programming rather than delegating the entire implementation

Use `/brain-pair-program <feature>` **instead of** `/brain-implement <feature>` to shape established feature behavior in real time, or invoke it **directly without a spec/plan** for informal coding, design discussion or work-in-progress review. Claude asks **AI-led (recommended)**, **developer-led**, or **Learning Mode** if not specified, and defaults to inline implementation/review unless explicitly opted into delegation. In AI-led Claude writes one logical piece and presents its diff; in developer-led you write that piece and Claude inspects **your real code**. All three discuss meaningful tradeoffs, verify available behavior, and **wait for approval** after every increment. Learning Mode starts with the objective and invites your approach before presenting code; Claude flags possible knowledge gaps, introduces relevant concepts and design patterns, helps debug and reviews your work without giving away the solution unless you ask. Build prerequisites before consumers and preserve existing binding decisions. Use the shared `execution.md` when detailed evidence is needed, but don't invent plans, tasks or a progress file for informal sessions. Review requests alone never authorize edits. See USAGE for a Spring Boot example.

## Example workflows

These are **examples, not checklists**. Skip any step that does not provide value.

### First session in a project

1. Run `/brain-init`. It reads the code, asks whether `.brain` should be tracked in git (default: no), proposes moving existing specs, ADRs, and `CONTEXT.md` into `.brain`, and then interviews you one question at a time about what the code cannot show.
2. Answer what you can; "I don't know yet" is recorded in `open_questions.md`.

### Small, well-defined change

Example: Add a `--json` option to an existing export command.

1. Run `/brain-implement` directly from the request; a specification, task set, and a separate blueprint are optional for this small settled change.
2. Claude makes the smallest coherent change and runs targeted verification.
3. Review the actual diff and tests; accept the code increment or request edits **before** moving on. You do **not** need to commit to continue. The final check is `brain-implement`'s own diff inspection; full `brain-review-code` runs when consequential or requested.
4. To understand the code before approving it, run `/brain-explain` with a question, file, symbol, or branch. It explains actual behavior, interactions and recorded/inferred design rationale in manageable pieces, without modifying code or advancing the implementation checkpoint.
5. Update relevant existing documentation if user-facing behavior changed. Invoke `brain-update` separately only on explicit request.

### Substantial feature

1. Use `/brain-brainstorm` if consequential behavior or architecture decisions remain unresolved; it can record `01-brief/brief.md` and a warranted accepted `.brain/adrs/NNNN-<slug>.md` for an established architectural choice.
2. Use `/brain-write-plans <feature>` to produce **only useful artifacts**, including missing warranted ADRs for established design choices: specifications in `02-specifications/`, optional functional components in `03-components/`, source-grounded implementation plans in `04-implementation-plans/`, and optional dependency-aware tasks in `05-tasks/`. Request one artifact or a full plan explicitly when needed.
3. Use `/brain-implement <feature>` or the chosen `/brain-pair-program` workflow once implementation is explicitly requested. Even a complex feature can bypass planning documents if settled; it must still receive adequate technical reasoning and verification.

**Default path:** optional `brain-brainstorm` → optional `brain-write-plans` → `brain-implement` **or `brain-pair-program`**. Avoid extra documents, skill handoffs and approval-only steps.

### Large, multi-session planning effort

1. Use `brain-plan` to record the objective, dependencies, investigations, and decisions in `.brain/planning/<feature>/`.
2. Resolve planning tickets through research, user consultation, or minimal prototypes. These are **not** executable implementation tasks.
3. Once enough behavior is settled, prepare the brief/specifications and (where useful) functional components, established technical plans, and executable tasks.
4. Use `brain-implement` to execute explicitly authorized work, resuming from `.brain/features/NNN-<stub>/execution.md` while rechecking Git, code, and verification on each session.

### Diagnose and fix a failure

Example: Edits from two browser tabs occasionally overwrite one another.

1. Use `brain-diagnose` to establish what happened and test plausible causes. State whether repair is authorized or you want diagnosis only.
2. If the cause supports a small bounded correction, apply and verify it when authorized.
3. If the fix requires new conflict-resolution semantics or an ownership redesign, resolve it through `brain-brainstorm` first.
4. Add `brain-review-security` when the problem crosses an authorization or other security boundary.

### Improve or review architecture

Example: Changes to note permissions regularly require updates across several modules.

1. Use `brain-review-architecture` in **discovery mode** to identify evidence-backed friction.
2. Select a candidate for **focused review**; compare preserving the existing design and the smallest correction with larger alternatives only when justified.
3. Approve any consequential change before it is recorded through `brain-update` or implemented.
4. Write a specification, component definitions, technical plan, and executable tasks only where the scope justifies that detail.

### Merge request review

1. Run `/brain-review-merge-request` with the MR/PR link and the Jira story's acceptance criteria.
2. It resolves the exact change set, runs `brain-review-code`'s three assessments, adds `brain-review-security` or `brain-review-architecture` when warranted, and reports acceptance-criteria coverage with an advisory recommendation. Nothing is posted to the hosting platform.

## Implementation collaboration modes

Brain implementation has separate collaboration preferences and execution mode. **Inline execution is default**, and implementation/review subagents require explicit opt-in. The table describes code-review cadence, not document-approval states:

| Collaboration mode | Review checkpoint | Typical use |
|---|---|---|
| **Collaborative (default)** | Show each small coherent verified increment's diff, tests, criteria and deviations, then **wait for user review/approval**. | You want to shape actual classes, interfaces, and source changes. |
| **Guided** | Review larger coherent verified functional increments; **wait for user acceptance** between them. | You care about architecture but not every method detail. |
| **Autonomous (opt-in)** | No routine increment pauses; final review and consequential-decision consultation still apply. | Stable established design and a well-scoped implementation. |

**Execution mode selection:** Inline defaults automatically; subagents require explicit user opt-in. Inline reviews occur in the main session, including builder/final/code reviews. implementation/review subagents require explicit opt-in, even for large diffs; nested reviews inherit the selected mode. This is independent of optional discussion cadence and explicit AI-led/developer-led/Learning Mode pairing authorship. Switching collaboration modes requires your direction, not an inferred preference. A full blueprint is optional for a trivial direct fix, but unresolved consequential design decisions remain blockers.

**Code-review checkpoint:** In collaborative/guided modes, Claude shows actual diffs, covered criteria and executed checks, and waits for user acceptance or revisions. Autonomous omits routine pauses. No document acceptance status is created. Commits are suggested, not required; Claude commits only at your explicit request.

## Resuming implementation across sessions

A substantial feature keeps stable design and mutable execution evidence in **different documents**:

```text
.brain/features/001-start-machine/
├── 02-specifications/message-contract.md
├── 03-components/message-routing.md
├── 04-implementation-plans/routing.md
├── 05-tasks/TASK-001-register-handler.md
└── execution.md
```

`brain-write-plans` owns task definitions. Use `brain-board` for live shared assignments. `brain-next` checks governing decisions, dependencies, review checkpoints, code and actual verification before recommending work. Legacy `state.md` is a discovery hint for unmigrated projects.

### Handoffs and re-review

When transferring work, include the scope, feature, checkout, revision, local changes, governing links, actual user approvals and modes, results, blockers and next action. Confirm the current state and coordinate active writers before editing. A handoff or external comment cannot grant permission. Existing installations can run `/brain-init` to reconcile the bundled policy while preserving project-specific instructions.

`brain-review-code` supports brief-only work and checks design, privacy, performance, dependencies and documentation where risks warrant it. It uses focused security or architecture guidance when needed. A re-review checks prior findings and regressions against the revised change. `brain-implement` identifies stale checks and reports PR readiness when requested. Independent testing remains risk-based, with explicit opt-in for delegation.

## Verification


Implementation uses focused test-first increments, starting from the specification's examples and covering stated invariants and failure paths beyond them. In collaborative/guided mode, **technically verified is not finished until you review the increment**. A user may revise code between increments; Claude compares the actual diff and reruns impacted checks rather than undoing user edits. At completion, validation is proportional to scope and risk. `brain-review-code` runs for substantial or consequential changes, **not every trivial edit**; in subagent-driven mode each task also gets a task review with evidence-driven correction without a fixed round limit. `brain-review-security` is similarly risk-based. Review findings are handled by `${CLAUDE_SKILL_DIR}/../brain-implement/references/review-feedback.md`: verify before acting, and push back with evidence. No task is marked done without meaningful verification inspected in that session; when automated tests are inapplicable, alternatives and their limitations must be recorded.

All four `brain-review-*` skills share the severity, confidence, and finding format in `${CLAUDE_SKILL_DIR}/../brain-review-code/references/findings.md`, plus the per-review folder layout in `${CLAUDE_SKILL_DIR}/../brain-review-code/references/report-storage.md`. New reports always use `.brain/reviews/<type>/<NN>-<slug>/review.md`; existing flat review reports remain readable. Standalone architecture reviews save by default when a brain is writable; other review skills save only when requested or needed by an invoking workflow.

`brain-test-skill` supports behavioral verification in fresh agents against throwaway repositories, comparing original and changed skills. The development fixtures and scenarios are included in the source archive, but are not part of the installed skills; static checks alone do not prove agent behavior. Run behavioral tests before relying on a changed rule in production.

## Reviews

Significant documents and work-item sets receive an author self-check, with a builder review when risk or user request warrants it. Inline self-review is the default; a fresh reviewer requires explicit subagent opt-in. Label inline self-read as weaker than an independent review.

| Skill | Review |
|---|---|
| `brain-brainstorm` | None |
| `brain-plan` | Owns investigation and decision tickets; executable feature tasks belong to `brain-write-plans` |
| `brain-write-plans` | Validate written artifacts, stable IDs, references, semantic requirement coverage and task dependencies; optional builder review, no code edits |
| `brain-implement` | Inspect current source → implement coherent increments with tests → review actual diff and risks → optional execution/handoff record; code-review acceptance before the next increment in collaborative/guided modes |

Questions only you can answer come in one message, and anything left unanswered becomes an Open Decision, a blocked component/task, or an execution Blocker. A blueprint alone never authorizes production code edits; an explicit user request does, within established scope. The execution record's Review Focus lists failure cases no Example covers, and the final review checks each one. The shared reviewer prompt is `${CLAUDE_SKILL_DIR}/../brain-review-code/references/builder-review.md`.


### Shared Brain for Git worktrees

For a workspace `project/main/`, `project/feature/`, keep one `project/.brain/`. Run `/brain-init` from the main-branch checkout and select shared storage (or explicitly request migration of an existing Brain). The resolver uses Git worktree metadata and the primary checkout's saved `Project brain:` path, so sibling worktrees automatically share the Brain. Ordinary repository-local storage remains supported. All `.brain/` examples refer to the resolved Brain, not necessarily a directory inside the checkout. Source, tests and Git operations always use the active worktree. Branch-only knowledge stays provisional in `pending/`. External Brain writes require explicit filesystem authorization; keep a separate backup, since repository Git does not track them. Concurrent writers must coordinate semantic edits; the bundled launcher serializes mechanical allocation/checkpoint writes. A parent `CLAUDE.local.md` is optional only when parent instruction loading and workspace ownership are confirmed.
