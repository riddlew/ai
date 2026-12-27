"""Preview exact edits to Brain knowledge and back up an approved batch before writing."""
import argparse
from collections import defaultdict
from difflib import unified_diff
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
import sys
import tempfile

INDEX = "00_index.md"
ROOTS = {INDEX, "01_about.md", "02_features.md", "02_architecture.md",
         "03_architecture.md", "04_data_model.md", "05_settings.md",
         "06_ux_interface.md", "07_integrations.md", "08_error_logging.md"}
HEADERS = ("Last synced:", "Last scanned:", "Initialized at:", "Main branch:",
           "Git:", "Unresolved:")


def digest(data):
    return None if data is None else sha256(data).hexdigest()


def read(brain, name):
    path = Path(name)
    if (path.is_absolute() or path.as_posix() != name or "\\" in name
            or any(part.startswith(".") for part in path.parts)
            or not (name in ROOTS or (path.parts[:1] == ("knowledge",) and path.suffix == ".md"))):
        raise ValueError(f"outside managed knowledge: {name}")
    target = brain
    for part in path.parts:
        target /= part
        if target.is_symlink():
            raise ValueError(f"unsafe link: {name}")
    if not target.exists() and name not in ROOTS:
        return None
    if not target.is_file() or target.stat().st_nlink != 1:
        raise ValueError(f"missing or unsafe file: {name}")
    return target.read_bytes()


def headers(data):
    return [line for line in data.decode().splitlines() if line.lstrip().startswith(HEADERS)]


def plan(brain, edits):
    if not isinstance(edits, list):
        raise ValueError("expected an array of edits")
    groups = defaultdict(list)
    for edit in edits:
        if (not isinstance(edit, dict) or set(edit) != {"path", "before", "after", "reason"}
                or not all(isinstance(edit[k], str) for k in ("path", "after", "reason"))
                or not edit["reason"].strip()):
            raise ValueError("each edit needs a path, before, after and reason")
        groups[edit["path"]].append(edit)

    changes = {}
    for name, group in groups.items():
        old = read(brain, name)
        if old is None:
            if len(group) != 1 or group[0]["before"] is not None:
                raise ValueError(f"expected one new topic: {name}")
            new = group[0]["after"].encode()
        else:
            source = old.decode()
            spans = []
            for edit in group:
                snippet = edit["before"]
                if (not isinstance(snippet, str) or not snippet or snippet not in source
                        or source.find(snippet) != source.rfind(snippet)):
                    raise ValueError(f"missing or ambiguous passage: {name}")
                start = source.index(snippet)
                spans.append((start, start + len(snippet), edit["after"]))
            end = len(source)
            for start, stop, replacement in sorted(spans, reverse=True):
                if stop > end:
                    raise ValueError(f"overlapping edits: {name}")
                source = source[:start] + replacement + source[stop:]
                end = start
            new = source.encode()
        if name == INDEX and headers(old) != headers(new):
            raise ValueError("index metadata must remain unchanged")
        if not new.strip():
            raise ValueError(f"cannot empty a file: {name}")
        if new != old:
            changes[name] = (old, new)
    return changes


def save_backup(backup, manifest, changes):
    backup.mkdir(mode=0o700)
    for name, (old, _) in changes.items():
        if old is None:
            continue
        copy = backup / name
        copy.parent.mkdir(parents=True, exist_ok=True)
        with copy.open("xb") as stream:
            stream.write(old)
    record = backup / "manifest.json"
    record.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf8")
    if json.loads(record.read_bytes()) != manifest:
        raise ValueError("backup manifest mismatch")
    for name, entry in manifest["files"].items():
        if entry["before"] is not None and digest((backup / name).read_bytes()) != entry["before"]:
            raise ValueError(f"backup verification failed: {name}")


def apply(brain, backup, manifest, changes):
    lock = brain / ".brain-write-lock"
    lock.mkdir()
    try:
        if digest(read(brain, INDEX)) != manifest["index"]:
            raise ValueError("index changed")
        for name, (old, _) in changes.items():
            if read(brain, name) != old:
                raise ValueError(f"changed since preview: {name}")
        save_backup(backup, manifest, changes)
        for name, (old, new) in changes.items():
            target = brain / name
            if read(brain, name) != old:
                raise ValueError(f"concurrent edit: {name}")
            target.parent.mkdir(parents=True, exist_ok=True)
            stream = tempfile.NamedTemporaryFile(dir=target.parent, delete=False)
            temp = Path(stream.name)
            try:
                with stream:
                    stream.write(new)
                if old is None:
                    os.link(temp, target)
                else:
                    temp.chmod(stat.S_IMODE(target.stat().st_mode))
                    if read(brain, name) != old:
                        raise ValueError(f"concurrent edit: {name}")
                    os.replace(temp, target)
            finally:
                temp.unlink(missing_ok=True)
            if read(brain, name) != new:
                raise ValueError(f"write verification failed: {name}")
            print("Updated", name)
    finally:
        lock.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("--brain", "--repo", "--backup"):
        parser.add_argument(flag, type=Path, required=True)
    parser.add_argument("--apply", metavar="PREVIEW_TOKEN")
    args = parser.parse_args()
    brain, repo, backup = args.brain, args.repo, args.backup
    if any(".notes" in path.parts for path in (brain, repo, backup)):
        raise ValueError("private notes are excluded")
    for root in (brain, repo, backup.parent):
        if not root.is_absolute() or root.resolve(strict=True) != root or not root.is_dir():
            raise ValueError(f"expected an absolute physical directory: {root}")
    if (backup.is_symlink() or backup.exists() or backup.name == ".."
            or any(backup.is_relative_to(root) for root in (brain, repo))):
        raise ValueError("choose a new backup directory outside the Brain and repository")
    index = read(brain, INDEX)
    if not any(line.lstrip().startswith("Main branch:") for line in headers(index)):
        raise ValueError("confirm the main branch in the Brain index before pruning")
    edits = json.load(sys.stdin)
    changes = plan(brain, edits)
    if not changes:
        print("No changes.")
        return
    manifest = {"brain": str(brain), "repo": str(repo), "backup": str(backup),
                "index": digest(index), "files": {
                    name: {"before": digest(old), "after": digest(new)}
                    for name, (old, new) in changes.items()}}
    token = digest(json.dumps([manifest, edits], sort_keys=True).encode())
    if args.apply is not None:
        if args.apply != token:
            raise ValueError("preview mismatch, review again")
        apply(brain, backup, manifest, changes)
        print("Verified backup:", backup)
        return

    savings = 0
    for name, (old, new) in changes.items():
        old = old or b""
        savings += len(old) - len(new)
        print(name, len(old), "to", len(new), "bytes")
        for edit in edits:
            if edit["path"] == name:
                print(edit["reason"])
        for line in unified_diff(old.decode().splitlines(True), new.decode().splitlines(True),
                                 name if old else "/dev/null", name):
            print(line, end="" if line.endswith("\n") else "\n\\ No newline at end of file\n")
    print(f"Net savings: {savings} bytes, estimated {savings / 4:.0f} tokens (4 bytes/token)")
    print("Backup:", backup)
    print("Preview token:", token)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"ERROR: {error}")
