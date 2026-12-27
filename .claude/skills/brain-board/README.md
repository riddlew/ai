# Shared Brain board

Install `brain-board/` next to `brain-init/` and optionally `orca-coordination/`. Requires Python 3.10 or newer with its standard library on macOS or Linux. One filesystem must support advisory locks and atomic replacement. Use the same account and resolved Brain across worktrees. Separate clones or synchronized replicas cannot provide a shared lock.

No daemon, API key, database or additional model call is needed. Each assignment lives in `board/items/` under the shared Brain. The open overview is generated after each write. A tracked Brain may expose local details in Git. Choose shared fields accordingly.

From this directory run `python3 -m unittest discover -s tests -v`. The tests use disposable directories and the sibling Orca adapter.
