"""Static contract for bundled skill-file references and removed skill names."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = tuple(sorted(ROOT.glob("*/SKILL.md")))
SKILL_REF = re.compile(r"\$\{SKILL_DIR\}/((?:\.\./)*[\w./-]+\.(?:md|py|sh|js|cjs|html))")


class SkillReferenceContract(unittest.TestCase):
    def test_codex_packaging(self):
        self.assertEqual(25, len(SKILLS))  # Includes the Orca adapter.
        manual = {"brain-next", "brain-compact", "brain-retro", "brain-distill-content",
                  "brain-review-merge-request", "brain-update", "brain-write-prompt", "write-human"}
        for path in SKILLS:
            name = path.parent.name
            with self.subTest(skill=name):
                header, body = path.read_text().split("\n---\n", 1)
                self.assertIn(f"name: {name}\n", header)
                self.assertIn("description: ", header)
                self.assertFalse(set(re.findall(r"^([a-z-]+):", header, re.M)) -
                                 {"name", "description", "license"})
                config = (path.parent / "agents/openai.yaml").read_text()
                self.assertIn(f"default_prompt: Use ${name} ", config)
                self.assertIn("short_description: ", config)
                self.assertEqual(name in manual, "allow_implicit_invocation: false" in config)
                self.assertEqual(name in manual, "Use only on explicit user request." in body)
                self.assertNotIn("$ARGUMENTS", body)
                self.assertNotIn(".claude/", body)

    def test_commit_msg_uses_staged_changes_and_waits_for_confirmation(self):
        skill = (ROOT / "commit-msg/SKILL.md").read_text()
        for phrase in ("git branch --show-current", "git log -n 3", "git diff --cached",
                       "no staged changes", "Never stage", "50 characters", "72 characters",
                       "[AI-ASSISTED]\nAI Tool: Codex", "wait for explicit confirmation",
                       "If the staged changes differ", "ask again"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, skill)
        self.assertNotIn("AI Tool: Claude Code", skill)
        self.assertNotIn("!`git", skill)
        self.assertLess(skill.index("wait for explicit confirmation"), skill.index("git commit -F -"))

    def test_codex_instruction_templates(self):
        templates = ROOT.parent.parent / ".codex"
        usage = (ROOT / "brain-init/references/USAGE.md").read_text()
        readme = (templates.parent / "README.md").read_text()
        for name, destination in (
            ("AGENTS.global.md", "~/.codex/AGENTS.md"),
            ("AGENTS.example.md", "AGENTS.md"),
            ("AGENTS.override.example.md", "AGENTS.override.md"),
        ):
            with self.subTest(template=name):
                body = (templates / name).read_text()
                self.assertIn(destination, body.splitlines()[0])
                self.assertIn(f"](.codex/{name})", readme)
                self.assertIn(f".codex/{name}", usage)
                self.assertFalse((ROOT.parent / name).exists())
                self.assertNotIn("CLAUDE.md", body)
                self.assertNotIn("AGENTS.local.md", body)
        override = (templates / "AGENTS.override.example.md").read_text()
        self.assertRegex(override, r"(?i)read .*`AGENTS\.md`")
        self.assertNotIn("Project brain:", override)

    def test_init_policy_replacement_contract(self):
        skill = (ROOT / "brain-init/SKILL.md").read_text()
        details = (ROOT / "brain-init/references/init-details.md").read_text()
        readme = (ROOT / "brain-init/references/README.md").read_text()
        for word in ("replace the old Brain-managed policy", "Project brain:",
                     "project-specific", "idempotence"):
            self.assertIn(word.lower(), skill.lower())
        self.assertIn("replace its Brain-managed sections", details)
        self.assertIn("It does not perform this policy replacement", details)
        self.assertIn("show a focused replacement diff", details)
        self.assertIn("new bundled policy content is complete", details)
        self.assertIn("CLI alone does not migrate", readme)

    def test_referenced_bundled_files_exist(self):
        self.assertTrue(SKILLS, "No skills discovered")
        for skill in SKILLS:
            body = skill.read_text(encoding="utf-8")
            for relative in SKILL_REF.findall(body):
                with self.subTest(skill=skill.parent.name, referenced=relative):
                    self.assertTrue((skill.parent / relative).is_file(),
                                    f"{skill} references missing file {relative}")

    def test_worked_example_is_packaged_with_brain_init(self):
        example = ROOT / "brain-init" / "references" / "start-machine-example.md"
        self.assertTrue(example.is_file())
        body = example.read_text(encoding="utf-8")
        for required in (
            "SPEC-001#REQ-001",
            "SPEC-001#REQ-002",
            "SPEC-001#REQ-003",
            "TASK-001",
            "TASK-002",
            ".brain/adrs/",
            "execution.md",
            "not a verified software implementation",
        ):
            with self.subTest(required=required):
                self.assertIn(required, body)

    def test_shared_validator_is_packaged_inside_brain_init(self):
        self.assertTrue((ROOT / "brain-init" / "scripts" / "validate_feature_docs.py").is_file())
        self.assertFalse((ROOT / "scripts" / "validate_feature_docs.py").exists())

    def test_no_old_ticket_writer_called(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.parent.name):
                self.assertNotIn("brain-write-tickets", skill.read_text(encoding="utf-8"))
        self.assertFalse((ROOT / "brain-write-tickets" / "SKILL.md").exists())
        for retired in ("brain-write-spec", "brain-decompose-feature", "brain-design-implementation", "brain-write-tasks"):
            self.assertFalse((ROOT / retired / "SKILL.md").exists())
        self.assertTrue((ROOT / "brain-write-plans" / "SKILL.md").exists())

    def test_new_producers_use_canonical_feature_paths(self):
        cases = {
            "brain-brainstorm": "01-brief/",
            "brain-write-plans": "02-specifications/",
            "brain-implement": "execution.md",
        }
        plan_skill = (ROOT / "brain-write-plans/SKILL.md").read_text()
        for directory in ("02-specifications/", "03-components/", "04-implementation-plans/", "05-tasks/"):
            self.assertIn(directory, plan_skill)
        for skill, path_part in cases.items():
            with self.subTest(skill=skill):
                self.assertIn(path_part, (ROOT / skill / "SKILL.md").read_text())


if __name__ == "__main__":
    unittest.main()
