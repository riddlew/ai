# Brain experimental_v4

This folder is the active in-place Brain workflow; Git history preserves the earlier approval-driven implementation. The selected project's `CLAUDE.local.md` contains `Brain workflow version: experimental_v4`. Adoption of the new policy should be explicit and must not rewrite existing historical document metadata.

## Workflow

**Default:** `/brain-brainstorm` (when needed) → `/brain-implement`. A direct `/brain-implement` also works. Specs, plans, tasks, `execution.md`, and `handoff.md` are optional and **never prerequisites**. The user may invoke `/brain-update` once before implementation and once after, but no skill automatically invokes it. No document approval states or mandatory per-increment approval.

Inline execution is default; subagents are opt-in. Pair programming still asks once for AI-led, developer-led or Learning Mode if the user has not chosen; this is separate from execution-mode selection. Use risk-based verification and stop at requested scope. Only the user decides consequential unresolved behavior and architecture.

## Model recommendations

- **Opus:** Complex brainstorming and consequential cross-system architecture or design decisions.
- **Sonnet:** Default for implementation, routine specifications, bounded code review, manual knowledge updates, and optional compaction.
- **Escalate from Sonnet to Opus** when difficult ambiguity, security-critical reasoning, concurrency or conflicting authoritative sources justify the added model cost.

A fresh Sonnet session can resume from concise authoritative decisions and an optional `handoff.md`; do not load the original planning conversation merely because the model changed. These are model-selection guidelines, not mandatory stages or mode prompts.

## Skills (22 Brain skills and write-human)

| Purpose | Skills |
|---|---|
| Core | brain-brainstorm, brain-implement, brain-pair-program |
| Optional planning | brain-write-spec, brain-design-implementation, brain-decompose-feature, brain-write-tasks, brain-plan |
| Brain knowledge | brain-init, brain-update (manual), brain-compact (manual), brain-next |
| Quality and review | brain-diagnose, brain-review-code, brain-review-architecture, brain-review-security, brain-review-merge-request, brain-test-skill |
| Other workflows | brain-distill-content, brain-explain-changes, brain-refine-backlog, brain-retro, write-human |

Review actual source before relying on older Brain knowledge. Preserve `.brain/.notes/` privacy. One authoritative source per decision; handoffs and execution records reference it. Explicit focused amendments supersede only named anchors; conflicting amendments are errors.

For optional detailed engineering examples, see [engineering-case-studies.md](engineering-case-studies.md). These examples are not part of normal skill context loading.

See [USAGE.md](USAGE.md), [feature-document-contract.md](feature-document-contract.md), and [deterministic-tooling.md](deterministic-tooling.md).

[ADVANCED-WORKFLOWS.md](ADVANCED-WORKFLOWS.md) includes substantial engineering scenarios from the previous workflow, adapted to the simplified approval-free process. They are not automatically loaded on every skill invocation.
