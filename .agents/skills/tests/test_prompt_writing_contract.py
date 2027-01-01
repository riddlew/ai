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
        for value in ("name: brain-write-prompt", "Use only on explicit user request.",
                      "`$brain-write-prompt [rough request or existing prompt]`"):
            self.assertIn(value, text)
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
            "Object-oriented design", "Functional and data-oriented design",
            "Domain-driven design (DDD)", "Application architecture", "System architecture",
            "Creational design patterns", "Structural design patterns",
            "Behavioral design patterns", "Enterprise application patterns",
            "Integration and distributed patterns", "State and concurrency patterns",
            "Refactoring and evolvability", "Pragmatic engineering practices",
            "Design review criteria",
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

    def test_design_lenses_and_user_choice_are_explicit(self):
        skill = (SKILL / "SKILL.md").read_text()
        catalog = (SKILL / "references/consideration-catalog.md").read_text()
        options = (SKILL / "references/design-options.md").read_text()
        collaboration = (SKILL / "references/collaboration-workflow.md").read_text()
        for term in ("DDD", "bounded contexts", "aggregates", "Clean Architecture",
                     "hexagonal architecture", "microservices", "Factory Method",
                     "Adapter", "Strategy", "Unit of Work", "CQRS",
                     "Event Sourcing", "transactional outbox", "SOLID",
                     "immutability", "composition over inheritance"):
            self.assertIn(term, catalog)
        for term in ("references/design-options.md", "Never select consequential",
                     "let the user choose or explicitly defer",
                     "selecting review criteria from approving a redesign"):
            self.assertIn(term, skill)
        for term in ("simplest direct solution as the baseline", "same relevant criteria",
                     "migration/churn", "conditions under which another option",
                     "same batched clarification response", "user chooses, rejects",
                     "No findings solely for missing DDD", "do not require a complete design"):
            self.assertIn(term.lower(), options.lower())
        self.assertIn("do not silently adopt a recommendation", collaboration)

    def test_guides_and_optional_target_routing(self):
        readme = (ROOT / "brain-init/references/README.md").read_text()
        usage = (ROOT / "brain-init/references/USAGE.md").read_text()
        self.assertIn("| `$brain-write-prompt` | **Standard** | `high` |".replace("\\", ""), readme)
        self.assertIn("`brain-write-prompt` **(manual)**".replace("\\", ""), readme)
        self.assertIn("**Standard** (`high`, `brain-write-prompt`)".replace("\\", ""), usage)
        for name in ("brain-brainstorm", "brain-write-plans", "brain-test", "brain-implement"):
            self.assertNotIn("brain-write-prompt", (ROOT / name / "SKILL.md").read_text())
        guidance = (SKILL / "references/scenario-guidance.md").read_text()
        self.assertIn("Never automatically invoke it", guidance)


if __name__ == "__main__":
    unittest.main()
