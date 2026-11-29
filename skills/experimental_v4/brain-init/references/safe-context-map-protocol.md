# Optional context-map discovery protocol (v4)

The deterministic `brain-context plan` tool may list candidate documents by feature, branch and source path. It is an accelerator, **not** an exclusion list or mandatory first step. Use current request and context to select relevant sources; read additional root/feature/ADR documents whenever needed. An unlisted relevant source is not permission to ignore it.

Retain correct branch pending-file isolation and `.brain/.notes/` privacy. Treat map hashes and coverage markers as hints, not authorization or freshness guarantees. Do not introduce stale-approval gates, reread all project documentation without reason, or automatically invoke `brain-update`. Only the explicit update workflow changes owned source maps and root knowledge.

## Conservative retrieval for complicated/high-risk work

An optional brain-context plan begins with actual branch, relevant features and all known source paths including owners, callers, configuration and tests. Returned READ paths must be inspected, but are not proof of semantic coverage or permission to skip other governing documents. Re-run/expand discovery when new dependencies emerge, scope changes, a map becomes stale or compaction loses prior context.

A map is a reviewed path/feature hint, not authority; its fingerprint only establishes content identity, not truth or applicability. For unknown scope, inconsistent/absent mappings, changed source, broken refs or conflicting contracts, read broadly. Always return to the original authoritative text for exact protocol bytes, timing guarantees, migration and security-sensitive claims. Exclude unrelated branches' pending state and private .brain/.notes/. No hard context budget may suppress material evidence.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Optional deterministic context-map protocol (legacy-compatible)


# Safe selective Brain context loading

The objective is to **avoid repeatedly sending unrelated Brain documents into Claude's context** while preserving applicable constraints and verified technical details. This is a conservative retrieval plan, not a replacement for inspecting source code, tests, external authoritative sources, or project instructions.

## Runtime and selection

The bundled launcher is in the installed brain-init skill's scripts/brain-context. Run it with sh. It prefers Python 3.10+, falls back to Node.js 18+, then POSIX shell/awk/Git; no pip/npm dependencies.

First locate the **single** project Brain according to CLAUDE.local.md. Determine the actual Git branch, relevant feature slugs, and **all known candidate source paths** before planning. A guessed or narrowed path list is not coverage. Claude must expand paths after inspecting owners, callers, tests, configuration and related modules.

    sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-context" plan \
      --brain /absolute/path/to/.brain \
      --branch feature/payment-retry \
      --feature payment-retry \
      --path src/payments/gateway.py \
      --path tests/test_gateway.py

Inside brain-init use the local scripts/brain-context instead. Repeat --feature and --path for each relevant part. Paths refer to the repository root, not to the Brain.

The command returns MODE (selective or full), REASON, ordered READ paths relative to the Brain, and BYTES (selected/total). **Actually read every READ file** before proceeding. Never treat the list as a semantic summary. If the command errors, falls back, the map is incomplete, task scope is unclear, or a discovered cross-module dependency is not in the original scope, read broadly rather than forcing a smaller result.

## Guaranteed initial context

When they exist, the following are always selected in selective mode:

- 00_index.md, 01_about.md, 02_features.md, 03_architecture.md
- 09_user_decisions.md, open_questions.md, state.md, glossary.md

The planner selects the active branch's pending file, not other branches' pending files, plus the entire selected feature folder (brief, specs, components, governing plans, tasks, execution evidence), and explicitly scoped ADR/source-map/technical-knowledge documents. It follows document-path and filename references in both directions, conservatively including multiple same-named candidates when ambiguous; purely navigational index/state links do not automatically load every listed document. It also checks Brain text for exact source-path and feature-path mentions.

All task-relevant repository guidance, existing code owners, callers, tests, external specifications and documentation must still be read separately. A source map is a pointer to authority, not proof of protocol bytes or conformance. A verified hash proves unchanged bytes, not correct applicability.

## Scope map

The Brain root may contain a reviewed **context-map.tsv** (UTF-8, tabs). It is a deterministic inventory, not semantic search. Generate a safe all-global starting point:

    sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-context" map \
      --brain /absolute/path/to/.brain

Example fields, with literal tab separators:

    # brain-context-map v1
    03_architecture.md	global	-	<Git blob SHA-1>
    07_integrations.md	scoped	path:src/integrations/	<Git blob SHA-1>
    knowledge/payments/retries.md	scoped	feature:checkout;path:src/payments/	<Git blob SHA-1>

Each data row has four fields: Brain-relative path, mode (global/scoped), selectors, and content hash. Global uses "-" and always loads. Scoped needs feature:<slug>, path:<exact-file>, or path:<directory/>. Multiple selectors are separated with semicolons. Directory matching respects boundaries: src/payments/ does not match src/payments-old/.

## Context expansion and fail-safe behavior

1. Identify branch, features and likely affected source paths, including cross-module owners/callers.
2. Run the planner and read every selected file. If MODE=full, read all returned files. Full fallback omits pending files belonging to other branches.
3. Read additional applicable ADRs, specs, knowledge, original sources, instructions, code and tests discovered during the work. The plan is a minimum set, **never an exclusion rule**.
4. When new owner/caller/test/module paths appear, rerun the plan using all of them. If mappings cannot prove coverage, read broadly.
5. After compaction or a governing content revision, rerun and reload lost context.
