"""Static contracts for conditional experimentation; not live-agent evidence."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class BrainstormExperimentContract(unittest.TestCase):
    def test_experiment_is_conditional_and_precedes_recommendation(self):
        skill = read("brain-brainstorm/SKILL.md")
        self.assertIn("Screen for material empirical uncertainty", skill)
        self.assertIn("skip experimentation", skill)
        self.assertIn("before recommending the affected decision", skill)
        self.assertIn("references/brainstorm-details.md", skill)
        self.assertIn("revisit when new uncertainty emerges", skill)

    def test_experiment_design_and_feedback(self):
        details = read("brain-brainstorm/references/brainstorm-details.md")
        for phrase in ("testable hypothesis", "discriminating outcome",
                       "time box", "representative inputs", "compare on equal terms",
                       "inconclusive", "revise the recommendation", "user decision",
                       "user feedback", "stop when"):
            self.assertIn(phrase, details.lower())
        self.assertIn("not verification of the final implementation", details)

    def test_authority_and_isolation(self):
        details = read("brain-brainstorm/references/brainstorm-details.md")
        for phrase in ("explicit authorization", "authorized scratch location",
                       "no production code", "existing tests", "no Git changes",
                       "do not install", "read-only context rehearsal",
                       "explicit subagent opt-in", "clean up only"):
            self.assertIn(phrase.lower(), details.lower())
        self.assertIn("Brainstorming never authorizes production code changes",
                      read("brain-brainstorm/SKILL.md"))

    def test_brief_and_plan_preserve_evidence_without_promoting_assumptions(self):
        skill = read("brain-brainstorm/SKILL.md")
        template = read("brain-init/references/feature-document-templates.md")
        plan = read("brain-write-plans/SKILL.md")
        for phrase in ("hypothesis", "actual results", "limitations", "decision impact"):
            self.assertIn(phrase, skill)
            self.assertIn(phrase, template)
        self.assertIn("experimental evidence", plan)
        self.assertIn("not binding requirements", plan)
        self.assertIn("blocking", skill)
        self.assertIn("no separate experiment artifact", template)


if __name__ == "__main__":
    unittest.main()
