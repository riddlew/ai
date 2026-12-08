"""Static regression checks for the application-testing workflow.

These verify wiring and documented contracts, not actual agent compliance.
Fresh-agent behavior tests require a separately authorized runner.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ApplicationTestingContract(unittest.TestCase):
    def test_skill_and_reference_cover_strategy_execution_and_assessment(self):
        skill = read("brain-test/SKILL.md")
        details = read("brain-test/references/testing-details.md")
        for phrase in ("name: brain-test", "discuss the proposed coverage",
                       "no mandatory new document", "red-green",
                       "passing", "mutation testing"):
            self.assertIn(phrase, skill + details)
        for phrase in ("unit", "integration", "contract", "system", "end-to-end",
                       "smoke", "regression", "load", "stress", "soak", "security",
                       "hardware", "property-based", "fuzz", "fault injection",
                       "golden-vector", "state-transition", "characterization",
                       "differential", "equivalence", "boundary value"):
            self.assertIn(phrase, details.lower())

    def test_mutation_safety_and_truthful_results(self):
        skill = read("brain-test/SKILL.md")
        details = read("brain-test/references/testing-details.md")
        for phrase in ("passing unmutated test baseline", "equivalent",
                       "survived", "timeout/error/unresolved",
                       "Verify cleanup and original source state",
                       "not automated mutation coverage", "No universal score target"):
            self.assertIn(phrase, details)
        self.assertIn('argument-hint: "[plan | implement | run | assess] [scope]"', skill.split("\n---\n", 1)[0])
        self.assertIn("No temporary production mutations in the active working tree", skill)
        self.assertIn("explicit request", skill)
        self.assertIn("Never dispatch implementation, test execution or review subagents unless explicitly opted in", skill)
        self.assertIn("automatic read-only context rehearsal", skill)
        self.assertIn("no agent code/test edits", skill)
        self.assertIn("Essential unverified behavior remains open", skill)

    def test_inline_integration_preserves_owners_and_small_changes(self):
        for name in ("brain-brainstorm", "brain-write-plans", "brain-implement",
                     "brain-pair-program", "brain-review-code"):
            with self.subTest(skill=name):
                text = read(f"{name}/SKILL.md")
                self.assertIn("`brain-test`", text)
                self.assertIn("inline", text)
                self.assertIn("invocation is unavailable", text)
        self.assertIn("a small settled fix", read("brain-implement/SKILL.md"))
        self.assertIn("Developer-led and Learning Mode still forbid",
                      read("brain-pair-program/SKILL.md"))
        self.assertIn("Assessment is read-only", read("brain-review-code/SKILL.md"))
        self.assertIn("skill owns no feature documents", read("brain-test/SKILL.md"))
        self.assertIn("never introduce a mandatory standalone testing stage",
                      read("brain-next/SKILL.md"))
        self.assertIn("name: brain-test-skill", read("brain-test-skill/SKILL.md"))

    def test_guides_cover_all_testing_activities_and_effort(self):
        for filename in ("README.md", "USAGE.md"):
            guide = read(f"brain-init/references/{filename}")
            expected = (
                ("Collaborative test planning", "Opus", "`high`"),
                ("Complex test strategy", "Opus", "`xhigh`"),
                ("Test implementation", "Sonnet", "`high`"),
                ("Mutation analysis", "Sonnet", "`high`"),
                ("Independent test quality assessment", "Opus", "`high` / `xhigh`"),
                ("Routine test execution", "Sonnet", "`medium`"),
            )
            for activity, model, effort in expected:
                self.assertIn(f"| {activity} | **{model}** | {effort} |", guide)
        readme = read("brain-init/references/README.md")
        model_section = readme.split("## Model tiers and recommended models and effort", 1)[1]
        model_section = model_section.split("### Testing activity recommendations", 1)[0]
        self.assertIn("| `brain-test` | **Sonnet** | `high` |", model_section)


if __name__ == "__main__":
    unittest.main()
