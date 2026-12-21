# Recover a ticket or board

Use the same shared root and command prefix as in the skill. Keep existing permission boundaries. If access is denied or the helper is unavailable, report the blocker. Never create a substitute board.

## Stale version, duplicate ID or changed owner

Run `show ID` and check ownership, revision and intervening changes. Use `--history` if needed. If the intended update already landed, skip it. If another owner is active, coordinate before writing. Otherwise apply only the remaining authorized changes using the version just read. Never guess a higher version.

## Interrupted write or stale board

The helper replaces the ticket first and the board second. Each replacement is atomic, but an interruption can leave the board behind. Run `show ID` to check what was saved. If the ticket is current, run the following only with coordination write permission.

```sh
python3 "${CLAUDE_SKILL_DIR}/scripts/coordinate.py" --root "$PROJECT_ROOT" rebuild
```

Verify the board against the ticket. Rebuilding preserves tickets and sends no messages. If the ticket change is missing, reconcile it first. Leave `.orca/.lock` in place. The OS releases the advisory lock when the process exits.

## Failed or uncertain handoff

Check actual delivery in Orca before retrying. A board error alone never justifies resending a handoff. If delivery failed or cannot be established, notify the Lead and record the blocker when authorized. Never claim that the recipient started without evidence.

## Unsafe or unrecognized files

Stop on malformed tickets, symlinked coordination paths or an unmanaged board. Preserve the files, identify the affected path and request authorized recovery from a known good copy. Do not delete or overwrite data to force a retry.
