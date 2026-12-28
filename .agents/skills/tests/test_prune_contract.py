"""Exercise the manual cleanup route with disposable legacy and v6 knowledge."""
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "brain-update"
sys.path.insert(0, str(SKILL / "scripts"))
import prune
sys.path.pop(0)


def edit(name, old, new=""):
    return dict(path=name, before=old, after=new, reason="Verified against ICD 3.2 §7")


class Prune(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.brain = self.root / "shared"
        self.brain.mkdir()
        self.backup = self.root / "backup"
        self.index = self.brain / "00_index.md"
        self.index.write_bytes(b"# Brain\nLast synced: unverified\nMain branch: main\nOverview\n")
        self.features = self.brain / "02_features.md"
        self.original = b"# Features\r\n- Routine class list\r\n- Zero is valid\r\n"
        self.features.write_bytes(self.original)
        self.edits = [edit("02_features.md", "- Routine class list\r\n")]

    def cli(self, token=None, ok=True):
        cmd = [sys.executable, prune.__file__, "--repo", self.repo, "--brain", self.brain,
               "--backup", self.backup]
        if token is not None:
            cmd.extend(["--apply", token])
        result = subprocess.run(cmd, input=json.dumps(self.edits), capture_output=True, text=True)
        self.assertEqual(ok, result.returncode == 0, result.stderr + result.stdout)
        return result.stdout if ok else result.stderr

    def preview(self):
        return self.cli().split("Preview token: ")[1].strip()

    def test_read_only_preview_and_no_op(self):
        result = self.cli()
        for text in ("-- Routine class list", "ICD 3.2", "22 bytes", "estimated", "tokens"):
            self.assertIn(text, result)
        self.assertEqual(self.original, self.features.read_bytes())
        self.assertEqual({self.features, self.index}, set(self.brain.iterdir()))
        self.edits = [edit("02_features.md", "Zero", "Zero")]
        self.assertEqual("No changes.\n", self.cli())
        self.edits = []
        self.assertEqual("No changes.\n", self.cli())
        self.assertFalse(self.backup.exists())

    def test_consolidate_and_verify_recoverable_backup(self):
        topic = "knowledge/wire/time.md"
        self.edits += [edit(topic, None, "# Time\nZero is valid. ICD 3.2 §7\n"),
                       edit("02_features.md", "Zero is valid", "[Time](knowledge/wire/time.md)"),
                       edit("00_index.md", "Overview", "Overview and time")]
        index = self.index.read_bytes()
        token = self.preview()
        self.assertFalse((self.brain / "knowledge").exists())
        self.cli(token)
        self.assertEqual(b"# Features\r\n- [Time](knowledge/wire/time.md)\r\n", self.features.read_bytes())
        self.assertIn("Zero is valid", (self.brain / topic).read_text())
        self.assertEqual(index, (self.backup / self.index.name).read_bytes())
        self.assertEqual(self.original, (self.backup / self.features.name).read_bytes())
        files = json.loads((self.backup / "manifest.json").read_bytes())["files"]
        self.assertIsNone(files[topic]["before"])
        for name, entry in files.items():
            self.assertEqual(sha256((self.brain / name).read_bytes()).hexdigest(), entry["after"])
            if entry["before"]:
                self.assertEqual(sha256((self.backup / name).read_bytes()).hexdigest(), entry["before"])
        self.assertIn("backup", self.cli(token, ok=False))

    def test_approval_is_bound_to_originals_edits_index_and_destination(self):
        token = self.preview()
        self.features.write_bytes(self.original + b"New evidence\n")
        self.assertIn("preview mismatch", self.cli(token, ok=False))
        self.assertTrue(self.features.read_bytes().endswith(b"New evidence\n"))
        self.features.write_bytes(self.original)
        self.edits[0]["after"] = "other"
        self.assertIn("preview mismatch", self.cli(token, ok=False))
        self.edits[0]["after"] = ""
        self.backup = self.root / "other"
        self.assertIn("preview mismatch", self.cli(token, ok=False))
        self.backup = self.root / "backup"
        self.index.write_bytes(self.index.read_bytes() + b"Unresolved: conflict\n")
        self.assertIn("preview mismatch", self.cli(token, ok=False))
        self.assertFalse(self.backup.exists())
        self.assertEqual(self.original, self.features.read_bytes())

    def test_protected_paths_and_unsafe_targets(self):
        (self.brain / "knowledge").mkdir()
        (self.brain / "knowledge/link").symlink_to(self.repo, target_is_directory=True)
        for name in (".notes/secret.md", "features/001-abc/execution.md", "adrs/1.md",
                     "board/x.md", "reviews/x.md", "state.md", "pending/a.md", "sources/icd.md",
                     "09_user_decisions.md", "decisions.md", "USAGE.md", "../x.md",
                     "knowledge/../state.md", "knowledge/link/x.md", "knowledge/.notes/x.md",
                     str(self.repo / "x.md")):
            with self.subTest(name=name), self.assertRaises(ValueError):
                prune.plan(self.brain, [edit(name, None, "new")])
        for path in (self.brain / "copy", self.repo / "copy", self.root / "existing"):
            self.backup = path
            if path.name == "existing":
                path.mkdir()
            self.assertIn("backup", self.cli(ok=False))

    def test_reject_ambiguous_passages_metadata_and_whole_file_removal(self):
        for batch in ([edit("00_index.md", "unverified", "verified")],
                      [edit("02_features.md", "- ")],
                      [edit("02_features.md", "missing")],
                      [edit("02_features.md", "Zero"), edit("02_features.md", "Zero is")],
                      [edit("02_features.md", self.original.decode())]):
            with self.subTest(batch=batch), self.assertRaises(ValueError):
                prune.plan(self.brain, batch)

    def test_concurrent_writer_and_corrupt_backup_stop_before_edit(self):
        token = self.preview()
        lock = self.brain / ".brain-write-lock"
        lock.mkdir()
        self.assertIn("brain-write-lock", self.cli(token, ok=False))
        self.assertTrue(lock.exists())
        lock.rmdir()
        self.assertFalse(self.backup.exists())
        original_read = Path.read_bytes

        def corrupt(path):
            if path == self.backup / self.features.name:
                return b"corrupted"
            return original_read(path)

        with patch.object(Path, "read_bytes", corrupt), patch.object(
                sys, "argv", ["prune", "--repo", str(self.repo), "--brain", str(self.brain),
                              "--backup", str(self.backup), "--apply", token]), patch.object(
                sys, "stdin", io.StringIO(json.dumps(self.edits))):
            with self.assertRaisesRegex(ValueError, "backup verification failed"):
                prune.main()
        self.assertEqual(self.original, self.features.read_bytes())
        self.assertFalse(lock.exists())

    def test_backup_cannot_enter_private_notes_or_use_symlink(self):
        self.backup = self.root / ".notes" / "save"
        self.assertIn("private notes", self.cli(ok=False))
        (self.root / "alias").symlink_to(self.repo, target_is_directory=True)
        self.backup = self.root / "alias" / "save"
        self.assertIn("physical directory", self.cli(ok=False))

    def test_explicit_route_preserves_selection_ownership_and_cursors(self):
        skill = (SKILL / "SKILL.md").read_text()
        for term in ("Use only on explicit user request.", "references/prune.md", "Never prune during",
                     "Never advance either checkpoint", "explicit user approval"):
            self.assertIn(term, skill)
        details = (SKILL / "references/prune.md").read_text()
        for term in ("Selecting durable knowledge", "six conditions", "accurate inventories",
                     "inbound references", "verification evidence", "exact diff", "approval",
                     "estimated net token savings", "manifest.json", "divergent edits"):
            self.assertIn(term, details)
        for guide in ("README.md", "USAGE.md"):
            self.assertIn("$brain-update prune", (ROOT / "brain-init/references" / guide).read_text())
