"""End-to-end tests for the shared work store."""
import concurrent.futures
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

HOME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HOME/'scripts'))
import coordinate

SCRIPT = HOME/'scripts/coordinate.py'
ORCA = HOME.parent/'orca-coordination/scripts/coordinate.py'


class SharedBoard(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.brain = self.root/'.brain'
        self.brain.mkdir()
        (self.brain/'00_index.md').write_text('# Brain\n')
        self.board = self.brain/'board/board.md'
        self.task = 'features/001-wire/05-tasks/TASK-001-decode.md'
        file = self.brain/self.task
        file.parent.mkdir(parents=True)
        file.write_text('---\nid: TASK-001\nkind: task\n---\n# Decode')
        self.start = ['create', 'decode', '--owner', 'human', '--stage', 'development',
                      '--title', 'Decode', '--next', 'Test', '--link', self.task]

    def args(self, *args, apply=True):
        options = ['--apply', '--authorized-root', str(self.brain)] if apply else []
        return ['--brain', str(self.brain), *options, *args]

    def call(self, *args, script=SCRIPT, apply=True, ok=True, cwd=None):
        result = subprocess.run([sys.executable, script, *self.args(*args, apply=apply)],
                                cwd=cwd, text=True, capture_output=True)
        self.assertEqual(ok, result.returncode == 0, result.stderr)
        return result.stdout if ok else result.stderr

    def test_preview_identity_and_recovery(self):
        self.call(*self.start, apply=False)
        self.assertFalse(self.board.parent.exists())
        self.call(*self.start)
        self.call('create', 'again', *self.start[2:], ok=False)
        before = self.board.read_bytes()
        original = os.replace

        def fail(source, destination):
            if destination == self.board:
                raise OSError('interrupted')
            original(source, destination)

        with patch.object(os, 'replace', fail):
            with self.assertRaisesRegex(SystemExit, 'rebuild'):
                coordinate.main(self.args('update', 'decode', '--version', '1',
                                          '--worker', 'sam', '--next', 'Rerun'))
        self.assertEqual(before, self.board.read_bytes())
        self.call('rebuild')
        self.assertIn('Rerun', self.board.read_text())
        self.assertIn('Version: 2', self.call('show', 'decode', apply=False))
        self.assertIn('Worker: sam', self.call('show', 'decode', apply=False))

    def test_worktrees_share_version_and_history(self):
        self.call(*self.start)
        for checkout in ('one', 'two'):
            (self.root/checkout).mkdir()

        def claim(pair):
            script, name = pair
            return subprocess.run([sys.executable, script, *self.args(
                'update', 'decode', '--version', '1', '--worker', name, '--status', 'active')],
                text=True, capture_output=True, cwd=self.root/name)
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            a, b = pool.map(claim, [(ORCA, 'one'), (SCRIPT, 'two')])
        self.assertEqual(1, sum(x.returncode == 0 for x in (a, b)))
        self.assertIn('stale', a.stderr+b.stderr)
        self.call('update', 'decode', '--version', '2', '--status', 'done',
                  '--note', 'Tests passed at abc', '--next', 'None')
        self.assertNotIn('[decode]', self.board.read_text())
        self.assertIn('Tests passed', self.call('show', 'decode', script=ORCA, apply=False))
        self.assertFalse((self.root/'.orca').exists())

    def test_bad_scope_links_and_collision(self):
        for link in ['../elsewhere', '/abs', 'features/001-wire/../x', 'planning/.notes/t.md']:
            self.call(*self.start[:-1], link, ok=False)
        (self.brain/'planning').symlink_to(self.root)
        self.call(*self.start[:-1], 'planning/x/1.md', ok=False)
        with self.assertRaises(SystemExit):
            coordinate.main(['--brain', str(self.brain), '--apply', *self.start])
        self.assertFalse(self.board.exists())
        self.call(*self.start)
        (self.brain/self.task).unlink()
        self.assertIn('unresolved', self.call('show', 'decode', apply=False))
        self.call('update', 'decode', '--version', '1', '--status', 'done',
                  '--note', 'gone', '--next', 'None', ok=False)

    def test_overview_derives_columns_from_saved_links(self):
        self.call(*self.start)
        self.call('create', 'feature', *self.start[2:-1], 'features/001-wire')
        self.call('create', 'solo', *self.start[2:-2])
        planning = self.brain/'planning/device/007-limits.md'
        planning.parent.mkdir(parents=True)
        planning.write_text('status: unresolved')
        self.call('create', 'research', *self.start[2:-1], 'planning/device/007-limits.md')
        overview = self.board.read_text()
        self.assertIn('| Ticket | Feature | Task | Title |', overview)
        self.assertIn('[decode](items/decode.md) | 001-wire | TASK-001 |', overview)
        self.assertIn('[feature](items/feature.md) | 001-wire | — |', overview)
        self.assertIn('[solo](items/solo.md) | — | — |', overview)
        self.assertIn('[research](items/research.md) | — | planning/device/007 |', overview)
        self.call('rebuild')
        self.assertEqual(overview, self.board.read_text())
        self.call('update', 'solo', '--version', '1', '--title', 'Fix | now')
        self.assertIn('— | — | Fix &#124; now', self.board.read_text())

    def test_taskless_and_scoped_tasks(self):
        self.call(*self.start[:-2])
        self.call('create', 'first', *self.start[2:])
        other = self.task.replace('001-wire', '002-wire')
        (self.brain/other).parent.mkdir(parents=True)
        (self.brain/other).write_bytes((self.brain/self.task).read_bytes())
        self.call('create', 'second', *self.start[2:-1], other)
        self.assertIn('items/second.md', self.board.read_text())
        self.call('update', 'first', '--version', '1', '--link', other, ok=False)

    def test_linked_research_remains_a_separate_decision(self):
        ticket = self.brain/'planning/wire/001-order.md'
        ticket.parent.mkdir(parents=True)
        ticket.write_text('status: unresolved')
        self.call(*self.start[:-1], 'planning/wire/001-order.md')
        self.call('update', 'decode', '--version', '1', '--status', 'done',
                  '--note', 'Compared wire traces', '--next', 'User decision')
        self.assertEqual(ticket.read_text(), 'status: unresolved')
