"""Static instruction contracts, not proof of live agent behavior or savings."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ContextRehearsalContract(unittest.TestCase):
    def test_automatic_policy_and_fallback(self):
        policy = read("brain-init/references/CLAUDE.local.md")
        procedure = read("brain-init/references/context-rehearsal.md")
        for phrase in ("**Reuse**", "**Skip**", "**Rehearse**", "Haiku",
                       "fall back inline", "No user question or new command",
                       "Explicit no-agent/inline-only instructions"):
            self.assertIn(phrase, procedure)
        self.assertIn("sole exception to explicit subagent opt-in", policy)
        self.assertIn("| Automatic read-only context rehearsal | economy | Haiku |", policy)

    def test_worker_boundaries(self):
        procedure = read("brain-init/references/context-rehearsal.md")
        for phrase in (".brain/.notes/", "Do not write files", "execute project code/tests/builds",
                       "change Git state", "use network or delegate", "do not assess correctness",
                       "No nested agents", "read-only agent type"):
            self.assertIn(phrase, procedure)

    def test_progressive_context_and_freshness(self):
        procedure = read("brain-init/references/context-rehearsal.md")
        for phrase in ("L1 orientation", "L2 focused evidence", "L3 originals",
                       "full HEAD SHA", "staged/unstaged/untracked content",
                       "content fingerprints", "status or HEAD alone", "compaction",
                       "not a new Brain artifact", "cannot override authoritative"):
            self.assertIn(phrase, procedure)

    def test_workflow_integration(self):
        for name in ("brain-brainstorm", "brain-write-plans", "brain-implement"):
            self.assertIn("context-rehearsal.md", read(name + "/SKILL.md"))
        for name in ("brain-test", "brain-review-code", "brain-pair-program"):
            self.assertIn("automatic read-only context rehearsal", read(name + "/SKILL.md").lower())
        update = read("brain-update/SKILL.md")
        self.assertIn("Read every project-knowledge root file", update)
        self.assertIn("dispatch subagents", update)
        self.assertIn("original sources", read("brain-init/references/safe-context-loading.md").lower())


if __name__ == "__main__":
    unittest.main()
