# Orca coordination

This optional skill gives an Orca team a shared Markdown board. Each assignment has a ticket in `.orca/tasks/`. A local Python helper generates `.orca/board.md` from those tickets. It needs no background service, model calls or Brain installation.

## Installation

1. Install Python 3.10 or newer on macOS or Linux. The helper uses only the standard library.
2. Copy the sibling `brain-board/` and `orca-coordination/` directories into a skills directory available to each participating bot. For Claude Code, `~/.claude/skills/orca-coordination/` makes the skill available across worktrees for that user.
3. Choose one existing project directory on a local filesystem that supports advisory locking and atomic file replacement. All participants need access under the same user account. Separate local disks and synced copies cannot provide a shared lock.
4. Give the team the absolute project path and authorize access to its `.orca/` directory. For example, if your checkouts are `/work/printer/main` and `/work/printer/feature-a`, use `/work/printer`. This keeps the board outside both checkouts.

The first ticket creates the storage directories automatically. You can open `.orca/board.md` in a Markdown viewer. Each row links to the full ticket.

## Tests

From the installed skill directory, run `python3 -m unittest discover -s tests -v`. The tests use disposable directories and do not require a running Orca team.
