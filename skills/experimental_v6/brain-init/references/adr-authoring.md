# Architecture Decision Records (ADRs)

This is the shared authoring contract for `brain-brainstorm` and `brain-write-plans`. An ADR is **durable architectural rationale**, not a new feature-document stage, implementation approval, or duplicate specification. The user retains authority over consequential decisions. Follow `CLAUDE.local.md` for Brain discovery, the private `.brain/.notes/` boundary, and authorized writes.

## When an ADR is warranted

As decisions become **established**, evaluate their significance without asking a separate "should I create an ADR?" question. Create one during an authorized Brain-writing workflow when **all** are true:

1. The choice was confirmed by the user or is an already authoritative project decision. A recommendation, tentative idea, unverified inference, or proposed review finding is **not** established.
2. It settles a meaningful architectural question with credible alternatives: e.g., ownership/lifecycle, component or service boundaries, dependency direction, persistence strategy, public/protocol compatibility, or concurrency/security guarantees.
3. A future maintainer could reasonably choose differently without the **context and rationale**. Reversal difficulty is **not** a prerequisite; even a reversible choice may be important to preserve.

**Skip** ADRs for trivial helpers, naming, incidental implementation technique, arbitrary class splits, routine requirements/examples, choices already documented adequately by an applicable ADR, or speculation. Do not create documents to meet a quota. If a consequential choice is unresolved, report the decision needed; do not write an accepted ADR or invent a default.

## Authorship and safe writing

- `brain-brainstorm` writes an ADR for an established architectural direction when capturing/confirming it. `brain-write-plans` writes an ADR for an established architectural decision discovered during planning or missing an ADR from brainstorming. **Whichever writes first owns the new record**; the other links to it, never duplicates or rewrites it. Both may author a new superseding ADR after a separately established change.
- Before creating anything, inspect `.brain/adrs/`, existing project ADRs, `09_user_decisions.md`, the feature's brief/plan, and relevant authoritative sources for the **same decision** or conflicts. Refer to an existing record when appropriate. Never convert an unrelated alternative into an implicit new design.
- Name new documents `.brain/adrs/NNNN-<slug>.md`. Allocate the next unused **four-digit** number after inspecting the whole ADR directory; do not overwrite or reuse numbers. Only write in the selected Brain with authorized access. If the Brain is absent, or its location is outside authorized write boundaries, report the missing ADR rather than creating another Brain or evading restrictions.
- Keep the ADR short and complete: use the format below. Distinguish user-stated rationale from engineering inferences; cite the actual decision source and links to applicable feature docs, ADRs, code/contract evidence. **Do not assert implementation is merged or live** merely because a decision is accepted.
- For branch-scoped/feature-scoped changes in the shared Brain, state the **feature and branch applicability explicitly** (e.g., "accepted for feature X, planned on branch Y; not yet implemented"). Avoid claiming the architecture is current on main. Shared root `09_user_decisions.md`, `03_architecture.md`, and `00_index.md` remain owned by explicitly invoked `brain-update`; writing an ADR does not authorize modifying these root files. Report the new ADR path for later indexing.
- Link the ADR in the producer-owned brief/specification/plan body when one exists; **never** add an ADR to hierarchical `parents:` metadata. Avoid reproducing its full rationale in each child.
- Preserve historical accepted ADRs **unchanged**. For a newly established decision that replaces one, create a **new numbered ADR** naming `Supersedes: adrs/NNNN-old.md`, explaining the changed scope and rationale. Do not silently change old content, infer supersession, or mark root index status yourself; `brain-update` updates index status on an explicit sync. Report conflicts and any stale descendants.
- ADRs are documentation, **not** authorization to edit production code, trigger a separate approval process, or call `brain-update` automatically.

## Compact ADR format

```markdown
# <Established architectural decision>

Status: accepted
Scope: <project or feature, branch applicability and whether implemented>
Decision source: <confirmed conversation, governing document or authoritative project record>
Supersedes: <existing ADR path, or None>

## Context
<The specific problem and constraints.>

## Decision
<The selected boundary/strategy and what it applies to.>

## Alternatives
- <Viable alternative and why not chosen.>

## Rationale
<User-stated reasons, clearly separated from inferred technical implications.>

## Consequences
<Meaningful trade-offs, risks, and unchanged boundaries.>

## References
<Actual paths/links to brief, plan, ADRs or source evidence.>
```

Use exact facts only, omit nonexistent source citations, and don't claim an alternative was evaluated when it wasn't. For an established choice with no documented alternative, record that honestly rather than inventing one. An ADR can be accepted while its implementation is still pending.
