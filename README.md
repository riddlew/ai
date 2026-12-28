# Brain skills

Claude Code and Codex each have 23 skills and an optional Orca coordination adapter. Each provider has its own instructions, scripts, references, fixtures and tests. No build step is required.

| Provider | Install from | First use | Guides |
|---|---|---|---|
| Codex | `.agents/skills/` | `$brain-init` | [Catalog](.agents/skills/brain-init/references/README.md) · [Examples](.agents/skills/brain-init/references/USAGE.md) |
| Claude Code | `.claude/skills/` | `/brain-init` | [Catalog](.claude/skills/brain-init/references/README.md) · [Examples](.claude/skills/brain-init/references/USAGE.md) |

Copy the skill directories together into the matching project directory or the same path under your home directory. Keep sibling skills together because they reference each other. Skip the top-level `tests/` directory when installing. You can use individual workflows without initializing a Brain.

Codex reads project instructions from `AGENTS.md`. Review the proposed policy changes before installing in an existing project. Both providers can use the same project Brain. If a shared Brain already contains customized guides, initialization preserves them.

## Local verification

Run these commands inside the provider’s skills directory with Python 3.11+, Node.js 22, Git and a POSIX shell.

```sh
python3 -m unittest discover -s tests -p 'test_*_contract.py'
python3 -m unittest discover -s brain-board/tests
python3 -m unittest discover -s orca-coordination/tests
python3 brain-init/scripts/validate_feature_docs.py tests/fixture/hierarchical-brain/.brain/features --check-coverage
```

For changes to Brain behavior, check whether the other provider needs an equivalent change. Run each provider’s own tests. The [Codex scenario guide](.agents/skills/tests/AGENT_TESTING.md) explains how to prepare fixtures and preview model runs without starting a paid session.
