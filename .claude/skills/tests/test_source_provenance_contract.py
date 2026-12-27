"""Offline, read-only source checks, including changes outside Git."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'brain-update/scripts/inspect_sources.py'
FIXTURE = ROOT / 'tests/fixture/selective'


class Sources(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.repo = Path(work.name)
        self.brain = self.repo / '.brain'
        shutil.copytree(FIXTURE / 'legacy', self.brain)
        self.doc = self.repo / 'docs/icd.txt'
        self.doc.parent.mkdir()
        shutil.copy(FIXTURE / 'icd.txt', self.doc)

    def scan(self):
        return json.loads(subprocess.check_output(
            [sys.executable, SCRIPT, '--repo', self.repo, '--brain', self.brain]))

    def test_external_change_propagates_without_claiming_coverage(self):
        self.assertEqual(self.scan(), [])
        self.doc.write_text('ICD D: sentinel 0xFFFE')
        result, = self.scan()
        self.assertEqual(result['status'], 'stale')
        self.assertEqual(result['topics'], ['knowledge/wire/temperature.md'])
        self.assertIn('Coverage: partial', (self.brain/'sources/icd.md').read_text())
        self.doc.unlink()
        self.assertEqual(self.scan()[0]['status'], 'unverified')

    def test_reject_private_outside_and_unknown_locators(self):
        source = self.brain/'sources/icd.md'
        original = source.read_text()
        (self.brain/'.notes').mkdir()
        shutil.copy(self.doc, self.brain/'.notes/icd.txt')
        (self.repo/'link').symlink_to(self.brain/'.notes/icd.txt')
        for path in ['../icd.txt', '.brain/.notes/icd.txt', 'link', 'https://example.org/icd']:
            source.write_text(original.replace('docs/icd.txt', path))
            self.assertEqual(self.scan()[0]['status'], 'unverified')
