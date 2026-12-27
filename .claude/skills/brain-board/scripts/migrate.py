"""Preview, publish or roll back a reviewed standalone Orca store. Pause writers first."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile

import coordinate as board


def digest(content):
    return sha256(content).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def snapshot(folder):
    """Read only the owned files. Reject unknown content instead of moving it."""
    result = {}
    for item in folder.iterdir():
        require(not item.is_symlink(), f"unsafe path: {item}")
        if item.name == ".lock":
            require(item.is_file(), "invalid lock")
        elif item.name == "items" and item.is_dir():
            for path in item.iterdir():
                require(not path.is_symlink() and path.is_file(), "unexpected item")
                result["items/" + path.name] = path.read_bytes()
        else:
            require(item.name == "board.md" and item.is_file(), "unmanaged board content")
            result[item.name] = item.read_bytes()
    return result


def build(args, legacy):
    links = {}
    for pair in args.link:
        key, _, value = pair.partition("=")
        require(key not in links and value, "use one --link ID=PATH per assignment")
        board.check_link(args.brain, value)
        links[key] = value
    require(len({board.identity(v) for v in links.values()}) == len(links), "duplicate link")
    tasks = legacy / "tasks"
    require(not tasks.is_symlink() and tasks.is_dir(), "missing or unsafe legacy store")
    source, output, tickets = {}, {}, {}
    for path in sorted(tasks.iterdir()):
        require(path.suffix == ".md", "unexpected legacy file")
        key = board.validate_id(path.stem)
        data, history, header = board.read_ticket(path)
        source[path.name] = path.read_bytes()
        data.update(dict.fromkeys(board.EXTRA, ""))
        data["link"] = links.pop(key, "")
        fields = [f"- {k.title()}: {data[k]}".rstrip() for k in board.EXTRA]
        record = header + "\n" + "\n".join(fields) + "\n\n## Activity\n" + history
        output["items/" + path.name] = record.encode()
        tickets[key] = data
    require(not links and tickets, "unknown linked ID or empty store")
    output["board.md"] = board.render_board(tickets, shared=True).encode()
    summary = {key: {k: data[k] for k in ("version", "owner", "revision", "status", "link")}
               for key, data in tickets.items()}
    return source, output, summary


def install(folder, data):
    """Stage on the destination filesystem and publish as one directory."""
    with tempfile.TemporaryDirectory(dir=folder.parent, prefix=".board-stage-") as work:
        stage = Path(work) / "store"
        stage.mkdir(mode=0o700)
        for name, raw in data.items():
            path = stage / name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(raw)
            require(path.read_bytes() == raw, "copy verification failed")
            if name.startswith("items/"):
                board.read_ticket(path, shared=True)
        require(not folder.exists() and not folder.is_symlink(), "destination changed")
        os.rename(stage, folder)


def migrate(args):
    root, project, backup = args.brain, args.project, args.backup
    for path in (root, project, backup):
        require(path.is_absolute() and ".notes" not in path.parts and path == path.resolve(),
                "use resolved absolute paths outside private notes")
    target, legacy = root / "board", project / ".orca"
    marker = legacy / "MIGRATED"
    index = root / "00_index.md"
    require(index.is_file() and not index.is_symlink(), "unsafe or missing Brain index")
    require(legacy.is_dir() and not legacy.is_symlink(), "invalid standalone store")
    require(backup.parent.is_dir() and not backup.is_relative_to(root)
            and not backup.is_relative_to(legacy), "use a separate backup location")
    require(not target.is_symlink() and not marker.is_symlink(), "unsafe migration path")
    source, output, summary = build(args, legacy)
    manifest = {"brain": str(root), "legacy": str(legacy), "backup": str(backup),
                "inputs": {k: digest(v) for k, v in source.items()},
                "outputs": {k: digest(v) for k, v in output.items()}}
    raw = json.dumps(manifest, sort_keys=True).encode()
    token = digest(raw)
    result = {"token": token, "items": summary, "status": "preview"}
    if args.apply:
        require(args.apply == token, "inputs changed since preview")
    if marker.exists():
        require(marker.read_text() == token, "different cutover already started")
    else:
        require(not args.rollback and not target.exists(), "conflicting or missing destination")
    saved = {**source, "manifest.json": raw}
    if backup.exists():
        require(backup.is_dir(), "invalid backup")
        contents = {p.name for p in backup.iterdir()}
        retired = backup / "retired-board"
        if args.rollback and "retired-board" in contents:
            require(not target.exists() and not retired.is_symlink() and snapshot(retired) == output,
                    "retired board conflict")
            contents.remove("retired-board")
        require(contents == set(saved), "backup conflict")
        for name, data in saved.items():
            path = backup / name
            require(not path.is_symlink() and path.is_file() and path.read_bytes() == data,
                    "invalid or modified backup")
    else:
        require(not marker.exists(), "backup missing")
    if args.rollback:
        require(marker.is_file(), "no migration to roll back")
        if target.exists():
            require(snapshot(target) == output, "new work exists; reconcile before rollback")
        if args.apply:
            if target.exists():
                with board.project_lock(target):
                    require(snapshot(target) == output, "board changed")
                    os.rename(target, backup / "retired-board")
            marker.unlink()
            result["status"] = "restored"
    elif target.exists():
        require(snapshot(target) == output, "destination has changed since cutover")
        result["status"] = "current"
    elif args.apply:
        if not backup.exists():
            install(backup, saved)
        if not marker.exists():
            board.atomic_write(marker, token)
        install(target, output)
        require(snapshot(target) == output, "publication verification failed")
        result["status"] = "migrated"
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for name in ("brain", "project", "backup"):
        parser.add_argument("--" + name, required=True, type=Path)
    parser.add_argument("--link", action="append", default=[])
    parser.add_argument("--apply", metavar="PREVIEW_TOKEN")
    parser.add_argument("--rollback", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.apply:
            legacy = args.project / ".orca"
            require(".notes" not in args.project.parts and args.project.is_absolute()
                    and args.project.resolve() == args.project
                    and legacy.is_dir() and not legacy.is_symlink(), "unsafe legacy root")
            with board.project_lock(legacy):
                result = migrate(args)
        else:
            result = migrate(args)
        print(json.dumps(result, indent=2))
    except (ValueError, OSError) as error:
        sys.exit(f"Migration stopped: {error}")


if __name__ == "__main__":
    main()
