# Deterministic Brain v4 tooling

Use `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool"` for deterministic operations; Python, Node and POSIX shell fallback are available. V4 tools scaffold **optional** documents without `status` or `parent_hashes` metadata, and validate IDs, actual references, amendment supersession and cycles, without approval gates. Existing v4 `status`/hashes are accepted as archival only.

- `init --brain ...`: install version-marked Brain policy, index and guides.
- `doc new --brain ... --feature ... --kind brief|specification|component|plan|task --slug ... [--parent ID]`: optional stage, no parent prerequisite.
- `doc new --kind execution|planning-index|planning-ticket|diagnosis|review`: optional auxiliary record.
- `validate --brain ... [--check-coverage]`: structural checks; `--affected ID` reports linked docs. Historical `--show-parent-hashes` is compatibility-only.
- `record ...`: append verified execution evidence when an execution record exists.
- `context ...`: optional discovery; a context list is not an exclusion list.
- `git ...`: Git inventory and branch pending entry.

Always preview writes, honor worktree scope and `.brain/.notes/`, preserve user data, and never treat scaffolding or validation as approval/authorization. No tool automatically calls `brain-update`.

---

## Detailed original v4 technical workflow (without approval machinery)

Use the following technical guidance only when applicable. The current skill and shared policy override historical approval gates, automatic updates, mandatory stage transitions and execution-mode prompts.

# Deterministic Brain tooling

All writes preview by default. After confirming the Brain path and **authorized** write scope, use `--apply --authorized-root PATH`. The root must actually cover every destination; don't choose a broad ancestor just to defeat workspace restrictions. For separate external Brain and repository locations, or an existing customized policy/index that cannot be automatically reconciled, use the skill's existing narrower safe operations or ask the user. Never bypass denied writes with another runtime or tool.

| Family | Deterministic operation |
|---|---|
| `init` | `init --repo <repo> --brain <brain> --tracking ignored|tracked [--save-location]`; create index, install bundled guides and absent policy, exclude untracked personal policy from Git; preserve conflicting files and refuse a mismatched saved Brain path |
| `doc` | `doc new --brain <brain> --feature <slug> --kind brief|specification|component|plan|task --slug <slug> [--parent ID]`; stable IDs, canonical metadata, draft status |
| `doc` | `--kind execution|planning-index|planning-ticket|diagnosis|review`; optional record; review requires `--report-type architecture|code|merge-request|security` |
| `git` | `git --repo <repo> [--since SHA]` lists changes; `git --brain <brain> --pending --branch <branch> --at YYYY-MM-DD` creates an empty pending scaffold, not branch facts |
| `record` | `record --brain <brain> --feature <slug> --event <slug> --detail <one-line fact>` appends a unique factual execution checkpoint |
| `brain-context` | `sh <installed-brain-init>/scripts/brain-context plan --brain <brain> --branch <branch> [--feature <slug>] [--path <source-path>]` provides an **optional** READ-list candidate discovery tool for feature work; `map --brain <brain>` generates an all-global reviewed scope-map starter. See `safe-context-loading.md`. |


The existing `validate_feature_docs.py` remains available for compatibility. The CLI is exercised with identical fixtures under Python, Node and shell; report unsupported formats rather than silently weakening validation. `context` and `brain-context` are optional discovery aids; the policy requires reading governing core and task-related technical knowledge and broadening context when coverage is uncertain.

Implementations: `brain-init/scripts/brain-tool`, `brain-tool.py`, `brain-tool.mjs`, `brain-tool.sh`, `brain-tool-scan.awk`, `brain-tool-validate.awk`, and `scaffolds/`. Tests: `tests/test_deterministic_tool_contract.py`.
