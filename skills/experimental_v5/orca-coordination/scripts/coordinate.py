"""Local Markdown tickets and a derived board. No network or agent calls."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import html
import os
from pathlib import Path
import re
import sys
import tempfile

MARKER = "<!-- orca-coordination v1: generated from tasks/*.md -->"
FIELDS = ("title", "owner", "stage", "status", "next", "blocker", "branch",
          "worktree", "revision", "references")
CHOICES = {
    "owner": ("lead", "architect", "developer", "tester", "reviewer"),
    "stage": ("intake", "design", "development", "verification", "review", "pr", "complete"),
    "status": ("ready", "active", "blocked", "done"),
}
HEADER = ("version", "updated", *FIELDS)


def validate_id(key):
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,95}", key):
        raise ValueError("use a lowercase ticket ID with letters, digits, hyphens or underscores")
    return key


def single_line(value):
    if not value.strip() or len(value.splitlines()) != 1 or any(ord(c) < 32 for c in value):
        raise ValueError("fields must be nonempty single lines")
    return value.strip()


def validate(data):
    for name, choices in CHOICES.items():
        if data[name] not in choices:
            raise ValueError(f"invalid {name}: {data[name]}")
    if not data["title"] or not data["next"]:
        raise ValueError("title and next action are required")
    if (data["status"] == "blocked") != bool(data["blocker"]):
        raise ValueError("provide a blocker only for blocked work")
    if (data["stage"] == "complete") != (data["status"] == "done"):
        raise ValueError("completed work must have status done")


def read_ticket(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing or unsafe ticket: {path}")
    head, separator, history = path.read_text(encoding="utf-8").partition("\n\n## Activity\n")
    lines = head.splitlines()
    if (not separator or not history.strip() or len(lines) != len(HEADER) + 2
            or lines[:2] != [f"# {path.stem}", ""]):
        raise ValueError(f"unrecognized ticket: {path}")
    data = {}
    for name, line in zip(HEADER, lines[2:]):
        prefix = f"- {name.title()}:"
        if not line.startswith(prefix):
            raise ValueError(f"invalid {name} in {path}")
        data[name] = line[len(prefix):].strip()
    if not re.fullmatch("[1-9][0-9]*", data["version"]):
        raise ValueError(f"invalid version in {path}")
    validate(data)
    return data, history, head


def render_ticket(key, data, history, note):
    lines = [f"# {key}", ""]
    for name in HEADER:
        lines.append(f"- {name.title()}: {data[name]}".rstrip())
    entry = (f"- {data['updated']} · v{data['version']} · {data['owner']} · "
             f"{data['stage']} · {data['status']}")
    if note:
        entry += f" — {note}"
    if data["blocker"]:
        entry += f" (blocked by {data['blocker']})"
    return "\n".join(lines) + "\n\n## Activity\n" + history + entry + "\n"


def render_board(tickets):
    lines = [MARKER, "# Engineering board", "",
             "| Ticket | Title | Stage | Owner | Status | Next action | Blocker | Version |",
             "|---|---|---|---|---|---|---|---|"]

    def order(key):
        data = tickets[key]
        return data["status"] == "done", CHOICES["stage"].index(data["stage"]), key

    for key in sorted(tickets, key=order):
        row = [f"[{key}](tasks/{key}.md)"]
        for field in ("title", "stage", "owner", "status", "next", "blocker", "version"):
            row.append(html.escape(tickets[key][field], quote=False).replace("|", "&#124;"))
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines) + "\n"


@contextmanager
def project_lock(folder):
    # Never lock board.md itself. Replacing it would change the locked inode.
    fd = os.open(folder / ".lock", os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "r+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def atomic_write(path, content):
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         delete=False) as stream:
            tmp = Path(stream.name)
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def change(args, path):
    if args.command == "create":
        if path.exists() or path.is_symlink():
            raise ValueError(f"ticket already exists: {args.id}")
        data = dict.fromkeys(FIELDS, "")
        data.update(version="0", status="ready")
        history = ""
    else:
        data, history, _ = read_ticket(path)
        if args.version != int(data["version"]):
            raise ValueError(f"stale version, read {args.id} again before updating")
    updates = {k: v for k, v in vars(args).items() if k in FIELDS and v is not None}
    if not args.note and all(data[k] == v for k, v in updates.items()):
        raise ValueError("supply a changed field or an activity note")
    data.update(updates)
    if data["status"] != "blocked" and "blocker" not in updates:
        data["blocker"] = ""
    if data["status"] == "done":
        if not args.note or not args.next:
            raise ValueError("completion requires an evidence note and explicit next action")
        data["stage"] = "complete"
    validate(data)
    data["version"] = str(int(data["version"]) + 1)
    data["updated"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return data, render_ticket(args.id, data, history, args.note)


def run(args):
    if not args.root.is_absolute() or not args.root.is_dir():
        raise ValueError("--root must be an existing absolute project directory")
    folder = args.root.resolve() / ".orca"
    tasks, board = folder / "tasks", folder / "board.md"
    if folder.is_symlink() or tasks.is_symlink():
        raise ValueError("refusing symlinked coordination directories")
    if args.command == "show":
        path = tasks / f"{args.id}.md"
        _, history, head = read_ticket(path)
        print(head)
        if args.history:
            print("\n## Activity\n" + history, end="")
        else:
            print("\n## Latest activity")
            print("\n".join(history.splitlines()[-3:]))
        return
    if args.command == "create":
        folder.mkdir(mode=0o700, exist_ok=True)
    with project_lock(folder):
        if board.is_symlink():
            raise ValueError("refusing symlinked board")
        if board.exists():
            with board.open(encoding="utf-8") as stream:
                if stream.readline().rstrip() != MARKER:
                    raise ValueError("refusing to overwrite an unmanaged board")
        if args.command == "create":
            tasks.mkdir(mode=0o700, exist_ok=True)
        tickets = {}
        if args.command != "rebuild":
            path = tasks / f"{args.id}.md"
            tickets[args.id], content = change(args, path)
        for ticket in tasks.iterdir():
            if ticket.suffix == ".md" and ticket.stem not in tickets:
                tickets[validate_id(ticket.stem)] = read_ticket(ticket)[0]
        if args.command != "rebuild":
            atomic_write(path, content)
            print(f"Saved {args.id} v{tickets[args.id]['version']}", flush=True)
        try:
            atomic_write(board, render_board(tickets))
        except OSError as error:
            raise OSError(f"board write failed ({error}), check the ticket and run rebuild") from error
        print(f"Updated {board}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--root", required=True, type=Path)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("rebuild")
    for command in ("show", "create", "update"):
        sub = commands.add_parser(command, allow_abbrev=False)
        sub.add_argument("id", type=validate_id)
        if command == "show":
            sub.add_argument("--history", action="store_true")
            continue
        if command == "update":
            sub.add_argument("--version", required=True, type=int)
        for name in FIELDS:
            required = command == "create" and name in ("title", "owner", "stage", "next")
            sub.add_argument("--" + name, choices=CHOICES.get(name), type=single_line,
                             required=required)
        sub.add_argument("--note", type=single_line)
    try:
        run(parser.parse_args())
    except (OSError, ValueError) as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
