# Brain skills

Claude Code and Codex each have 24 skills and an optional Orca coordination adapter. Each provider has its own instructions, scripts, references, fixtures and tests. No build step is required.

| Provider | Install from | First use | Guides |
|---|---|---|---|
| Codex | `.agents/skills/` | `$brain-init` | [Catalog](.agents/skills/brain-init/references/README.md) · [Examples](.agents/skills/brain-init/references/USAGE.md) |
| Claude Code | `.claude/skills/` | `/brain-init` | [Catalog](.claude/skills/brain-init/references/README.md) · [Examples](.claude/skills/brain-init/references/USAGE.md) |

Copy the skill directories together into the matching project directory or the same path under your home directory. Keep sibling skills together because they reference each other. Skip the top-level `tests/` directory when installing. You can use individual workflows without initializing a Brain.

Codex reads project instructions from `AGENTS.md`. Review the proposed policy changes before installing in an existing project. Both providers can use the same project Brain. If a shared Brain already contains customized guides, initialization preserves them.

Use `$brain-explain` in Codex or `/brain-explain` in Claude Code to understand existing code or changes. If you copy skills over an older installation, remove the old `brain-explain-changes` directory to avoid installing both versions.

Use `$commit-msg` in Codex or `/commit-msg` in Claude Code to draft a message from staged changes. Both show the message and ask for confirmation before committing.

## Optional Codex instructions

Copy each template you want from `.codex/` to its destination, dropping only `.global` or `.example`. Adapt the sample project and preferences. If a destination already exists, merge the relevant sections to preserve your instructions and any Brain policy.

| Scope | Template | Destination |
|---|---|---|
| Personal defaults | [AGENTS.global.md](.codex/AGENTS.global.md) | `~/.codex/AGENTS.md` (or `$CODEX_HOME/AGENTS.md`) |
| Shared project instructions | [AGENTS.example.md](.codex/AGENTS.example.md) | `AGENTS.md` at the checkout root |
| Personal project preferences | [AGENTS.override.example.md](.codex/AGENTS.override.example.md) | `AGENTS.override.md` at the checkout root |

[Codex loads one file per directory](https://developers.openai.com/codex/guides/agents-md/). A nonempty override takes precedence, so the personal template tells Codex to read the shared file explicitly. Keep the override private by adding `/AGENTS.override.md` to Git’s `info/exclude` before creating it. Start a new session after installation.

## Local verification

Run these commands inside the provider’s skills directory with Python 3.11+, Node.js 22, Git and a POSIX shell.

```sh
python3 -m unittest discover -s tests -p 'test_*_contract.py'
python3 -m unittest discover -s brain-board/tests
python3 -m unittest discover -s orca-coordination/tests
python3 brain-init/scripts/validate_feature_docs.py tests/fixture/hierarchical-brain/.brain/features --check-coverage
```

For changes to Brain behavior, check whether the other provider needs an equivalent change. Run each provider’s own tests. The [Codex scenario guide](.agents/skills/tests/AGENT_TESTING.md) explains how to prepare fixtures and preview model runs without starting a paid session.
