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
BOARD_MARKER = "<!-- brain-board v1: generated from items/*.md -->"
EXTRA = ("link", "worker", "local", "checkpoint", "findings", "evidence")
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
        if name == "owner" and "link" in data:
            single_line(data[name])
            continue
        if data[name] not in choices:
            raise ValueError(f"invalid {name}: {data[name]}")
    if not data["title"] or not data["next"]:
        raise ValueError("title and next action are required")
    if (data["status"] == "blocked") != bool(data["blocker"]):
        raise ValueError("provide a blocker only for blocked work")
    if (data["stage"] == "complete") != (data["status"] == "done"):
        raise ValueError("completed work must have status done")


def read_ticket(path, shared=False):
    header = HEADER + EXTRA if shared else HEADER
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing or unsafe ticket: {path}")
    head, separator, history = path.read_text(encoding="utf-8").partition("\n\n## Activity\n")
    lines = head.splitlines()
    if (not separator or not history.strip() or len(lines) != len(header) + 2
            or lines[:2] != [f"# {path.stem}", ""]):
        raise ValueError(f"unrecognized ticket: {path}")
    data = {}
    for name, line in zip(header, lines[2:]):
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
    for name in (HEADER + EXTRA if "link" in data else HEADER):
        lines.append(f"- {name.title()}: {data[name]}".rstrip())
    entry = (f"- {data['updated']} · v{data['version']} · {data['owner']} · "
             f"{data['stage']} · {data['status']}")
    if note:
        entry += f" — {note}"
    if data["blocker"]:
        entry += f" (blocked by {data['blocker']})"
    return "\n".join(lines) + "\n\n## Activity\n" + history + entry + "\n"


def render_board(tickets, shared=False):
    columns = ["Ticket"]
    if shared:
        columns.extend(["Feature", "Task"])
    columns.extend(["Title", "Stage", "Owner", "Status", "Next action", "Blocker", "Version"])
    lines = [BOARD_MARKER if shared else MARKER, "# Engineering board", "",
             "| " + " | ".join(columns) + " |", "|---" * len(columns) + "|"]

    def order(key):
        data = tickets[key]
        return data["status"] == "done", CHOICES["stage"].index(data["stage"]), key

    for key in sorted(tickets, key=order):
        if shared and tickets[key]["status"] == "done":
            continue
        folder = "items" if shared else "tasks"
        row = [f"[{key}]({folder}/{key}.md)"]
        if shared:
            link = tickets[key]["link"]
            feature, task = identity(link) if link else ("—", None)
            if feature.startswith("planning/"):
                feature, task = "—", f"{feature}/{task}"
            row.extend([feature, task or "—"])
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


def change(args, path, shared):
    fields = FIELDS + EXTRA if shared else FIELDS
    if args.command == "create":
        if path.exists() or path.is_symlink():
            raise ValueError(f"ticket already exists: {args.id}")
        data = dict.fromkeys(fields, "")
        data.update(version="0", status="ready")
        history = ""
    else:
        data, history, _ = read_ticket(path, shared)
        if args.version != int(data["version"]):
            raise ValueError(f"stale version, read {args.id} again before updating")
    updates = {k: v for k, v in vars(args).items() if k in fields and v is not None}
    if not args.note and all(data[k] == v for k, v in updates.items()):
        raise ValueError("supply a changed field or an activity note")
    if shared and updates.get("owner", data["owner"]) != data["owner"]:
        data["worker"] = ""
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


def identity(link):
    """Match stable feature/task or effort/ticket numbers, independent of title."""
    m = re.fullmatch(r"features/((?!000)\d{3}-[a-z0-9-]+)(?:/05-tasks/(TASK-\d{3})-[a-z0-9-]+\.md)?", link)
    if m:
        return m.groups()
    m = re.fullmatch(r"planning/([a-z0-9-]+)/(\d{3})-[a-z0-9-]+\.md", link)
    if m:
        return ("planning/" + m[1], m[2])
    raise ValueError("invalid link: use a numbered feature, task or planning ticket")


def check_link(root, link):
    if not link:
        return
    scope, number = identity(link)
    path = root
    for part in link.split("/"):
        path /= part
        if path.is_symlink():
            raise ValueError("unsafe work link")
    if scope.startswith("planning/"):
        valid = path.is_file()
    else:
        features = root / "features"
        valid = len([d for d in features.glob(scope[:4] + "*") if d.is_dir()]) == 1
        if number:
            valid = valid and path.is_file() and bool(re.search(
                rf"(?m)^id: {number}$", path.read_text(encoding="utf-8").split("\n---", 1)[0]))
        else:
            valid = valid and path.is_dir()
    if number and valid:
        valid = len(list(path.parent.glob(number + "-*.md"))) == 1
    if not valid:
        raise ValueError(f"unresolved or ambiguous work link: {link}")


def inventory(tasks, shared):
    tickets = {}
    if tasks.exists():
        for ticket in tasks.iterdir():
            if ticket.suffix == ".md":
                tickets[validate_id(ticket.stem)] = read_ticket(ticket, shared)[0]
    return tickets


def mutate(args, root, tasks, board, shared, preview):
    if board.is_symlink():
        raise ValueError("refusing symlinked board")
    if board.exists():
        with board.open(encoding="utf-8") as stream:
            if stream.readline().rstrip() != (BOARD_MARKER if shared else MARKER):
                raise ValueError("refusing to overwrite an unmanaged board")
    if not tasks.is_dir() and args.command != "create":
        raise ValueError("missing work store")
    tickets = inventory(tasks, shared)
    if args.command != "rebuild":
        path = tasks / f"{args.id}.md"
        if shared and args.command == "update" and args.link and args.id in tickets:
            previous = tickets[args.id]["link"]
            if previous and identity(previous) != identity(args.link):
                raise ValueError("cannot redirect an assignment to different work")
        data, content = change(args, path, shared)
        if shared:
            check_link(root, data["link"])
            if data["link"] and data["status"] == "done" and args.link:
                if args.link != tickets[args.id]["link"]:
                    raise ValueError("verify a changed link before completion")
        tickets[args.id] = data
    if shared:
        seen = set()
        for item in tickets.values():
            if item["link"]:
                key = identity(item["link"])
                if key in seen:
                    raise ValueError("duplicate assignment for linked work")
                seen.add(key)
    rendered = render_board(tickets, shared)
    if preview:
        print(f"PREVIEW {args.command} {getattr(args, 'id', '')} in {board.parent}")
        return
    if args.command != "rebuild":
        tasks.mkdir(mode=0o700, exist_ok=True)
        atomic_write(path, content)
        print(f"Saved {args.id} v{tickets[args.id]['version']}", flush=True)
    try:
        atomic_write(board, rendered)
    except OSError as error:
        raise OSError(f"board write failed ({error}), check the ticket and run rebuild") from error
    print(f"Updated {board}")


def run(args):
    shared = args.brain is not None
    root = args.brain if shared else args.root
    if not root.is_absolute() or not root.is_dir() or root.is_symlink():
        raise ValueError("expected an existing absolute root directory")
    root = root.resolve()
    if ".notes" in root.parts:
        raise ValueError("private location")
    if shared and ((root/"00_index.md").is_symlink() or not (root/"00_index.md").is_file()):
        raise ValueError("missing or unsafe Brain index")
    folder = root / ("board" if shared else ".orca")
    tasks, board = folder / ("items" if shared else "tasks"), folder / "board.md"
    if folder.is_symlink() or tasks.is_symlink():
        raise ValueError("refusing symlinked coordination directories")
    if args.command == "show":
        path = tasks / f"{args.id}.md"
        data, history, head = read_ticket(path, shared)
        print(head)
        if shared:
            try:
                check_link(root, data["link"])
            except ValueError as exc:
                print(f"Warning: {exc}")
        if args.history:
            print("\n## Activity\n" + history, end="")
        else:
            print("\n## Latest activity")
            print("\n".join(history.splitlines()[-3:]))
        return
    if shared:
        if not args.apply:
            return mutate(args, root, tasks, board, shared, True)
        if not args.authorized_root or not args.authorized_root.is_absolute() or args.authorized_root.resolve() != root:
            raise ValueError("--apply requires --authorized-root matching the resolved Brain")
    if args.command == "create":
        folder.mkdir(mode=0o700, exist_ok=True)
    with project_lock(folder):
        if (folder/"MIGRATED").exists() or (folder/"MIGRATED").is_symlink():
            raise ValueError("store retired or migration in progress")
        mutate(args, root, tasks, board, shared, False)


def main(argv=None, legacy=False):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--brain", type=Path)
    if legacy:
        group.add_argument("--root", type=Path)
    parser.add_argument("--authorized-root", type=Path)
    parser.add_argument("--apply", action="store_true")
    shared = not legacy or any(
        option == "--brain" or option.startswith("--brain=")
        for option in (sys.argv[1:] if argv is None else argv))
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
        for name in (FIELDS + EXTRA if shared else FIELDS):
            required = command == "create" and name in ("title", "owner", "stage", "next")
            sub.add_argument("--" + name, choices=None if shared and name == "owner" else CHOICES.get(name), type=single_line,
                             required=required)
        sub.add_argument("--note", type=single_line)
    try:
        run(parser.parse_args(argv))
    except (OSError, ValueError) as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
