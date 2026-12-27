"""Behavioral tests for safe Brain policy replacement, not model evaluations."""
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "brain-init/scripts/reconcile_policy.py"
CANONICAL = (ROOT / "brain-init/references/CLAUDE.local.md").read_text()
LEGACY = (ROOT / "brain-init/references/legacy-CLAUDE.local.v4.md").read_text()


def run(path, *args):
    return subprocess.run(["python3", str(SCRIPT), "--policy", str(path), *map(str, args)],
                          text=True, capture_output=True)


class PolicyMigration(unittest.TestCase):
    def test_old_policy_replaced_and_saved_location_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            policy = root / "CLAUDE.local.md"
            policy.write_text(LEGACY + "Project brain: /tmp/existing-brain\n")
            preview = run(policy)
            self.assertEqual(0, preview.returncode, preview.stderr)
            self.assertEqual(LEGACY + "Project brain: /tmp/existing-brain\n", policy.read_text())
            applied = run(policy, "--apply", "--authorized-root", root)
            self.assertEqual(0, applied.returncode, applied.stderr)
            updated = policy.read_text()
            self.assertTrue(updated.startswith(CANONICAL.rstrip("\n") + "\n"))
            self.assertEqual(1, updated.count("Project brain: /tmp/existing-brain"))
            self.assertNotIn("parent fingerprints", updated)
            self.assertEqual(0, run(policy, "--apply", "--authorized-root", root).returncode)
            self.assertEqual(updated, policy.read_text())

    def test_v5_preserves_customizations_and_refuses_unknown_edits(self):
        old = (ROOT/"brain-init/references/legacy-CLAUDE.local.v5.md").read_text()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            policy = root/"CLAUDE.local.md"
            suffix = "Project brain: /shared/.brain\n\n## Project-specific instructions\nKeep me.\n"
            policy.write_text(old + suffix)
            self.assertIn("PREVIEW", run(policy).stdout)
            self.assertEqual(old + suffix, policy.read_text())
            self.assertEqual(0, run(policy, "--apply", "--authorized-root", root).returncode)
            self.assertTrue(policy.read_text().endswith(suffix))
            self.assertIn("CURRENT", run(policy).stdout)
            customized = old.replace("The user", "Special user", 1)
            policy.write_text(customized)
            self.assertEqual(2, run(policy, "--apply", "--authorized-root", root).returncode)
            self.assertEqual(customized, policy.read_text())

    def test_pre_rehearsal_policy_migrates(self):
        old = (ROOT / "brain-init/references/legacy-CLAUDE.local.pre-rehearsal.md").read_text()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            policy = root / "CLAUDE.local.md"
            policy.write_text(old + "Project brain: /tmp/existing-brain\n")
            self.assertEqual(0, run(policy).returncode)
            self.assertEqual(old + "Project brain: /tmp/existing-brain\n", policy.read_text())
            self.assertEqual(0, run(policy, "--apply", "--authorized-root", root).returncode)
            self.assertIn("Automatic context rehearsal (v6)", policy.read_text())
            self.assertEqual(1, policy.read_text().count("Project brain: /tmp/existing-brain"))

    def test_pre_shared_policy_migrates(self):
        old = (ROOT / "brain-init/references/legacy-CLAUDE.local.pre-shared.md").read_text()
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            policy = root / "CLAUDE.local.md"
            policy.write_text(old + "Project brain: /tmp/existing-brain\n")
            self.assertEqual(0, run(policy, "--apply", "--authorized-root", root).returncode)
            self.assertIn("brain-tool resolve", policy.read_text())
            self.assertIn("Project brain: /tmp/existing-brain", policy.read_text())

    def test_pre_handoff_policy_preserves_location_and_custom_instructions(self):
        old = (ROOT / "brain-init/references/legacy-CLAUDE.local.pre-handoff.md").read_text()
        suffix = "Project brain: /tmp/shared brain\n\n## Project-specific instructions\nKeep this.\n"
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            policy = root / "CLAUDE.local.md"
            policy.write_text(old + suffix)
            self.assertIn("PREVIEW", run(policy).stdout)
            self.assertEqual(old + suffix, policy.read_text())
            result = run(policy, "--apply", "--authorized-root", root)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual(CANONICAL + suffix, policy.read_text())
            self.assertIn("CURRENT", run(policy).stdout)

    def test_separate_custom_instructions_survive(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            policy = root / "CLAUDE.local.md"
            extra = "\n## Project-specific instructions\n\nNever modify generated output.\n"
            policy.write_text(LEGACY + "Project brain: /tmp/project\n" + extra)
            result = run(policy, "--apply", "--authorized-root", root)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertIn(extra.strip(), policy.read_text())
            self.assertEqual(1, policy.read_text().count("Project brain: /tmp/project"))
            self.assertTrue(policy.read_text().startswith(CANONICAL.rstrip("\n") + "\n"))

    def test_modified_managed_policy_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            policy = root / "CLAUDE.local.md"
            custom = LEGACY.replace("The user owns consequential product", "Custom override: The user owns consequential product")
            policy.write_text(custom)
            result = run(policy, "--apply", "--authorized-root", root)
            self.assertEqual(2, result.returncode)
            self.assertIn("REVIEW REQUIRED", result.stdout)
            self.assertEqual(custom, policy.read_text())

    def test_unrelated_or_ambiguous_policy_is_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for text in ("# Local project instructions\nKeep this rule.\n",
                         LEGACY + "\n## Unknown section\nDo not delete.\n",
                         LEGACY + "Project brain: /tmp/one\nProject brain: /tmp/two\n"):
                policy = root / "CLAUDE.local.md"
                policy.write_text(text)
                self.assertEqual(2, run(policy, "--apply", "--authorized-root", root).returncode)
                self.assertEqual(text, policy.read_text())

    def test_write_requires_authorized_root(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            policy = root / "CLAUDE.local.md"
            policy.write_text(LEGACY)
            self.assertNotEqual(0, run(policy, "--apply").returncode)
            self.assertNotEqual(0, run(policy, "--apply", "--authorized-root", root / "other").returncode)
            self.assertEqual(LEGACY, policy.read_text())


if __name__ == "__main__":
    unittest.main()
