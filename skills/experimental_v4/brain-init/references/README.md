# Claude Code Skills

An opinionated set of **23 Claude Code skills** for collaborative software development, built around a **project brain**: a `.brain/` folder that holds what the project is, how it is built, what you decided, what is open, and what is done. A new session reads the brain instead of re-reading the codebase. The goal is to produce straightforward, maintainable changes while keeping consequential product and architectural decisions under your control.

The skills are **tools to use when needed**, not a mandatory pipeline. Small changes should stay small; complex or multi-session work can use more structure.

## Current workflow policy

**Default:** `brain-brainstorm` when consequential decisions remain unsettled, then an explicitly requested `brain-implement`. Specifications, components, implementation plans and task documents are optional quality aids, not prerequisites. When used, preserve their complete Markdown structure, requirement/example traceability, source evidence and validation. Historical document `status` and `parent_hashes` are inert; user decisions remain authoritative. No approval-only `brain-update` calls or routine per-increment acceptance pauses. Inline execution defaults, while pairing authorship must be selected separately. The detailed examples below remain available on demand; old approval checkpoint wording describes substantive decisions rather than document status gates.

## Hierarchical feature documentation (current architecture)

For new feature work the canonical document structure is `.brain/features/<feature-slug>/01-brief/`, `02-specifications/`, `03-components/`, `04-implementation-plans/`, and `05-tasks/`, with mutable execution state in `execution.md`. The hierarchy is optional when work is trivial or already fully settled; never create placeholder documents. `brain-decompose-feature` maps behavior to functional components. `brain-write-tasks` replaces the former ticket-writing skill and produces executable actions from approved implementation plans. There is no legacy feature-document layout support. The normative contract, templates, and worked example ship at `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-contract.md`, `${CLAUDE_SKILL_DIR}/../brain-init/references/feature-document-templates.md`, and `${CLAUDE_SKILL_DIR}/../brain-init/references/start-machine-example.md`.

## Install

Copy each skill directory into the project's `.claude/skills/` directory, then run `/brain-init`. **When upgrading from an older installation, remove the former `brain-blueprint/` and `brain-decompose/` skill directories** after installing `brain-design-implementation/` and `brain-decompose-feature/`; otherwise the old slash commands may remain available. Existing feature documents in `.brain/features/` keep their paths and IDs. It installs or merges `CLAUDE.local.md`, and copies its bundled `USAGE.md` and `README.md` into the selected project brain (normally `.brain/`). These guides are installed from `brain-init/references/`, so installation works even when the skill is installed independently:

```text
project/
├── CLAUDE.local.md
├── .brain/                       # created by brain-init
│   ├── USAGE.md                  # workflow examples (reference only)
│   └── README.md                 # skill catalog (reference only)
└── .claude/
    └── skills/
        ├── brain-decompose-feature/     # SKILL.md — functional component decomposition
        ├── brain-brainstorm/            # SKILL.md + lenses/ + references/ + scripts/
        ├── brain-compact/               # SKILL.md + references/compact-details.md
        ├── brain-next/                  # SKILL.md + references/next-routing.md
        ├── brain-pair-program/          # SKILL.md + references/pair-program-details.md
        ├── brain-design-implementation/ # SKILL.md + references/blueprint-template.md
        ├── brain-diagnose/
        ├── brain-distill-content/
        ├── brain-explain-changes/         # SKILL.md (read-only)
        ├── brain-implement/             # SKILL.md + references/
        ├── brain-init/                 # SKILL.md + references/{CLAUDE.local.md,USAGE.md,README.md}
        ├── brain-plan/
        ├── brain-refine-backlog/        # SKILL.md + references/
        ├── brain-review-architecture/
        ├── brain-review-code/           # SKILL.md + references/{findings.md,report-storage.md}
        ├── brain-retro/                 # SKILL.md + references/retro-details.md
        ├── brain-review-merge-request/
        ├── brain-review-security/
        ├── brain-test-skill/            # SKILL.md + references/scenario-format.md
        ├── brain-update/                # SKILL.md + references/templates.md
        ├── brain-write-spec/
        └── brain-write-tasks/
```

The bundled `CLAUDE.local.md` holds the current Brain decision authority and loading policy, so the project's own `CLAUDE.md` stays about the project. When upgrading an older Brain installation, `/brain-init` **replaces obsolete Brain-managed policy sections as a unit** with the new bundled policy while retaining the saved Brain location and unrelated project instructions. It previews ambiguous customizations for user approval rather than overwriting them silently; the deterministic CLI alone does not migrate an existing customized policy. `/brain-init` installs it from `${CLAUDE_SKILL_DIR}/../brain-init/references/CLAUDE.local.md` and preserves project-specific instructions when merging into an existing file; it asks before resolving conflicting instructions. It excludes an untracked file locally through Git's `info/exclude` (a tracked file remains tracked), and also saves a `Project brain:` line there when you specify an external brain. Claude Code loads it from the working directory and every folder above it, so worktrees inside the checkout, such as `.claude/worktrees/`, use it too. Keep `brain-init/references/CLAUDE.local.md` in sync when changing the policy. Keep `brain-init/references/USAGE.md` and `brain-init/references/README.md` in sync with the distribution guides when updating their content.

`brain-brainstorm/scripts/` is an optional browser companion for mockups. It needs Node.js, has no npm dependencies, and makes no network request beyond localhost. It is adapted from obra/superpowers (MIT; see `brain-brainstorm/scripts/LICENSE` and `brain-brainstorm/scripts/README.md`).

`brain-review-architecture`, `brain-review-security`, and `brain-review-merge-request` read the shared finding format and review-storage rules from `${CLAUDE_SKILL_DIR}/../brain-review-code/references/findings.md` and `${CLAUDE_SKILL_DIR}/../brain-review-code/references/report-storage.md`, so install them together with `brain-review-code`. Likewise, `brain-init` uses `brain-update`'s root-file rules and templates, so install the two together.

Skills labeled **manual** use `disable-model-invocation: true` and must be explicitly invoked (for example, `/brain-review-merge-request`). Other skills may be selected when relevant, and can also be invoked explicitly.

`tests/` contains development fixtures and scenarios; it is not an installed Claude Code skill. Copy only the `brain-*` directories into `.claude/skills/`. Use `brain-test-skill` for behavioral verification (see [Verification](#verification)).

See `USAGE.md` for example workflows, when to use `brain-brainstorm` and `brain-plan`, and how `/brain-next` determines the next step or explicitly reconciles documents. `/brain-init` can also be rerun to install or reconcile the policy and missing guides in a project whose brain already exists. It never overwrites a changed `.brain/USAGE.md` or `.brain/README.md` without permission. The guides are referenced selectively rather than loaded automatically.

## The project brain

```text
.brain/
├── 00_index.md          Inventory, status, last-synced commit, main branch
├── USAGE.md             Bundled workflow guide; reference only
├── README.md            Bundled skill reference; reference only
├── 01_about.md … 09_user_decisions.md
├── glossary.md          Canonical terminology
├── open_questions.md    Outstanding user decisions
├── spikes.md            Unverified technical assumptions
├── state.md             Project-wide feature status and links (not a global current-step pointer)
├── adrs/                Established, durable architecture decisions
├── sources/             Mappings of authoritative technical sources
├── knowledge/           Topic-oriented technical context
├── planning/            Multi-session decision/research tickets
├── reviews/             <type>/<NN>-<slug>/review.md
├── diagnoses/           Investigation records when needed
├── pending/             Branch-specific knowledge pending merge
└── features/
    └── <feature-slug>/
        ├── 01-brief/brief.md
        ├── 02-specifications/<name>.md
        ├── 03-components/<name>.md
        ├── 04-implementation-plans/<name>.md
        ├── 05-tasks/TASK-<NNN>-<name>.md
        └── execution.md
```

The five numbered feature folders represent progressively more concrete documents, not mandatory steps. `brain-decompose-feature` defines functional pieces; `brain-design-implementation` owns stable technical implementation plans; `brain-write-tasks` turns governing plans into verifiable actions; and `brain-implement` separately maintains mutable progress in `execution.md`. No legacy feature-document paths or automatic migration are supported.

**Reading:** Project-aware skills load the project-knowledge root files once per session, excluding the bundled reference guides, and inspect relevant feature documents or technical knowledge on demand. Verify task-critical implementation facts against the current code and Git state. Avoid loading the full feature catalog into each agent context.

**Writing:** All producers use `brain-init/references/compact-writing.md` for new or substantively revised content; `/brain-compact` previews optional rewrites of existing files and routes explicitly authorized edits through the file owners. It never automatically rewrites governing documents. `brain-init` installs the project brain, policy, and bundled guides. `brain-update` owns root knowledge, ADRs, source maps, and the document index; each feature-producing skill exclusively owns its respective numbered level. `brain-implement` owns `execution.md`. `brain-update` indexes and reports problems with producer-owned documents without rewriting them.

**Git and worktrees:** `.brain/` is untracked by default, using the repository's local `info/exclude`. A shared brain in the main checkout cannot be written from an isolated worktree session; keep the brain outside the checkout when such sessions need to update it. Use `/brain-init <path>` to register an external location. `brain-update` keeps main-branch project facts separate from pending feature-branch changes under `pending/`.

**Authoritative sources:** Designated protocol or external specification documents remain authoritative. `brain-update` indexes them under `sources/` and organizes verified topic details under `knowledge/`; those summaries do not override original requirements.

## Collaboration rules

`CLAUDE.local.md` contains the decision policy, which the skills reference instead of restating:

- **Investigate facts independently.** Read code, tests, configuration, documentation, and the brain rather than asking questions the repository can answer.
- **Respect established decisions.** Follow established specifications, architectural decisions, ADRs, and the decisions recorded in `.brain/09_user_decisions.md`.
- **Make routine local choices.** Naming, private helpers, and ordinary test details do not need repeated approval.
- **Consult on consequential choices.** Changes to product behavior, ownership, lifecycle, public contracts, persistence, or meaningful architecture require a recommendation and your decision *before* implementation.
- **Preserve your code design.** Confirmed preferences for patterns, component owners, interfaces, and exact signatures are respected. A blueprint exposes implementation structure for review; illustrative examples are allowed to evolve without pretending every helper was prescribed.
- **Review code incrementally by default.** `brain-implement` uses collaborative mode unless you explicitly select guided or autonomous. The collaboration mode (approval frequency) is separate from inline/subagent execution mode.

For example, a request to extend communication in an existing `Session` does not authorize silently moving connection ownership into a new `ConnectionManager`. Claude should explain the concrete reason for such a change, compare it with extending `Session`, and ask you which design to adopt.

**Private notes:** `.brain/.notes/` is user-owned. Brain skills and discovery tools must ignore it; only read specifically requested notes when the user explicitly directs that access. Never modify these notes.

## Model tiers and recommended models

`CLAUDE.local.md` is the **authority for role-to-model assignments**: standard tier = Sonnet and strongest tier = Opus. The recommendations below are **starting points for the main session**, not hard requirements or overrides of the policy. Use the latest available model in each family; do not pin these recommendations to a version. Existing skill rules govern whether Claude suggests a `/model` switch, and delegated subagents continue to use the explicit assignments in `CLAUDE.local.md` (including Sonnet implementers/reviewers and Opus final review/fix roles).

| Skill | Default main-session model | When to deviate |
|---|---|---|
| `brain-init` | **Sonnet** | **Opus** for a large or unfamiliar repository, contradictory legacy documentation, or tricky project/brain migration decisions. |
| `brain-update` | **Sonnet** | **Opus** for importing a large, dense multi-system specification, reconciling conflicting authoritative records, complex rebases, or broad re-verification after history changes. |
| `brain-brainstorm` | **Opus** | **Sonnet** if requirements and ownership are already settled and only a narrow, low-risk choice remains. |
| `brain-compact` | **Sonnet** | **Opus** if preserving nuanced, conflicting or safety-critical normative content needs difficult cross-document reasoning; never skip producer ownership or consequential user decisions. |
| `brain-next` | **Sonnet** | **Opus** for consequential or ambiguous requirements, cross-system decisions or conflicting execution evidence; in explicit reconciliation mode follow the relevant producer-skill guidance. |
| `brain-decompose-feature` | **Sonnet** | **Opus** when component boundaries, requirement ownership, or cross-system dependencies are unusually ambiguous or consequential; preserve existing ownership unless the user establishes a consequential change. |
| `brain-diagnose` | **Sonnet** | **Opus** for intermittent concurrency bugs, distributed client/server failures, intricate lifecycle issues, or evidence supporting several competing root causes. |
| `brain-distill-content` | **Sonnet** | **Opus** for lengthy, deeply interdependent technical or protocol material where losing a qualification could change the meaning. Check exact contractual wording regardless of model. |
| `brain-design-implementation` | **Opus** | **Sonnet** for a small, familiar change with established architecture and straightforward interfaces; use Opus for consequential ownership, API, or cross-service design. |
| `brain-explain-changes` | **Sonnet** | **Opus** for unusually intricate cross-file execution paths, distributed behavior or complex concurrency; keep the explanation direct and interactive regardless of model. |
| `brain-implement` | **Sonnet** | **Opus** for tightly coupled multi-system changes, byte-exact protocol work, concurrency/state-machine correctness, risky migrations, or repeated design/test failures. Merely changing many files does not itself require Opus. In **subagent-driven** execution, keep the main coordinator on Sonnet as the policy specifies; explicit subagent/final-review roles follow the policy table. |
| `brain-pair-program` | **Sonnet** | **Opus** when explaining or revising complex concurrency, protocols or architectural choices with the developer; use the explicitly selected pair and execution modes regardless of model. |
| `brain-plan` | **Opus** | **Sonnet** when the architecture and requirements are settled and the work is primarily sequencing known tasks and maintaining planning state. |
| `brain-refine-backlog` | **Sonnet** | **Opus** for ambiguous cross-service requirements, major compatibility constraints, or complex dependency and acceptance-criteria conflicts. |
| `brain-review-architecture` | **Opus** | **Sonnet** for a narrow, well-understood module or interface assessment with few architectural tradeoffs. |
| `brain-review-code` | **Sonnet** | **Opus** for broad, high-risk changes involving multiple interacting services, concurrency, security boundaries, exact wire contracts, or hard-to-trace regressions. Delegated assessment subagents remain Sonnet unless the central policy is changed. |
| `brain-retro` | **Sonnet** | **Opus** for ambiguous, consequential process causes across multiple skills or subsystems; always read-only and manual. |
| `brain-review-merge-request` | **Sonnet** | **Opus** for large, consequential MRs/PRs with substantial cross-module behavior, protocol/security impact, migration risk, or difficult requirement reconciliation. |
| `brain-review-security` | **Opus** | **Sonnet** only for a narrowly scoped, well-understood check with explicit threat assumptions; retain Opus for consequential trust-boundary, authentication, authorization, or cryptographic decisions. |
| `brain-test-skill` | **Sonnet** | **Opus** when designing subtle adversarial scenarios or interpreting ambiguous, high-impact behavior failures. Test agents should still run at the tier of the role being tested, as defined in the policy. |
| `brain-write-spec` | **Opus** | **Sonnet** when transcribing fully settled, unambiguous requirements with no consequential decisions remaining. |
| `brain-write-tasks` | **Sonnet** | **Opus** when dividing tightly coupled, multi-system work into safe increments requires difficult dependency or protocol reasoning. |
| `write-human` | **Sonnet** | **Opus** for lengthy, high-stakes, or technically dense prose where preserving nuanced qualifications and exact meaning requires careful cross-reference checks. Neither tier may invent or alter facts. |

**Selection rule:** Prefer Sonnet for bounded execution, mechanical documentation, and routine review; use Opus when a mistake is costly and success requires reconciling ambiguous requirements, architecture, or interacting subsystems. Escalate for **reasoning difficulty and consequence**, not just feature size or file count. For a fixed task, a stronger model does not replace exact specifications, golden-vector tests, appropriate tool checks, or independent review. Keep risk-proportionate verification regardless of model; no routine approval checkpoint is required. See [Anthropic's model-selection guidance](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) for current model capabilities.

## Skills

| Skill | Purpose | Use when | Typical output |
|---|---|---|---|
| `brain-init` | Installs or merges `CLAUDE.local.md`, copies the bundled `USAGE.md` and `README.md` guides, then creates the project brain when needed. For an existing brain, installs any missing guides and saves a supplied brain path without rebuilding project knowledge. | A project has no brain yet, its brain lives elsewhere, or its workflow guides need installing. | `CLAUDE.local.md`, `.brain/` root knowledge and reference guides, or a `Project brain:` line. |
| `brain-update` | Keeps the brain in sync with code, decisions, and authoritative technical documents; builds section maps and topic-based knowledge with exact source references. | You explicitly request knowledge sync or source ingestion; other skills never call this automatically. | Updated root knowledge, ADRs, `.brain/sources/`, and `.brain/knowledge/`. |
| `brain-brainstorm` | Resolves open requirements and design decisions through a visible decision table, lens-guided options, and dependency-ordered questions. Every behavior you could observe is your decision. It keeps asking until you say to write up, and lists each change as current → new with the reason, plus what stays unchanged and any assumptions for you to confirm. For a decision you would look at, such as a page layout or a diagram, it offers a browser tab with mockups. | Behavior, constraints, or architectural direction is unclear. | A confirmed direction summary and optionally a written brief; no automatic update. |
| `brain-compact` **(manual)** | Previews compact, information-preserving rewrites of existing `.brain` documents and coordinates application through their owning skills. Preserves established decisions, history, evidence and references; no parent-hash reapproval. | When an existing feature or project knowledge document is wordy. | Proposed before/after diff with owner and dependency impact; approved owner-applied changes when possible. |
| `brain-next` **(manual)** | Recommends one next action from established decisions, dependencies, per-feature `execution.md` and Git/code. Favors brainstorm (when needed) → direct implementation, with optional spec/design, with optional, justified decomposition/tasks. `--reconcile` coordinates affected document owners. | After any stage or when requesting documentation reconciliation. | One primary next command plus optional steps with concrete reasons; no extra progress ledger. |
| `brain-diagnose` | Investigates failures using reproduction and discriminating hypotheses; applies a bounded fix only when authorized. Reproduces the failure before fixing, traces root causes to their source, changes diagnostic approach when repeated fixes fail, and uses a red-flags list. | A failure, regression, or intermittent issue needs explanation. | Diagnosis in conversation; `.brain/diagnoses/` only on request. |
| `brain-distill-content` **(manual)** | Removes verbosity from technical documents while preserving all material information and accuracy, reorganizing where that reads more clearly. | AI-generated docs, MR descriptions, or RFCs are padded. | The distilled document. |
| `brain-decompose-feature` | Maps established requirements to coherent functional component documents, with complete traceability and established user decisions. | A feature has meaningful functional pieces that benefit from separate design. | `.brain/features/<slug>/03-components/` documents. |
| `brain-design-implementation` | Investigates the real code, then collaborates with you on files, ownership, call flow, important signatures, method outlines, unchanged boundaries, testable increments, and design review. Writes no production code; distinguishes binding constraints from illustrative sketches. | A substantial feature or code structure you want to influence before implementation. | Technical plan document(s) in `.brain/features/<feature-slug>/04-implementation-plans/`. |
| `brain-explain-changes` | Interactive code understanding at any scope: explains purpose, implementation, design rationale and cross-file interactions, using verified source and a final cumulative diff for branch walkthroughs. Pauses for questions; not a code review or an approval. | You want to understand one function, an unfamiliar file, connected changes, or an entire branch while reviewing. | Read-only walkthrough in conversation; preserves implementation review checkpoints. |
| `brain-implement` | Implements explicitly requested work with or without specs/plans in small verified behavioral increments, preserving actual diffs/tests with collaborative user **code-review checkpoints by default**, guided larger checkpoints or opt-in autonomous execution. Inline/subagent execution is independent. Proposes commits but commits only if explicitly asked. Performs proportionate final review. | You are ready to change code, with or without a formal spec; complex/high-risk work needs deeper reasoning but no mandatory blueprint. | Code changes and verification; optional `execution.md` for multi-session progress, separate from governing plans/tasks. |
| `brain-pair-program` | Planned or informal pair programming and code feedback with adaptive, dependency-safe increments, design explanations, verification and user acceptance after each coherent code increment, with no document approval statuses. **AI-led (recommended)**: Claude edits; **developer-led**: user edits from Claude's proposals; **Learning Mode**: user proposes and implements, with Claude mentoring, debugging guidance and prioritized code feedback. Asks when unspecified. | You want to shape implementation piece by piece and discuss design choices while the code is being written. | One verified increment at a time; optional shared feature `execution.md` as `brain-implement`, not a new ledger. |
| `brain-plan` | Tracks multi-session planning with dependency-aware research, consult, prototype, and task tickets. | An initiative has many interdependent decisions and spans days or sessions. | `.brain/planning/<feature>/INDEX.md` and planning tickets. |
| `brain-refine-backlog` | Reviews Jira stories for refinement readiness without changing them. | Preparing for backlog refinement. | Suggested gaps, draft acceptance criteria, and questions. |
| `brain-review-architecture` | Discovers architectural friction **or** assesses a selected boundary, checks relevant previous reviews, and records coverage and finding dispositions. | You want improvement candidates or a focused design evaluation. | Findings in conversation; standalone reviews save `.brain/reviews/architecture/<NN>-<slug>/review.md` by default when a brain is writable. |
| `brain-review-code` | Assesses a bounded change set for correctness, requirement fit, and repository fit, inline or with explicitly authorized subagents (no automatic delegation based on size). | A substantive change needs review, or you request one. | Three-section findings report and requirements coverage table; optional `.brain/reviews/code/<NN>-<slug>/review.md`. |
| `brain-retro` **(manual)** | Analyzes evidenced workflow friction and suggests up to three durable improvements; never edits files or runs automatically. | After repeated avoidable rework, context loss, confusing instructions or an explicit request. | Read-only proposals with evidence, confidence and verification ideas. |
| `brain-review-merge-request` **(manual)** | Reviews an MR/PR against Jira acceptance criteria using `brain-review-code`, adding coverage, tests, performance, and a merge recommendation. Read-only except requested report export. | You want an advisory merge assessment. | Consolidated findings and Approve / Request changes; optional `.brain/reviews/merge-request/<NN>-<slug>/review.md`. |
| `brain-review-security` | Examines realistic threats, trust boundaries, access control, credentials, and sensitive-data flows. | Work changes a security boundary or you request an audit. | Findings in conversation; optional `.brain/reviews/security/<NN>-<slug>/review.md`. |
| `brain-test-skill` | Tests whether a skill changes what an agent does by running it in fresh agents on throwaway fixtures, before and after a change, with pressure scenarios for rules an agent may skip. It reports pass or fail per criterion with verbatim quotes, and never reports a reading of the skill as a test result. | You want to know whether a skill's rule holds, or you are creating a skill or changing what one does. | Per-criterion results in conversation, also recorded in the project's scenarios file when a skill changed. |
| `brain-write-spec` | Records established requirements, invariants, concrete examples, and decisions without inventing missing choices; each spec is self-checked and read by a fresh builder reviewer. | A substantial feature needs a stable implementation contract. | `.brain/features/<feature-slug>/02-specifications/<NN>-<slug>.md`. |
| `brain-write-tasks` | Decomposes established behavior into written executable tasks with real dependencies, stable IDs, acceptance examples and coverage; review is risk-proportionate, not an approval gate. | Established design or direct requirements benefit from optional executable task decomposition. | `.brain/features/<feature-slug>/05-tasks/TASK-<NNN>-<slug>.md`. |

## Compacting existing Brain documentation

Use `/brain-compact .brain/features/<feature-slug> --preview-only` to **preview**, without modifying files, a reduced-prose version of one feature's documents. Review the diff and authoritative references; request an owner-applied edit only when normative meaning, provenance and verification history are preserved. Historical parent hashes do not require descendant reapproval. A broad `/brain-compact .brain` request works in reviewed batches, never a bulk silent rewrite. All new documents use the same concise-writing rules automatically.

## Improve the workflow after friction

Invoke `/brain-retro <feature>` only when needed: it examines repeated preventable rework, unclear skill instructions or duplicated context retrieval and recommends up to three targeted fixes. It is **manual and read-only**; `brain-implement`, `brain-review-code` and `brain-next` may suggest it **optionally**, never call it automatically. `brain-update` still synchronizes knowledge. A normal review does not need a retro.

## Pair programming rather than delegating the entire implementation

Use `/brain-pair-program <feature>` **instead of** `/brain-implement <feature>` to shape established feature behavior in real time, or invoke it **directly without a spec/plan** for informal coding, design discussion or work-in-progress review. Claude asks **AI-led (recommended)**, **developer-led**, or **Learning Mode** if not specified, and separately confirms inline/subagent execution. In AI-led Claude writes one logical piece and presents its diff; in developer-led you write that piece and Claude inspects **your real code**. All three discuss meaningful tradeoffs, verify available behavior, and **wait for approval** after every increment. Learning Mode starts with the objective and invites your approach before presenting code; Claude mentors, helps debug and reviews your work without automatically generating the solution. Build prerequisites before consumers and preserve existing binding decisions. Use the shared `execution.md` for tracked feature work, but don't invent plans, tasks or a progress file for informal sessions. Review requests alone never authorize edits. See USAGE for a Spring Boot example.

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
4. To understand the code before approving it, run `/brain-explain-changes` with a question, file, symbol, or branch. It explains actual behavior, interactions and recorded/inferred design rationale in manageable pieces, without modifying code or advancing the implementation checkpoint.
5. Update relevant existing documentation if user-facing behavior changed. Invoke `brain-update` separately only on explicit request.

### Substantial feature

Example: Add a share-link capability for notes.

1. Use `/brain-brainstorm` to resolve permission semantics, revocation, expiration, and major design preferences. When useful for durable continuity, it writes a complete brief under `01-brief/` without document approval metadata.
2. Use `/brain-write-spec` to record stable requirements, invariants, examples, and governing constraints in `02-specifications/`.
3. Use `/brain-decompose-feature` when distinct functional responsibilities require explicit coverage and boundaries. Approve the resulting `03-components/` set.
4. Use `/brain-design-implementation` to inspect real source code and agree on affected files, ownership, interfaces, and verification. Write the established binding technical design in `04-implementation-plans/` with no approval status transition.
5. Use `/brain-write-tasks` when executable increments improve reliability or multi-session coordination. The governing `05-tasks/` definitions reference their plans, requirements, and dependencies.
6. Use `/brain-implement` to execute authorized tasks, verify behavior, and review coherent increments. Track actual progress and verification in an optional `execution.md`, never by rewriting the governing implementation plans.

**Default path:** optional `brain-brainstorm` → optional `brain-write-spec` → optional `brain-design-implementation` → `brain-implement` **or `brain-pair-program`**. Simple functional boundaries can live in the specification, and ordered verifiable increments in the design. Use `brain-decompose-feature` only for meaningful separate requirement ownership/coverage, and `brain-write-tasks` for complex dependencies, delegation or multi-session handoff. Existing affected component/task documents still need their owners' review and approval. For complex unresolved decisions, `brain-plan` may coordinate investigations under `.brain/planning/`.

### Large, multi-session planning effort

1. Use `brain-plan` to record the objective, dependencies, investigations, and decisions in `.brain/planning/<feature>/`.
2. Resolve planning tickets through research, user consultation, or minimal prototypes. These are **not** executable implementation tasks.
3. Once enough behavior is settled, prepare the brief/specifications and (where useful) functional components, established technical plans, and executable tasks.
4. Use `brain-implement` to execute explicitly authorized work, resuming from `.brain/features/<feature>/execution.md` while rechecking Git, code, and verification on each session.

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

Brain implementation has separate collaboration preferences and execution mode. **Inline execution is default**, and subagents require opt-in. The table describes code-review cadence, not document-approval states:

| Collaboration mode | Review checkpoint | Typical use |
|---|---|---|
| **Collaborative (default)** | Show each small coherent verified increment's diff, tests, criteria and deviations, then **wait for user review/approval**. | You want to shape actual classes, interfaces, and source changes. |
| **Guided** | Review larger coherent verified functional increments; **wait for user acceptance** between them. | You care about architecture but not every method detail. |
| **Autonomous (opt-in)** | No routine increment pauses; final review and consequential-decision consultation still apply. | Stable established design and a well-scoped implementation. |

**Execution mode selection:** Inline defaults automatically; subagents require explicit user opt-in. Inline reviews occur in the main session, including builder/final/code reviews. Subagents require explicit opt-in, even for large diffs; nested reviews inherit the selected mode. This is independent of optional discussion cadence and explicit AI-led/developer-led/Learning Mode pairing authorship. Switching collaboration modes requires your direction, not an inferred preference. A full blueprint is optional for a trivial direct fix, but unresolved consequential design decisions remain blockers.

**Code-review checkpoint:** In collaborative/guided modes, Claude shows actual diffs, covered criteria and executed checks, and waits for user acceptance or revisions. Autonomous omits routine pauses. No document acceptance status is created. Commits are suggested, not required; Claude commits only at your explicit request.

## Resuming implementation across sessions

A substantial feature keeps stable design and mutable execution evidence in **different documents**:

```text
.brain/features/start-machine/
├── 02-specifications/message-contract.md
├── 03-components/message-routing.md
├── 04-implementation-plans/routing.md
├── 05-tasks/TASK-001-register-handler.md
└── execution.md
```

`brain-design-implementation` writes established technical plans; `brain-write-tasks` creates tasks; `brain-implement` reads those definitions and records progress, review base, branch/worktree, verification results, deviations, and optional progress checkpoints only in `execution.md`. On resume it verifies actual source code, Git state, and tests instead of trusting old checkmarks. Binding plan changes require focused reconciliation of affected scope; only unresolved consequential choices require user consultation. **`brain-next` reads this per-feature state plus approved documents and repository evidence; `state.md` is only for feature discovery. No additional global progress file is needed.**

## Verification

Implementation uses focused test-first increments, starting from the specification's examples and covering stated invariants and failure paths beyond them. In collaborative/guided mode, **technically verified is not finished until you review the increment**. A user may revise code between increments; Claude compares the actual diff and reruns impacted checks rather than undoing user edits. At completion, validation is proportional to scope and risk. `brain-review-code` runs for substantial or consequential changes, **not every trivial edit**; in subagent-driven mode each task also gets a task review with evidence-driven correction without a fixed round limit. `brain-review-security` is similarly risk-based. Review findings are handled by `${CLAUDE_SKILL_DIR}/../brain-implement/references/review-feedback.md`: verify before acting, and push back with evidence. No task is marked done without meaningful verification inspected in that session; when automated tests are inapplicable, alternatives and their limitations must be recorded.

All four `brain-review-*` skills share the severity, confidence, and finding format in `${CLAUDE_SKILL_DIR}/../brain-review-code/references/findings.md`, plus the per-review folder layout in `${CLAUDE_SKILL_DIR}/../brain-review-code/references/report-storage.md`. New reports always use `.brain/reviews/<type>/<NN>-<slug>/review.md`; existing flat review reports remain readable. Standalone architecture reviews save by default when a brain is writable; other review skills save only when requested or needed by an invoking workflow.

`brain-test-skill` supports behavioral verification in fresh agents against throwaway repositories, comparing original and changed skills. The development fixtures and scenarios are included in the source archive, but are not part of the installed skills; static checks alone do not prove agent behavior. Run behavioral tests before relying on a changed rule in production.

## Reviews

Significant documents and work-item sets receive an author self-check, with a builder review when risk or user request warrants it. Inline self-review is the default; a fresh reviewer requires explicit subagent opt-in. Label inline self-read as weaker than an independent review.

| Skill | Review |
|---|---|
| `brain-brainstorm` | None |
| `brain-plan` | Owns investigation and decision tickets; executable tasks are produced separately from governing technical plans |
| `brain-write-spec` | Write a complete spec → check examples/coverage → optional builder review |
| `brain-write-tasks` | Write task files → check dependencies, examples and coverage → optional builder review |
| `brain-design-implementation` | Investigate source → write complete design → verify contracts → optional builder review; no production edits |
| `brain-implement` | Inspect current source → implement coherent increments with tests → review actual diff and risks → optional execution/handoff record; code-review acceptance before the next increment in collaborative/guided modes |

Questions only you can answer come in one message, and anything left unanswered becomes an Open Decision, a blocked component/task, or an execution Blocker. A blueprint alone never authorizes production code edits; an explicit user request does, within established scope. The execution record's Review Focus lists failure cases no Example covers, and the final review checks each one. The shared reviewer prompt is `${CLAUDE_SKILL_DIR}/../brain-review-code/references/builder-review.md`.

