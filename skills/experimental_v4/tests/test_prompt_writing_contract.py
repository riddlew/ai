"""Static prompt-authoring contracts; not fresh-agent behavior tests."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "brain-write-prompt"


class PromptWritingContract(unittest.TestCase):
    def test_entrypoint_is_manual_read_only_and_non_executing(self):
        text = (SKILL / "SKILL.md").read_text()
        header = text.split("\n---\n", 1)[0]
        for value in ("name: brain-write-prompt", "disable-model-invocation: true",
                      'argument-hint: "[rough request or existing prompt]"'):
            self.assertIn(value, header)
        for value in ("Never invoke the target skill", "edit files", "stage, commit, push",
                      "not authorization to execute it now", "Never save preferences",
                      "private `.brain/.notes/` boundary", "Do not dispatch subagents"):
            self.assertIn(value.replace("\\", ""), text)

    def test_catalog_covers_all_agreed_lenses_and_extends_them(self):
        catalog = (SKILL / "references/consideration-catalog.md").read_text()
        expected = (
            "Objectives", "Scope", "Existing code", "Architecture", "Code quality",
            "Design philosophy", "Compatibility", "Dependencies", "Requirements",
            "Assumptions", "Alternatives", "Testing strategy", "Test quality",
            "Test workflow", "Security", "Privacy", "Performance", "Reliability",
            "Error handling", "Observability", "Data management", "User experience",
            "Configuration", "Infrastructure", "Implementation workflow",
            "Collaboration", "Autonomy", "Decision authority", "Git workflow",
            "Documentation", "Verification", "Code review", "Delivery",
            "Context management", "Agent orchestration", "Tool restrictions",
            "Risk management", "Technical debt", "Future extensibility",
            "Resource constraints", "Instruction precedence", "Completion behavior",
            "Reproducibility", "Protocol and interoperability", "Migration and release",
            "External integration", "AI and data systems", "Hardware and embedded",
        )
        actual = set(re.findall(r"^\| ([^|]+?) \|", catalog, re.M))
        self.assertTrue(set(expected) <= actual, set(expected) - actual)
        self.assertIn("baseline, not a ceiling", catalog)
        for term in ("Surgical edits", "minimize churn", "commit boundaries",
                     "draft conventional", "PR/MR title/body", "mutation testing"):
            self.assertIn(term, catalog)

    def test_batched_recommendations_and_completeness(self):
        skill = (SKILL / "SKILL.md").read_text()
        details = (SKILL / "references/collaboration-workflow.md").read_text()
        for term in ("Read and evaluate every category", "before final delivery",
                     "One batched clarification round by default",
                     "all relevant unresolved material choices",
                     "numbered overrides", "Silence is not approval",
                     "If nothing material remains", "additional batch only"):
            self.assertIn(term, skill)
        for term in ("Accept all recommendations except #2", "Skipped material items",
                     "zero rounds", "Avoid serial follow-ups", "check every category again"):
            self.assertIn(term, details)
        self.assertIn("audit-only", (SKILL / "references/prompt-examples.md").read_text())

    def test_guides_and_optional_target_routing(self):
        readme = (ROOT / "brain-init/references/README.md").read_text()
        usage = (ROOT / "brain-init/references/USAGE.md").read_text()
        self.assertIn("| `brain-write-prompt` | **Sonnet** | `high` |".replace("\\", ""), readme)
        self.assertIn("`brain-write-prompt` **(manual)**".replace("\\", ""), readme)
        self.assertIn("**Sonnet** (`high`, `brain-write-prompt`)".replace("\\", ""), usage)
        for name in ("brain-brainstorm", "brain-write-plans", "brain-test", "brain-implement"):
            self.assertNotIn("brain-write-prompt", (ROOT / name / "SKILL.md").read_text())
        guidance = (SKILL / "references/scenario-guidance.md").read_text()
        self.assertIn("Never automatically invoke it", guidance)


if __name__ == "__main__":
    unittest.main()
