"""Regression contracts for unified, optional feature planning.

Static instruction checks complement GitHub Actions and fresh-agent behavioral
scenarios; they cannot prove an agent follows the new decisions.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
RETIRED = (
    "brain-write-spec", "brain-decompose-feature",
    "brain-design-implementation", "brain-write-tasks",
)
LEVELS = (
    "02-specifications/", "03-components/",
    "04-implementation-plans/", "05-tasks/",
)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class PlanningConsolidationContract(unittest.TestCase):
    def test_one_producer_with_no_retired_entrypoints(self):
        skill = read("brain-write-plans/SKILL.md")
        self.assertIn("name: brain-write-plans", skill)
        for retired in RETIRED:
            self.assertFalse((ROOT / retired / "SKILL.md").exists(), retired)
        for level in LEVELS:
            self.assertIn(level, skill)
        for name in ("specification", "component", "plan", "task"):
            self.assertIn(name, skill)

    def test_optional_depth_and_document_only_boundary(self):
        skill = read("brain-write-plans/SKILL.md").lower()
        for phrase in (
            "no planning documents", "only for new documents",
            "skipped levels are allowed", "preserve existing requirement and example ids",
            "no document approval", "do not edit source code",
            "brain-implement", "brain-brainstorm", "consequential",
            "source", "verification", "design inspected at:",
        ):
            self.assertIn(phrase, skill)
        self.assertIn("not a mandatory pipeline", skill)

    def test_path_contract_ownership_and_router(self):
        contract = read("brain-init/references/feature-document-contract.md")
        policy = read("brain-init/references/CLAUDE.local.md")
        next_skill = read("brain-next/SKILL.md")
        for path in LEVELS:
            self.assertIn(path, contract)
        self.assertIn("brain-write-plans", policy)
        self.assertIn("brain-brainstorm", policy)
        self.assertIn("brain-write-plans", contract)
        self.assertIn("reconciliation", next_skill)
        self.assertIn("read-only", next_skill)
        self.assertIn("direct `brain-implement`", next_skill)

    def test_reference_templates_and_scenario_routing(self):
        details = read("brain-write-plans/references/planning-details.md")
        template = read("brain-write-plans/references/blueprint-template.md")
        prepare = read("tests/prepare_hierarchical_scenario.py")
        for expected in ("REQ-001", "SPEC-001#REQ-001", "TASK-001", "parents", "depends_on"):
            self.assertIn(expected, details + template)
        self.assertGreaterEqual(prepare.count("brain-write-plans"), 5)
        runner = read("tests/run_hierarchical_scenario.py")
        self.assertIn("skill = scenarios.SCENARIOS[scenario][1]", runner)
        self.assertIn("missing the requested skill", runner)
        self.assertNotIn("RED_SKILLS", runner)
        self.assertIn('choices=("experimental_v5", "experimental_v6")', runner)

    def test_catalog_and_upgrading_guides(self):
        readme = read("brain-init/references/README.md")
        usage = read("brain-init/references/USAGE.md")
        self.assertEqual(1, len(re.findall(r"^\| `/brain-write-plans` \| \*\*Opus\*\* \|", readme, re.M)))
        self.assertEqual(1, len(re.findall(r"^\| `brain-write-plans` \| Adaptively|^\| `brain-write-plans` \| Produces", readme, re.M)))
        for name in RETIRED:
            self.assertIn(name + "/", readme, "upgrade guidance should name the retired folder")
            self.assertNotIn("`" + name + "`", usage)
        self.assertIn("brain-write-plans", usage)
        self.assertIn("01-brief/brief.md", usage)


if __name__ == "__main__":
    unittest.main()
