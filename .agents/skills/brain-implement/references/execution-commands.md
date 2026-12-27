# Execution evidence

Use the active skill directory and resolved Brain. Set `FEATURE` to the stub or numbered name. Preview only the needed operation.

- For a missing record, run `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" doc new --brain "$BRAIN_ROOT" --feature "$FEATURE" --kind execution`. Fill the actual review base and evidence after creation.
- To append a verified checkpoint, set `EVENT` to a slug and `DETAIL` to one line of facts including revision and result. Run `sh "${CLAUDE_SKILL_DIR}/../brain-init/scripts/brain-tool" record --brain "$BRAIN_ROOT" --feature "$FEATURE" --event "$EVENT" --detail "$DETAIL"`.

After checking scope, rerun authorized writes with `--apply --authorized-root "$BRAIN_ROOT"`. Use the actual path. Preserve earlier checkpoints. On contention re-read before retrying. For failures see `../brain-init/references/deterministic-tooling.md`.
