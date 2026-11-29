"""Operational-depth regressions for the in-place experimental_v4 simplification.

These are static policy/packaging checks, not live Claude model evaluations.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def content(path):
    return (ROOT / path).read_text(encoding="utf-8")


class RestoredEngineeringDepth(unittest.TestCase):
    def test_implementation_retains_increments_and_recovery(self):
        skill = content("brain-implement/SKILL.md").lower()
        for term in ("true review base", "untracked", "test-first", "failure", "protocol",
                     "persistence", "concurrency", "compatibility", "regression", "resume"):
            with self.subTest(term=term):
                self.assertIn(term, skill)
        self.assertIn("no spec, plan, task list", skill)

    def test_update_retains_exact_source_provenance_without_automatic_sync(self):
        skill = content("brain-update/SKILL.md").lower()
        for term in ("last synced", "pending/<branch>", "source", "endianness",
                     "uncommitted", "stale", "sections", "explicit"):
            with self.subTest(term=term):
                self.assertIn(term, skill)
        self.assertIn("disable-model-invocation: true", skill)
        self.assertIn("run **only when the user explicitly invokes", skill)

    def test_review_and_design_keep_specialized_coverage(self):
        refs = {
            "brain-review-code/references/code-review-details.md":
                ("correctness", "requirement", "repository", "untracked", "failure"),
            "brain-review-security/references/security-review-details.md":
                ("trust", "authorization", "secrets", "threat", "mitigation"),
            "brain-write-spec/references/spec-details.md":
                ("invariants", "examples", "verification", "requirements"),
            "brain-design-implementation/references/blueprint-details.md":
                ("owners", "compatibility", "interfaces", "verification"),
        }
        for path, terms in refs.items():
            actual = content(path).lower()
            for term in terms:
                with self.subTest(path=path, term=term):
                    self.assertIn(term, actual)

    def test_no_legacy_routing_or_unconditional_report_gate(self):
        next_skill = content("brain-next/SKILL.md")
        self.assertIn("not the next document in a fixed pipeline", next_skill)
        self.assertNotIn("Prefer `brain-brainstorm` (if unresolved) →", next_skill)
        arch = content("brain-review-architecture/SKILL.md")
        self.assertNotIn("save a report by default", arch)
        update = content("brain-update/references/update-details.md")
        self.assertNotIn("then invoke this skill", update)
        self.assertNotIn("mandatory full-root read remains unchanged", update)

    def test_pair_mode_explicit_and_inline_default(self):
        pair = content("brain-pair-program/SKILL.md").lower()
        self.assertIn("ask once", pair)
        self.assertIn("inline execution is automatic", pair)
        self.assertIn("do not edit code", pair)
        self.assertIn("learning mode", pair)

    def test_advanced_scenarios_cover_high_risk_and_no_approval(self):
        guide = content("brain-init/references/ADVANCED-WORKFLOWS.md").lower()
        for term in ("binary protocol", "zpl", "concurrent", "security",
                     "source", "merge base", "no approval", "amends:"):
            with self.subTest(term=term):
                self.assertIn(term, guide)


if __name__ == "__main__":
    unittest.main()
