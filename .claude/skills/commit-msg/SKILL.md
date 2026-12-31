---
name: commit-msg
description: Generate a git commit message for staged changes with a ~50-char subject and ~72-char wrapped bulleted body, then ask before committing.
argument-hint: "[optional extra instructions]"
model: haiku
allowed-tools:
  - Bash(git diff *)
  - Bash(git branch *)
  - Bash(git log *)
  - Bash(git commit *)
---

## Repository Context
- **Branch:** !`git branch --show-current`
- **Recent Commits:**
!`git log -n 3 --pretty=format:"---%n%B"`

## Staged Diff
!`git diff --cached`

## Extra Instructions
These instructions take priority over all other instructions: $ARGUMENTS

## Task
1. If this is not a git repo, tell the user this is not a git repo and stop.
2. If the Staged Diff above is empty, tell the user there are no staged changes and stop.
3. Generate a git commit message matching the repository's commit style:
   - **Subject line:** Ideally around 50 characters (soft target—do not force awkward phrasing or truncate).
   - **Separator:** One blank line.
   - **Body:** Concise bullet points explaining what changed and why, with lines wrapped around 72 characters. Always end the body with:
     ```

     [AI-ASSISTED]
     AI Tool: Claude Code
     ```
   - Incorporate any Extra Instructions provided above.
4. Display the raw commit message clearly to the user, then ask if they would like you to run `git commit` with that message (or edit it first). Do not run `git commit` until they confirm.
