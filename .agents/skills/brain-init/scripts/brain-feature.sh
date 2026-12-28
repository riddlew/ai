# Shared POSIX feature naming helper. Source this file.
feature_error() { printf 'ERROR %s\n' "$*" >&2; exit 1; }
feature_stub() {
  case "$1" in [0-9][0-9][0-9]-*) printf '%s\n' "${1#???-}";; *) printf '%s\n' "$1";; esac
}
feature_names() (
  root=$1; seen=' '
  [ ! -L "$root" ] || feature_error "invalid feature root: $root"
  [ -e "$root" ] || exit 0
  [ -d "$root" ] || feature_error "invalid feature root: $root"
  for child in "$root"/* "$root"/.[!.]* "$root"/..?*; do
    [ ! -L "$child" ] || feature_error "unsafe feature symlink: $child"
    [ -d "$child" ] || continue
    name=${child##*/}
    case "$name" in [0-9][0-9][0-9]-*) :;; *) feature_error "expected NNN-<stub> feature directory: $child";; esac
    digits=${name%%-*}; rest=${name#???-}
    case "$rest" in ''|*[!a-z0-9-]*|-*|*-|*--) feature_error "expected NNN-<stub> feature directory: $child";; esac
    [ "$digits" != 000 ] || feature_error "expected NNN-<stub> feature directory: $child"
    case "$seen" in *" $digits "*) feature_error "duplicate feature number: $digits";; esac
    seen="$seen$digits "
    printf '%s\n' "$name"
  done
)
resolve_feature() (
  root=$1; value=$2; mode=${3:-existing}
  case "$value" in ''|*[!a-z0-9-]*|-*|*-|*--) feature_error "invalid feature identifier: $value";; esac
  names=$(feature_names "$root") || exit 1
  max=0; match=; count=0
  for name in $names; do
    number=$(printf '%s' "${name%%-*}" | awk '{print $0+0}')
    [ "$number" -le "$max" ] || max=$number
    case "$value" in
      [0-9][0-9][0-9]-*) [ "$name" = "$value" ] || continue;;
      *) [ "${name#???-}" = "$value" ] || continue;;
    esac
    match=$name; count=$((count+1))
  done
  [ "$count" -le 1 ] || feature_error "ambiguous feature stub: $value; use the full numbered name"
  if [ "$count" = 1 ]; then printf '%s\n' "$match"; exit 0; fi
  case "$value" in [0-9][0-9][0-9]-*) feature_error "unknown numbered feature: $value";; esac
  case "$mode" in
    create) [ "$max" -lt 999 ] || feature_error 'exhausted feature numbers (001-999)'
      printf '%03d-%s\n' "$((max+1))" "$value";;
    allow-missing) printf '%s\n' "$value";;
    *) feature_error "unknown feature: $value";;
  esac
)
