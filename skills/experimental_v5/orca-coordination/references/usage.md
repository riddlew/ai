# Operating the shared board

## Setup

Copy the entire `orca-coordination` directory into the skills directory available to each participating agent. For Claude Code, use `~/.claude/skills/orca-coordination/` for user-wide access or the corresponding project skills directory in each checkout. Use Python 3.10+ on macOS or Linux. The script needs only the standard library. It does not require Git, a background service, or a Brain installation.

Choose one existing directory on a local filesystem shared by the bots under the same user account. Use the absolute project parent, for example `/work/printer` containing `main/`, `feature-a/` and optionally `.brain/`. Grant access to `/work/printer/.orca/` for coordination only. Use an authorized project root outside the checkouts to avoid committing operational state. The script does not modify Git ignores, source files or Brain artifacts. Separate computers with different local disks cannot share this board. Avoid sync folders and filesystems without reliable local advisory locking and atomic rename.

The first authorized `create` initializes the directory. There is no separate setup command. All bots must use the same root and script. The examples assume the user has authorized ticket maintenance. Substitute the actual installed path and root.

```sh
PROJECT_ROOT=/work/printer
TOOL="$HOME/.claude/skills/orca-coordination/scripts/coordinate.py"
python3 "$TOOL" --root "$PROJECT_ROOT" create 042-retry \
  --title "Reconnect without duplicate print jobs" \
  --stage development --owner developer --next "Implement the agreed retry behavior" \
  --branch feature-a --worktree /work/printer/feature-a \
  --references ".brain/features/042-retry/01-brief/brief.md"
```

## Read and update

Read `board.md` directly for the overview. It links to individual Markdown tickets. The default ticket view shows its header and three latest activity entries. Add `--history` to recover older feedback. Reading a ticket never creates state.

```sh
cat "$PROJECT_ROOT/.orca/board.md"
python3 "$TOOL" --root "$PROJECT_ROOT" show 042-retry
python3 "$TOOL" --root "$PROJECT_ROOT" update 042-retry --version 1 \
  --status active --note "Checked the brief and existing retry tests"
python3 "$TOOL" --root "$PROJECT_ROOT" update 042-retry --version 2 \
  --stage verification --owner tester --status ready --revision a81bc42 \
  --note "Retry tests passed. No local edits. See execution.md for commands." \
  --next "Verify behavior when an acknowledgement is lost"
```

After that last command, transfer the assignment through Orca. On receipt, verify the current ticket, actual workspace and revision before starting. The helper never assumes a workflow sequence. Skip unnecessary stages and return corrections directly to the responsible owner.

| Argument | Meaning |
|---|---|
| ID | 1–96 lowercase letters, numbers, underscores or hyphens. Start with a letter or number. |
| `--title`, `--next` | Short objective and specific next action. Required on creation. |
| `--owner` | Required on creation. Use `lead`, `architect`, `developer`, `tester` or `reviewer`. The Test Engineer uses `tester`. |
| `--stage` | Required on creation. Use `intake`, `design`, `development`, `verification`, `review`, `pr` or `complete`. |
| `--status` | `ready` by default, then `active`, `blocked` or `done` as appropriate. |
| `--version` | Required on every update. Use the version you actually read. |
| `--branch`, `--worktree`, `--revision` | Git context. Mention relevant unstaged, staged or untracked work in the note. |
| `--references` | Paths or links to governing documents, evidence or findings. Use the current set when replacing this field. |
| `--note` | One short line appended to the activity history. Include the outcome, evidence, relevant decisions and outstanding issues. |
| `--blocker` | Required while blocked. Moving to a different status clears the current blocker and preserves its history. |

Use single-line values. Omitted fields retain their current values except for blocker clearing and completion. Use plain text, never credentials or sensitive logs. Ownership is a coordination convention, not an access control mechanism. The script cannot verify real-world approvals or test claims.

## Blockers and completion

These are independent examples. Substitute the actual ticket version, evidence and outcome. When a material finding needs correction, include the finding reference and reproduction details or link, and set the next action to the specific fix or verification needed.

```sh
python3 "$TOOL" --root "$PROJECT_ROOT" update 042-retry --version 4 \
  --status blocked --blocker "Printer unavailable" --next "Reserve the lab printer"
python3 "$TOOL" --root "$PROJECT_ROOT" update 042-retry --version 5 \
  --status active --note "Lab printer available" --next "Run recovery test"
python3 "$TOOL" --root "$PROJECT_ROOT" update 042-retry --version 9 \
  --status done --next "None" --note "Recovery passed. Review and user acceptance recorded on item 42."
```

Completion sets the stage to `complete`. To reopen authorized work, supply the new stage, status, owner and next action together. Completed tickets remain visible at the end of the board.

## Recovery

All writers use the same advisory lock. Leave `.orca/.lock` in place even when idle. The OS releases the lock on process exit. Each successful mutation regenerates `.orca/board.md` from the tickets. The two file replacements are individually atomic. An interruption between them can leave the board behind.

- For a stale version, read the current ticket, reconcile ownership and incorporate intervening changes. Never blindly retry with an incremented version.
- If a write fails, check whether the ticket was saved before repeating anything. If the ticket is current, run the authorized repair below. It does not change tickets or dispatch agents.
- If a ticket is malformed, a path is symlinked or the board is unmanaged, stop and report it. Preserve the files and recover from a known good copy with authorization.

```sh
python3 "$TOOL" --root "$PROJECT_ROOT" rebuild
```

Run the regression tests from the skill directory with `python3 -m unittest discover -s tests -v`. They use disposable directories.
