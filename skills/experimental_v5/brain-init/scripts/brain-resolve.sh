#!/bin/sh
# Read-only, runtime-independent resolution of the project Brain.
set -eu
die() { printf 'ERROR %s\n' "$*" >&2; exit 1; }
repo=. explicit= saved= layout=
while [ "$#" -gt 0 ]; do
  key=$1; shift
  [ "$#" -gt 0 ] && [ -n "$1" ] || die "missing value for $key"
  case "$key" in
    --repo) repo=$1;;
    --brain) explicit=$1;;
    --saved) saved=$1;;
    --layout) layout=$1;;
    *) die "unknown option: $key";;
  esac
  shift
done
case "$layout" in ''|shared|local) :;; *) die 'layout must be shared or local';; esac
physical() { (CDPATH= cd -- "$1" && pwd -P); }
repo=$(git -C "$repo" rev-parse --show-toplevel) || die 'not a Git checkout'
repo=$(physical "$repo")
common=$(git -C "$repo" rev-parse --path-format=absolute --git-common-dir) || die 'Git common directory unavailable'
common=$(physical "$common")
worktrees=$(git -C "$repo" worktree list --porcelain) || die 'cannot list worktrees'
primary=$(printf '%s\n' "$worktrees" | sed -n '1s/^worktree //p')
[ -n "$primary" ] && [ -d "$primary" ] || die 'primary checkout unavailable; specify a valid checkout'
primary=$(physical "$primary")
[ "$(git -C "$primary" rev-parse --path-format=absolute --git-common-dir)" = "$common" ] || die "primary checkout belongs to a different repository"
[ "$(git -C "$primary" rev-parse --is-bare-repository)" = false ] || die 'bare primary repository requires a non-bare primary checkout'
workspace=$(dirname "$primary")
shared=$workspace/.brain
chosen=
configured=
accept() {
  candidate=$1
  [ -f "$candidate/00_index.md" ] || return 0
  candidate=$(physical "$candidate")
  if [ -n "$chosen" ] && [ "$chosen" != "$candidate" ]; then
    die "conflicting Brain directories: $chosen and $candidate; explicitly select or migrate one"
  fi
  chosen=$candidate
}
setting() {
  value=$1
  case "$value" in /*) :;; *) die "saved Brain path must be absolute: $value";; esac
  [ -f "$value/00_index.md" ] || die "invalid saved Brain path: $value"
  value=$(physical "$value")
  [ -z "$configured" ] || [ "$configured" = "$value" ] || die 'conflicting saved Project brain paths'
  configured=$value
}
read_policy() {
  [ -f "$1" ] || return 0
  count=$(grep -c '^Project brain:' "$1" || :)
  [ "$count" -le 1 ] || die "multiple Project brain paths in $1"
  if [ "$count" -eq 1 ]; then
    value=$(sed -n 's/^Project brain:[[:blank:]]*//p' "$1")
    setting "$value"
  fi
}
if [ -n "$explicit" ]; then
  if [ ! -f "$explicit/00_index.md" ] && [ -f "$explicit/.brain/00_index.md" ]; then explicit=$explicit/.brain; fi
  [ -f "$explicit/00_index.md" ] || die "invalid explicit Brain: $explicit"
  chosen=$(physical "$explicit")
else
  [ -z "$saved" ] || setting "$saved"
  read_policy "$repo/CLAUDE.local.md"
  [ "$repo" = "$primary" ] || read_policy "$primary/CLAUDE.local.md"
  # Only infer a parent Brain for a proven sibling layout, or an explicit
  # shared-layout request. Never adopt an arbitrary ancestor's Brain.
  sibling=$(printf '%s\n' "$worktrees" | while IFS= read -r line; do
    case "$line" in
      'worktree '*)
        checkout=$(printf '%s\n' "$line" | cut -c 10-)
        if [ "$checkout" != "$primary" ] && [ "$(dirname "$checkout")" = "$workspace" ]; then
          printf 'yes\n'; break
        fi;;
    esac
  done)
  if [ -n "$configured" ]; then accept "$configured"; fi
  if [ "$sibling" = yes ] || [ "$layout" = shared ]; then accept "$shared"; fi
  accept "$repo/.brain"
  accept "$primary/.brain"
  if [ -z "$chosen" ]; then
    case "$layout" in
      shared) chosen=$shared;;
      local) chosen=$primary/.brain;;
      *) printf 'NO_BRAIN\n'; exit 2;;
    esac
  fi
fi
printf 'BRAIN_ROOT=%s\nREPO_ROOT=%s\nPRIMARY_ROOT=%s\nGIT_COMMON_DIR=%s\n' "$chosen" "$repo" "$primary" "$common"
