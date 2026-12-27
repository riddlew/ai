"""Real Git inventory and knowledge references through the installed launcher."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "brain-init/scripts/brain-tool"


class KnowledgeImpact(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        self.repo = root / "checkout"
        self.brain = root / "shared brain"
        (self.repo / "src").mkdir(parents=True)
        (self.brain / "knowledge/wire").mkdir(parents=True)
        (self.brain / "00_index.md").write_text("# Index")
        self.git("init", "-q", "-b", "main")
        for name in ["before.py", "delete.py", "staged.py", "HeartbeatSerializer.cs"]:
            (self.repo / "src" / name).write_text(name)
        self.git("add", "src")
        self.git("commit", "-qm", "base")
        self.base = self.git("rev-parse", "HEAD").strip()

    def git(self, *args):
        return subprocess.check_output(["git", "-c", "user.name=Test", "-c",
                                        "user.email=test@example.org", *args],
                                       cwd=self.repo, text=True)

    def check_inventory(self, expected):
        before = {p: p.read_bytes() for p in self.brain.rglob("*.md") if not p.is_symlink()}
        for runtime in ("python", "node", "sh"):
            with self.subTest(runtime=runtime):
                result = subprocess.run(
                    ["sh", TOOL, "git", "--repo", self.repo, "--since", self.base,
                     "--brain", self.brain], env=dict(os.environ, BRAIN_RUNTIME=runtime),
                    capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("HEAD ", result.stdout)
                rows = [tuple(line.split("\t")[1:]) for line in result.stdout.splitlines()
                        if line.startswith("RECHECK\t")]
                self.assertEqual(rows, sorted(expected))
        self.assertEqual(before, {p: p.read_bytes() for p in before})

    def test_committed_both_rename_paths_deleted_staged_dirty_untracked(self):
        topic = "knowledge/wire/heartbeat.md"
        (self.brain / topic).write_text(
            "Applies to src/before.py. See `src/after.py`.\n"
            "HeartbeatSerializer.cs (twice: `HeartbeatSerializer.cs`)\n"
            "[Removing](src/delete.py#L12)\n")
        (self.brain / "02_architecture.md").write_text("`./src/staged.py:12`")
        (self.brain / "sources").mkdir()
        (self.brain / "sources/icd.md").write_text("Authoritative source: `new spec.md`")
        self.git("mv", "src/before.py", "src/after.py")
        self.git("rm", "-q", "src/delete.py")
        self.git("commit", "-qm", "rename and remove")
        (self.repo / "src/staged.py").write_text("staged")
        self.git("add", "src/staged.py")
        (self.repo / "src/HeartbeatSerializer.cs").write_text("changed")
        (self.repo / "new spec.md").touch()
        self.check_inventory([
            (topic, "src/before.py"), (topic, "src/after.py"),
            (topic, "src/delete.py"), (topic, "src/HeartbeatSerializer.cs"),
            ("02_architecture.md", "src/staged.py"), ("sources/icd.md", "new spec.md")])

    def test_utf8_and_manual_paths_without_a_baseline(self):
        (self.repo / "src/café.py").touch()
        (self.repo / "src/tab\tname.py").touch()
        (self.brain / "decisions.md").write_text("`src/café.py`")
        for runtime in ("python", "node", "sh"):
            output = subprocess.check_output(
                ["sh", TOOL, "git", "--repo", self.repo, "--brain", self.brain],
                env=dict(os.environ, BRAIN_RUNTIME=runtime), text=True)
            self.assertIn("RECHECK\tdecisions.md\tsrc/café.py", output)
            self.assertIn("MANUAL\t", output)

    def test_invalid_inventory_cannot_produce_a_successful_scan(self):
        (self.repo / "src/before.py").write_text("changed")
        (self.brain / "decisions.md").write_text("src/before.py")
        for runtime in ("python", "node", "sh"):
            result = subprocess.run(
                ["sh", TOOL, "git", "--repo", self.repo, "--brain", self.brain,
                 "--since", "0" * 40], capture_output=True, text=True,
                env=dict(os.environ, BRAIN_RUNTIME=runtime))
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("RECHECK", result.stdout)

    def test_unrelated_changes_and_private_or_operational_data(self):
        for name in ["README.md", "USAGE.md", "state.md", "board/items/x.md",
                     ".notes/secret.md", "features/001-wire/execution.md",
                     "pending/other.md", "knowledge/.notes/note.md"]:
            path = self.brain / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("src/before.py")
        (self.brain / "knowledge/wire/topic.md").write_text(
            "src/before.py.bak and other/src/before.py or src/older-before.py")
        (self.brain / "knowledge/wire/link.md").symlink_to(self.brain / ".notes/secret.md")
        (self.repo / "src/before.py").write_text("update")
        self.check_inventory([])

    def test_all_basename_candidates_and_no_repetition(self):
        (self.brain / "knowledge/wire/limits.md").write_text("`before.py`")
        self.check_inventory([])
        (self.repo / "src/before.py").write_text("update")
        (self.repo / "other").mkdir()
        (self.repo / "other/before.py").touch()
        self.check_inventory([("knowledge/wire/limits.md", "src/before.py"),
                              ("knowledge/wire/limits.md", "other/before.py")])
