"""All runtime backends must agree on sparse initialization and Git inventory."""
from pathlib import Path
import os
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / 'brain-init/scripts/brain-tool'


class SelectiveUpdate(unittest.TestCase):
    def test_inventory_and_initialization(self):
        for rt in ('python', 'node', 'sh'):
            with self.subTest(rt=rt), tempfile.TemporaryDirectory() as directory:
                repo = Path(directory)
                brain = repo/'.brain'

                def git(*args):
                    return subprocess.check_output(
                        ['git', '-c', 'user.name=fixture', '-c', 'user.email=t@example.org', *args],
                        cwd=repo, text=True).strip()

                def cli(*args):
                    return subprocess.check_output(['sh', TOOL, *args], cwd=repo,
                                                   env=dict(os.environ, BRAIN_RUNTIME=rt), text=True)
                git('init', '-q', '-b', 'main')
                (repo/'old').write_text('decoder')
                git('add', 'old')
                git('commit', '-qm', 'before')
                base = git('rev-parse', 'HEAD')
                cli('init', '--repo', repo, '--brain', brain, '--tracking', 'ignored',
                    '--apply', '--authorized-root', repo)
                index = (brain/'00_index.md').read_bytes()
                self.assertIn(b'Last synced: unverified', index)
                self.assertEqual({p.name for p in brain.glob('*.md')},
                                 {'00_index.md', 'USAGE.md', 'README.md'})
                git('mv', 'old', 'new')
                git('commit', '-qm', 'move decoder')
                (repo/'new').write_text('changed')
                git('add', 'new')
                (repo/'new').write_text('changed again')
                (repo/'extra').touch()
                (brain/'board').mkdir()
                (brain/'board/board.md').touch()
                git('add', '-f', '.brain/board/board.md')
                report = cli('git', '--repo', repo, '--since', base)
                self.assertNotIn('board.md', report)
                for word in ('COMMITTED', 'old', 'new', 'STAGED', 'UNSTAGED', 'extra'):
                    self.assertIn(word, report)
                self.assertEqual(index, (brain/'00_index.md').read_bytes())
                # A commit object outside this branch is not a usable scan baseline.
                detached = git('commit-tree', '-m', 'unrelated', 'HEAD^{tree}')
                refused = subprocess.run(['sh', TOOL, 'git', '--repo', repo, '--since', detached],
                                         cwd=repo, capture_output=True, env=dict(os.environ, BRAIN_RUNTIME=rt))
                self.assertNotEqual(0, refused.returncode)

    def test_selection_and_brainstorm_handoff(self):
        policy = (ROOT/'brain-init/references/compact-writing.md').read_text()
        selection = policy.split('## Selecting durable knowledge', 1)[1]
        self.assertEqual(len([s for s in selection.splitlines() if s.startswith('- ')]), 6)
        for term in ('required behavior', 'trade-off', 'rediscover', 'serious defect',
                     'multiple components', 'external authority', 'Before adding', 'link'):
            self.assertIn(term, selection)
        for name in ('brain-update', 'brain-init', 'brain-brainstorm'):
            skill = (ROOT/name/'SKILL.md').read_text()
            self.assertIn('Selecting durable knowledge', skill)
        brainstorm = (ROOT/'brain-brainstorm/SKILL.md').read_text()
        for term in ('candidate', 'existing brief', 'Do not automatically invoke `brain-update`'):
            self.assertIn(term, brainstorm)
        usage = (ROOT/'brain-init/references/USAGE.md').read_text()
        for term in ('RECHECK', 'TASK-001', 'HeartbeatSerializer.cs', 'candidate'):
            self.assertIn(term, usage)

    def test_scope_and_cursor_rules(self):
        skill = (ROOT/'brain-update/SKILL.md').read_text()
        for text in ('ingest <source>', 'verify <topic>', 'audit', 'Last scanned',
                     'No durable engineering knowledge', 'unresolved', 'ancestor',
                     'never advance', 'Last synced', 'no other Brain skill'):
            self.assertIn(text, skill)
        self.assertNotIn('Update `state.md`', skill)
