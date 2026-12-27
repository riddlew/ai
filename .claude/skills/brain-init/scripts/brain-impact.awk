# The first input is a brain-tool git inventory. Remaining inputs are Markdown.
# Index exact paths and ambiguous basenames once, then stream each document once.
function remember(path,    name, oct, value) {
    if (path ~ /^"/) {
        path = substr(path, 2, length(path)-2)
        # Git quotes non-ASCII bytes as octal even for ordinary UTF-8 names.
        while (match(path, /\\[0-3][0-7][0-7]/)) {
            oct = substr(path, RSTART+1, 3)
            value = substr(oct,1,1)*64 + substr(oct,2,1)*8 + substr(oct,3,1)
            path = substr(path,1,RSTART-1) sprintf("%c",value) substr(path,RSTART+4)
        }
        if (index(path, "\\")) {
            print "MANUAL\t" path
            return
        }
    }
    if (!length(path) || path in changed) return
    changed[path] = 1
    name = path
    sub(/^.*\//, "", name)
    sibling[path] = first[name]
    first[name] = path
}
function emit(path,    key) {
    key = FILENAME SUBSEP path
    if (!(key in seen)) {
        print "RECHECK\t" substr(FILENAME,3) "\t" path
        seen[key] = 1
    }
}
function candidate(word,    path) {
    sub(/^\.\//, "", word)
    sub(/[.,;]$/, "", word)
    sub(/:[0-9]+$/, "", word)
    if (word in first) {
        for (path=first[word]; length(path); path=sibling[path]) emit(path)
    } else if (word in changed) emit(word)
}
NR == FNR {
    if (/^(COMMITTED|STAGED|UNSTAGED) /) {
        n = split($0, fields, "\t")
        for (i=2; i<=n; i++) remember(fields[i])
    } else if (/^STATUS \?\? /) remember(substr($0,11))
    next
}
{
    # Preserve spaces in inline code and Markdown link destinations.
    n = split($0, parts, /[`()]/)
    for (i=1; i<=n; i++) {
        if (parts[i] ~ / /) candidate(parts[i])
        m = split(parts[i], words, /[[:space:]<>"',;#=|{}\[\]]+/)
        for (j=1; j<=m; j++) candidate(words[j])
    }
}
