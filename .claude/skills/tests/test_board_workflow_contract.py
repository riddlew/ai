"""Cross-skill boundaries for optional coordination."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class BoardWorkflow(unittest.TestCase):
    def test_one_source_of_assignment_state(self):
        for path in ['brain-init/scripts/scaffolds/execution.md',
                     'brain-init/references/feature-document-templates.md',
                     'brain-implement/references/todo-template.md']:
            template = (ROOT/path).read_text()
            self.assertIn('Pre-existing local changes', template)
            self.assertNotIn('## current focus', template.lower())
            self.assertNotIn('## task status', template.lower())
        policy = (ROOT/'brain-init/references/CLAUDE.local.md').read_text()
        for term in ('no-document request', 'board/items/', 'Verify native delivery',
                     'Read-only participants', 'Never poll'):
            self.assertIn(term, policy)
        for name in ['brain-plan', 'brain-write-plans', 'brain-implement', 'brain-pair-program',
                     'brain-test', 'brain-diagnose', 'brain-review-code', 'brain-review-security',
                     'brain-review-merge-request', 'brain-review-architecture']:
            self.assertIn('brain-board', (ROOT/name/'SKILL.md').read_text())
        routing = (ROOT/'brain-next/SKILL.md').read_text()
        for text in ['read-only', 'board/items/', 'dirty baseline', 'takes precedence',
                     'without writing to the board']:
            self.assertIn(text, routing)
