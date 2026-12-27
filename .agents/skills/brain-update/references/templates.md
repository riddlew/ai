# Brain Templates

Adapt the content to the project. Keep the header lines of `00_index.md` exact; other skills and later runs parse them.

## `00_index.md`

```markdown
# Project Brain Index

Last synced: unverified
Initialized at: <full commit> (<date>)
Git: ignored
Main branch: main

## Constraints and topics

| File | Purpose | Status |
|---|---|---|
| knowledge/wire/temperature.md | Thermal field and sentinel | partial |

## Documents

| Path | Purpose | Status |
|---|---|---|
| `USAGE.md` | Brain Skills workflow examples and selection guide | reference |
| `README.md` | Brain Skills catalog and installation reference | reference |
```

Omit example rows on creation. Use actual tracking mode and branch. Add `Last scanned: <full main SHA>` after incremental disposition. Add `Unresolved: <topic or evidence reference>` only for open gaps. Replace `Last synced: unverified` with `Last synced: <full main SHA> (<date>)` only after full audit. Preserve legacy headers. Index global constraints, topical entry points, directories and accepted ADRs. Never list every ticket or track progress here.
Keep reports in their existing producer-owned locations such as `reviews/architecture/01-<slug>/review.md`. Link only when needed.

## `pending/<branch>.md`

A `/` in the branch name becomes `--` in the file name (`feature/cue-points` → `pending/feature--cue-points.md`).

```markdown
# Pending brain changes: <branch>

Branch: <branch>
Base: <40-character merge-base sha>
Updated: <40-character branch HEAD sha> (<YYYY-MM-DD>)

Apply these to the root files when the branch merges, after checking each against the merged code.

## <affected topic path>

- **Add:** <constraint and reason>. Source: <exact reference>.
- **Change:** <previous and current obligation>.
- **Remove:** <obsolete claim and evidence>.
```

## Technical knowledge document (optional)

Cite relevant implementation files by exact repository-relative path in backticks, such as `src/HeartbeatSerializer.cs`. The Git inventory uses these references to flag possible drift. Prefer a few governing paths over a complete file list.

Use when a subsystem or API needs durable detail beyond the root overview. Include only applicable sections; avoid function-by-function code duplication.

```markdown
# <Subsystem or API>

## Sources
- `src/path/to/owner`
- `src/path/to/caller-or-test`

## How it works
<Behavior, ownership, flow, and important interactions.>

## Contracts and invariants
<Inputs, outputs, guarantees, edge cases, compatibility limits.>

## Known pitfalls
<Unexpected behavior and constraints worth preserving.>

## Verification
<What was checked, on which branch/revision; what remains uncertain.>
```

## `sources/<source-slug>.md` (authoritative source map)

Use one source map per designated authoritative document. Do not claim the full document was indexed unless all relevant sections were actually inspected.

```markdown
# <Document title> — Source Map

Authoritative source: `docs/<path-to-original.pdf>`
Authority established by: <user instruction or applicable approved project record>
Version / revision: <version or "unknown">
Content fingerprint: <SHA-256 or "not available">
Checked: <YYYY-MM-DD>
Coverage: indexed / partial / unverified / stale

## Scope
<Which systems, protocols, and versions the source governs.>

## Section map
| Source section / page / table | Technical topic | Brain knowledge | Coverage |
|---|---|---|---|
| §3.1, pp. 14–16, Table 2 | Frame header | `knowledge/protocols/tcp-framing.md` | indexed |
| §3.2, p. 17 | Error handling | `knowledge/protocols/errors.md` | partial |

## Missing or uncertain coverage
<Unreviewed sections, unreadable diagrams, ambiguous source locations.>

## Source changes
<Meaningful changes since the previous verified version and affected knowledge paths.>
```

Use exact references found in the original; the values above are illustrative.

## `knowledge/<domain>/<topic>.md` (source-derived technical knowledge)

Keep documents topic-specific. Include only applicable sections; use precise references for each important contract, especially message formats and state-machine transitions.

```markdown
# <Technical topic>

## Provenance
- Governing source: `docs/<path-to-original.pdf>` (version <...>)
- Source map: `sources/<source-slug>.md`
- Relevant sections: <actual section IDs, pages, tables, figures>
- Checked: <YYYY-MM-DD>; coverage: current / partial / stale

## How it works
<Useful technical model: responsibilities, flow, and interactions.>

## Explicit source requirements
- <Behavior, field layout, ranges, failure semantics, or timing rules.>
  Source: <exact section/page/table/requirement ID>.

## Contracts and pitfalls
<Important invariants, edge cases, version limits, and common mistakes.>

## Current implementation (if verified)

Verified at: <full commit and source revision, or unverified>
- <Code path and observed behavior, or "not yet implemented".>

## Uncertainty and verification
<Missing evidence, disagreements with code, checks needed against the original.>
```

The original source remains authoritative. Do not copy entire documents, invent details for uninspected sections, or record source requirements as user-approved decisions.

## Compact entry rule

Use `brain-init/references/compact-writing.md` for project root facts, decisions, source summaries, indexes and ADRs. Prefer concise clauses, stable paths and a table for repeated fields; retain user rationale and source/verification scope, do not silently replace normative requirements with summaries.

## `decisions.md` entry

```markdown
- **<YYYY-MM-DD> — <Decision, stated as chosen>.** <Rationale the user gave, or "No rationale given.">
  Source: <conversation | specs/NN-<slug>.md | adrs/NNNN-<slug>.md>
```

## `glossary.md`

```markdown
| Term | Definition | Code / DB | Avoid |
|---|---|---|---|
| **Crate** | A named, ordered collection of tracks. | `Crate` class; `playlists` table | "Playlist" in user-facing text |
```

When the project has several domains, use one section and table per domain.

## `open_questions.md` entry

```markdown
- **<Question?>** <Why it matters.> Blocks: <what, or "nothing yet">. Raised <YYYY-MM-DD>.
```

## ADR

ADRs are authored by `brain-brainstorm` or `brain-write-plans` under `brain-init/references/adr-authoring.md`. Use that shared compact template (status, scope, decision source, alternatives, rationale, consequences, references, optional supersession). `brain-update` **indexes existing ADRs and links their decisions**; it never creates, rewrites or silently approves ADR content.
