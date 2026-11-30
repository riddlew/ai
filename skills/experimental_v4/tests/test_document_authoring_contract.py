"""Regression checks for complete Brain document production and Markdown format.

Static contracts, not live Claude behavioral evidence. Tool creation is exercised
separately by test_deterministic_tool_contract across Python/Node/POSIX shell.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class DocumentAuthoringContract(unittest.TestCase):
    def test_all_five_document_templates_have_complete_fenced_examples(self):
        template = read("brain-init/references/feature-document-templates.md")
        for level, kind, identity in (
            ("01 — Brief", "brief", "BRF-001"),
            ("02 — Specification", "specification", "SPEC-001"),
            ("03 — Component", "component", "CMP-001"),
            ("04 — Implementation plan", "implementation-plan", "PLAN-001"),
            ("05 — Task", "task", "TASK-001"),
        ):
            with self.subTest(kind=kind):
                self.assertIn(level, template)
                self.assertRegex(template, rf"(?m)^id: {identity}$")
                self.assertRegex(template, rf"(?m)^kind: {kind}$")
        self.assertGreaterEqual(template.count("```markdown"), 5)
        self.assertEqual(template.count("```") % 2, 0)
        self.assertNotIn("status: draft", template)
        self.assertNotIn("parent_hashes:", template)

    def test_spec_and_blueprint_have_full_markdown_format(self):
        spec = read("brain-write-spec/references/spec-details.md")
        plan = read("brain-design-implementation/references/blueprint-template.md")
        for name, source in (("spec", spec), ("plan", plan)):
            with self.subTest(name=name):
                self.assertIn("```markdown", source)
                self.assertEqual(source.count("```") % 2, 0)
                self.assertIn("parents:", source)
                self.assertIn("requirements:", source)
                self.assertIn("depends_on:", source)
                self.assertNotIn("status: draft", source)
                self.assertNotIn("parent_hashes:", source)
        for section in ("Requirements and invariants", "Examples",
                        "Verification Strategy", "Open Decisions"):
            self.assertIn(section, spec)
        for section in ("Existing code and verified owners",
                        "Proposed structure, interfaces and call flow",
                        "Behavioral increments and verification"):
            self.assertIn(section, plan)

    def test_document_producers_keep_sequential_steps_and_write_files(self):
        producers = (
            ("brain-brainstorm", "01-brief", "brief"),
            ("brain-write-spec", "02-specifications", "specification"),
            ("brain-decompose-feature", "03-components", "component"),
            ("brain-design-implementation", "04-implementation-plans", "plan"),
            ("brain-write-tasks", "05-tasks", "task"),
        )
        for skill, directory, kind in producers:
            with self.subTest(skill=skill):
                source = read(f"{skill}/SKILL.md")
                numbered = re.findall(r"(?m)^(\d+)\. ", source)
                self.assertEqual([str(i) for i in range(1, len(numbered) + 1)],
                                 numbered, "Primary steps must be consecutively numbered")
                self.assertGreaterEqual(len(numbered), 4)
                self.assertIn(directory, source)
                self.assertIn("brain-tool doc new", source)
                self.assertRegex(source, r"(?i)write|persist|save")
                self.assertIn("validate", source.lower())
                self.assertIn("references/", source)

    def test_original_scenarios_and_step_numbering_survive(self):
        usage = read("brain-init/references/USAGE.md")
        for i in range(1, 8):
            self.assertRegex(usage, rf"(?m)^# Scenario {i} ")
        self.assertEqual(32, len(re.findall(r"(?m)^## Step \d+:", usage)))
        for subject in ("binary protocol", "ZPL", "spaghetti architecture",
                        "merge request", "YAML"):
            self.assertIn(subject.lower(), usage.lower())
        self.assertIn("Inline is the automatic default", usage)
        self.assertIn("without document approval statuses", usage.lower())

    def test_manual_sync_keeps_high_risk_source_guidance(self):
        update = read("brain-update/SKILL.md")
        details = read("brain-update/references/update-details.md")
        self.assertIn("disable-model-invocation: true", update)
        for word in ("endianness", "section", "source", "stale",
                     "pending", "provenance", "technical"):
            self.assertIn(word, details.lower())
        self.assertNotIn("Then invoke `brain-update`", details)
        self.assertNotIn("three-failed-fixes", read("brain-diagnose/references/diagnose-details.md"))


if __name__ == "__main__":
    unittest.main()
