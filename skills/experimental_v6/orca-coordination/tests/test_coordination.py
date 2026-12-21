"""Exercise the CLI in disposable project directories, including competing writers."""
from concurrent.futures import ThreadPoolExecutor
import importlib.util
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "coordinate.py"


class SkillDocumentation(unittest.TestCase):
    def test_routine_commands_need_only_the_entrypoint(self):
        root = SCRIPT.parents[1]
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        for command in ("create", "show", "update"):
            help_text = subprocess.check_output(
                [sys.executable, str(SCRIPT), "--root", str(root), command, "--help"],
                text=True)
            self.assertIn(command + " ID", skill)
            for option in set(re.findall(r"--[a-z-]+", help_text)) - {"--help"}:
                self.assertIn(option, skill)
        self.assertNotIn("usage.md", skill)
        self.assertNotIn("README.md", skill)
        self.assertIn("references/recovery.md", skill)
        recovery = (root / "references/recovery.md").read_text(encoding="utf-8")
        self.assertIn("rebuild", recovery)

    def test_readme_is_for_installation_and_testing(self):
        readme = (SCRIPT.parents[1] / "README.md").read_text(encoding="utf-8")
        self.assertIn("unittest discover", readme)
        self.assertNotRegex(readme, r"--(?:owner|status|stage|version|next|note|references)\b")
        self.assertNotRegex(readme, r"(?i)\b(?:reopen|reassign|transfer the assignment)\b")


class Coordination(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="orca project ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.folder = self.root / ".orca"
        self.board = self.folder / "board.md"
        self.tasks = self.folder / "tasks"

    def call(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root), *args],
                                capture_output=True, text=True, timeout=20)
        self.assertEqual(ok, result.returncode == 0, result.stderr or result.stdout)
        return result.stdout if ok else result.stderr

    def create(self, key="042-retry", **kwargs):
        return self.call("create", key, "--title", "Retry | <safe>", "--owner", "developer",
                         "--stage", "development", "--next", "Check retry semantics", **kwargs)

    def test_documented_transitions_work_from_skill_alone(self):
        skill = (SCRIPT.parents[1] / "SKILL.md").read_text(encoding="utf-8")
        commands = dict(re.findall(r"`(create|update|show) (ID[^`]*)`", skill))
        options = dict(re.findall(r"^\| ([^|]+) \| `(--status [^`]*)`", skill, re.M))

        def args(template, **values):
            return [values.get(word, word) for word in shlex.split(template)]

        self.call("create", *args(commands["create"], ID="retry", ROLE="developer",
                                  STAGE="development"))
        show = args(commands["show"], ID="retry")
        route = [
            ("Start or resume", "active", "developer", "development"),
            ("Block", "blocked", "developer", "development"),
            ("Hand off", "ready", "tester", "verification"),
            ("Finish", "done", "tester", "complete"),
            ("Reopen authorized work", "active", "developer", "development"),
        ]
        for version, (action, status, owner, stage) in enumerate(route, 1):
            with self.subTest(action=action):
                self.assertIn(f"Version: {version}", self.call("show", *show))
                self.call("update", *args(commands["update"], ID="retry", N=str(version)),
                          *args(options[action], ROLE=owner, STAGE=stage))
                ticket = self.call("show", *show)
                self.assertIn(f"Status: {status}", ticket)
                self.assertIn(f"Owner: {owner}", ticket)
                self.assertIn(f"Stage: {stage}", ticket)
                self.assertIn(f"Version: {version + 1}", ticket)

    def test_ticket_board_handoff_and_rebuild(self):
        self.create()
        self.assertIn("tasks/042-retry.md", self.board.read_text())
        self.assertNotIn("<safe>", self.board.read_text())
        self.call("update", "042-retry", "--version", "1", "--owner", "tester",
                  "--stage", "verification", "--status", "ready", "--revision", "abc123",
                  "--note", "Unit tests passed", "--next", "Check recovery")
        content = self.call("show", "042-retry")
        for text in ("Version: 2", "abc123", "Unit tests passed", "developer", "tester"):
            self.assertIn(text, content)
        before = self.board.read_bytes()
        self.assertIn("Check recovery", self.board.read_text())
        self.board.unlink()
        self.call("rebuild")
        self.assertEqual(before, self.board.read_bytes())
        self.assertEqual([self.folder], list(self.root.iterdir()))

    def test_no_clobber_or_invalid_state(self):
        self.create()
        before = self.board.read_bytes()
        self.create(ok=False)
        self.call("update", "042-retry", "--version", "1", "--status", "ready", ok=False)
        self.call("update", "042-retry", "--version", "1", "--status", "blocked", ok=False)
        self.assertEqual(before, self.board.read_bytes())
        self.call("update", "042-retry", "--version", "1", "--status", "blocked",
                  "--blocker", "Need hardware")
        self.assertIn("Need hardware", self.board.read_text())
        self.call("update", "042-retry", "--version", "2", "--status", "active")
        self.assertNotIn("Need hardware", self.board.read_text())
        self.call("update", "042-retry", "--version", "3", "--status", "done", ok=False)
        self.call("update", "042-retry", "--version", "3", "--status", "done",
                  "--note", "Review accepted, CI run 187 passed", "--next", "None")
        self.assertIn("done", self.board.read_text())

    def test_concurrent_writers(self):
        with ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(self.create, [f"task-{n}" for n in range(10)]))
        for n in range(10):
            self.assertEqual(1, self.board.read_text().count(f"tasks/task-{n}.md"))

        def edit(note):
            return subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root),
                                   "update", "task-1", "--version", "1", "--note", note],
                                  capture_output=True, text=True, timeout=20)

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(edit, ["first", "second"]))
        self.assertEqual(1, sum(r.returncode == 0 for r in results))
        self.assertIn("stale", "".join(r.stderr for r in results))
        self.assertIn("Version: 2", self.call("show", "task-1"))

    def test_read_only_and_path_safety(self):
        self.call("show", "absent", ok=False)
        self.assertFalse(self.folder.exists())
        self.create("../escape", ok=False)
        self.assertFalse((self.root / "escape.md").exists())
        self.folder.mkdir(exist_ok=True)
        self.tasks.symlink_to(self.root, target_is_directory=True)
        self.create(ok=False)
        self.assertFalse((self.root / "042-retry.md").exists())

    def test_unmanaged_board_and_corrupt_ticket_are_preserved(self):
        self.folder.mkdir()
        self.board.write_text("Manual notes")
        self.create(ok=False)
        self.assertEqual("Manual notes", self.board.read_text())
        self.board.unlink()
        self.create()
        before = self.board.read_bytes()
        (self.tasks / "bad.md").write_text("Unknown format")
        self.create("other", ok=False)
        self.assertEqual(before, self.board.read_bytes())
        self.assertFalse((self.tasks / "other.md").exists())

    def test_failure_after_ticket_commit_can_be_rebuilt_without_duplicate_activity(self):
        self.create()
        spec = importlib.util.spec_from_file_location("coordinate", SCRIPT)
        cli = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cli)
        original_replace = cli.os.replace

        def fail_board(source, dest):
            if dest == self.board:
                raise OSError("simulated interrupted board write")
            return original_replace(source, dest)

        before = self.board.read_bytes()
        args = [str(SCRIPT), "--root", str(self.root), "update", "042-retry",
                "--version", "1", "--note", "Handoff pending", "--next", "Verify"]
        with patch.object(cli.os, "replace", fail_board), patch.object(sys, "argv", args):
            with self.assertRaisesRegex(SystemExit, "run rebuild"):
                cli.main()
        self.assertEqual(before, self.board.read_bytes())
        self.call("rebuild")
        self.assertIn("Verify", self.board.read_text())
        self.assertEqual(1, self.call("show", "042-retry", "--history").count("Handoff pending"))
        self.assertEqual({".lock", "tasks", "board.md"}, {p.name for p in self.folder.iterdir()})

    def test_short_view_and_feedback_history(self):
        self.create()
        for version in range(1, 6):
            self.call("update", "042-retry", "--version", str(version),
                      "--note", f"Finding {version}")
        short = self.call("show", "042-retry")
        self.assertNotIn("Finding 1", short)
        self.assertIn("Finding 5", short)
        self.assertIn("Finding 1", self.call("show", "042-retry", "--history"))
        self.call("update", "042-retry", "--version", "6", "--note", "One\n- Owner: lead",
                  ok=False)
        self.assertIn("Version: 6", self.call("show", "042-retry"))

    def test_handoff_and_correction_keep_one_ticket_and_current_revision(self):
        self.call("create", "retry", "--title", "Handle retries", "--owner", "lead",
                  "--stage", "intake", "--next", "Check scope", "--references", "brief.md")
        route = [
            ("architect", "design", "Define retry limit", "aaa"),
            ("developer", "development", "Implement retry limit", "aaa"),
            ("tester", "verification", "Verify retry limit", "bbb"),
            ("reviewer", "review", "Check assumptions", "bbb"),
            ("developer", "development", "Fix off-by-one in limit", "bbb"),
            ("tester", "verification", "Rerun boundary tests", "ccc"),
        ]
        for version, (owner, stage, action, revision) in enumerate(route, 1):
            self.call("update", "retry", "--version", str(version), "--owner", owner,
                      "--stage", stage, "--next", action, "--revision", revision,
                      "--note", action)
            board = self.board.read_text()
            self.assertEqual(1, board.count("tasks/retry.md"))
            self.assertIn(f"| {stage} | {owner} | ready | {action} |", board)
        ticket = self.call("show", "retry")
        for expected in ("brief.md", "Revision: ccc", "Fix off-by-one", "Version: 7"):
            self.assertIn(expected, ticket)


if __name__ == "__main__":
    unittest.main()
