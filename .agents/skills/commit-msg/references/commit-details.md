# Git edge cases

- **First commit.** With no prior commits, `git diff --cached` shows the staged files. Skip the missing history and use a concise imperative subject.
- **Detached HEAD.** An empty branch name is valid. Use recent messages for style and avoid inferring a ticket number.
- **Partial staging.** If the index contains a retry fix but the working copy also changes logging, describe only the fix. Do not pass paths or `-a` to Git when committing.
- **Approval.** If the user stages the logging change after seeing the draft, show a revised message and ask for fresh confirmation. If the index is now empty or unreadable, stop.
- **Rejected commit.** Report the hook or Git error. Check the index again before retrying and obtain approval for any changes.
