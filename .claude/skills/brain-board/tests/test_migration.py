"""Exercise cutover with disposable projects, including interruption and rollback."""
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

HOME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HOME/'scripts'))
import migrate

ORCA = HOME.parent/'orca-coordination/scripts/coordinate.py'


class Migration(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.project = self.root/'team'
        self.project.mkdir()
        self.brain = self.root/'external'
        self.brain.mkdir()
        (self.brain/'00_index.md').write_text('# Brain')
        (self.brain/'state.md').write_text('Check review pending.')
        (self.brain/'.notes').mkdir()
        (self.brain/'.notes/secret.md').write_text('private')
        self.legacy = self.project/'.orca'
        self.backup = self.root/'backup'
        self.args = ['--brain', str(self.brain), '--project', str(self.project),
                     '--backup', str(self.backup)]
        self.board = self.brain/'board'
        self.orca('create', 'wire', '--title', 'Decode', '--owner', 'developer',
                  '--stage', 'development', '--next', 'verify')

    def orca(self, *args, ok=True):
        result = subprocess.run([sys.executable, ORCA, '--root', self.project, *args],
                                text=True, capture_output=True)
        self.assertEqual(ok, result.returncode == 0, result.stderr)

    def call(self, *args, ok=True):
        result = subprocess.run([sys.executable, HOME/'scripts/migrate.py', *self.args, *args],
                                text=True, capture_output=True)
        self.assertEqual(ok, result.returncode == 0, result.stderr)
        return json.loads(result.stdout) if ok else result.stderr

    def test_preview_drift_and_idempotent_rollback(self):
        token = self.call()['token']
        self.assertFalse(self.board.exists() or self.backup.exists())
        self.orca('update', 'wire', '--version', '1', '--note', 'new evidence')
        self.call('--apply', token, ok=False)
        token = self.call()['token']
        self.call('--apply', token)
        self.assertEqual('current', self.call('--apply', token)['status'])
        self.orca('update', 'wire', '--version', '2', '--note', 'conflict', ok=False)
        self.assertIn('new evidence', (self.board/'items/wire.md').read_text())
        self.assertFalse(any(p.name == 'secret.md' for p in self.backup.rglob('*')))
        self.call('--rollback', '--apply', token)
        self.assertFalse(self.board.exists())
        self.orca('update', 'wire', '--version', '2', '--note', 'restored')
        self.assertEqual('private', (self.brain/'.notes/secret.md').read_text())

    def test_feature_link_and_resolution_state_are_preserved(self):
        link = "features/001-wire/05-tasks/TASK-001-decoder.md"
        task = self.brain / link
        task.parent.mkdir(parents=True)
        task.write_text("---\nid: TASK-001\nkind: task\n---\n# Decoder\n")
        before = task.read_bytes()
        self.args.extend(["--link", "wire=" + link])
        token = self.call()["token"]
        self.call("--apply", token)
        self.assertIn(link, (self.board / "items/wire.md").read_text())
        self.assertIn("| 001-wire | TASK-001 |", (self.board / "board.md").read_text())
        self.assertEqual(before, task.read_bytes())
        self.assertEqual("Check review pending.", (self.brain / "state.md").read_text())

    def test_stop_on_ambiguous_or_modified_destination(self):
        token = self.call()['token']
        self.board.mkdir()
        self.call('--apply', token, ok=False)
        self.board.rmdir()
        self.call('--apply', token)
        item = self.board/'items/wire.md'
        item.write_text(item.read_text() + 'new work\n')
        self.call('--rollback', '--apply', token, ok=False)
        self.assertIn('new work', item.read_text())
        self.assertTrue((self.legacy/'MIGRATED').exists())

    def test_interrupted_publication_can_resume(self):
        token = self.call()['token']
        rename = os.rename

        def interrupt(source, target):
            if target == self.board:
                raise OSError('interrupted')
            rename(source, target)
        with patch.object(os, 'rename', interrupt), self.assertRaises(SystemExit):
            migrate.main(self.args + ['--apply', token])
        self.assertFalse(self.board.exists())
        self.orca('update', 'wire', '--version', '1', '--note', 'unsafe', ok=False)
        self.call('--apply', token)
        self.assertTrue((self.board/'board.md').exists())
