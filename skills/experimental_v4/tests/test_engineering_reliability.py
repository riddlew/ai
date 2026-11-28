"""Regression checks for v4 engineering depth without v4 approval ceremony.

Static contract tests complement, but do not replace, live Claude skill evaluations.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")

class EngineeringReliabilityContract(unittest.TestCase):
    def test_complex_brainstorm_has_dependency_and_failure_coverage(self):
        detail = read("brain-brainstorm/references/brainstorm-details.md")
        for expected in ("dependency", "failure", "Deferred", "Established",
                         "unchanged", "authoritative", "tradeoffs"):
            with self.subTest(expected=expected):
                self.assertIn(expected.lower(), detail.lower())
        entry = read("brain-brainstorm/SKILL.md")
        self.assertIn("high-risk design", entry)

    def test_spec_and_design_preserve_traceability(self):
        spec = read("brain-write-spec/references/spec-details.md")
        plan = read("brain-design-implementation/references/blueprint-details.md")
        for token in ("REQ", "verification", "failure", "compatibility", "unchanged"):
            with self.subTest(token=token):
                self.assertIn(token.lower(), spec.lower())
                self.assertIn(token.lower(), plan.lower())
        self.assertIn("no approval metadata", plan.lower())

    def test_high_risk_implementation_covers_contracts_and_safety(self):
        doc = read("brain-implement/references/implement-details.md").lower()
        for topic in ("review base", "untracked", "authoriz", "security",
                      "persistence", "migration", "concurrency", "protocol",
                      "compatibility", "regression", "rollback", "source",
                      "unverified", "stop"):
            with self.subTest(topic=topic):
                self.assertIn(topic, doc)
        self.assertIn("complex/high-risk", doc)

    def test_code_and_security_reviews_are_evidence_driven(self):
        code = read("brain-review-code/references/code-review-details.md").lower()
        sec = read("brain-review-security/references/security-review-details.md").lower()
        for topic in ("merge", "untracked", "correctness", "requirement",
                      "caller", "concurrency", "counterevidence", "severity"):
            with self.subTest(topic=topic):
                self.assertIn(topic, code)
        for topic in ("trust boundary", "authorization", "tenant", "secrets",
                      "exploit", "disproof", "residual", "mitigation"):
            with self.subTest(topic=topic):
                self.assertIn(topic, sec)

    def test_source_ingestion_keeps_original_and_branch_provenance(self):
        update = read("brain-update/references/update-details.md").lower()
        for topic in ("source", "exact", "version", "section", "partial",
                      "unverified", "stale", "endianness", "pending",
                      "committed", "uncommitted", "last synced"):
            with self.subTest(topic=topic):
                self.assertIn(topic, update)

    def test_pair_mode_explicit_but_inline_default(self):
        pair = read("brain-pair-program/SKILL.md").lower()
        policy = read("brain-init/references/CLAUDE.local.md").lower()
        self.assertIn("ask once", pair)
        self.assertIn("ask once", policy)
        self.assertIn("inline", pair)
        self.assertIn("developer-led", pair)
        self.assertIn("learning mode", pair)
        learning = read("brain-pair-program/references/learning-mode.md").lower()
        self.assertIn("never edits application code", learning)

    def test_diagnose_does_not_resurrect_fixed_retries_or_auto_update(self):
        detail = read("brain-diagnose/references/diagnose-details.md").lower()
        self.assertNotIn("three-failed-fixes", detail)
        self.assertNotIn("then invoke `brain-update`", detail)
        self.assertIn("never automatically invoke", detail)
        self.assertIn("do not impose a fixed retry count", detail)

    def test_existing_tests_and_no_approval_machinery(self):
        policy = read("brain-init/references/CLAUDE.local.md").lower()
        impl = read("brain-implement/SKILL.md").lower()
        self.assertIn("no skill automatically invokes", policy)
        self.assertIn("no spec, plan, task list", impl)
        self.assertIn("inline is default", impl)
        self.assertIn("explicit", impl)
        self.assertIn("without routine approvals", impl.split("---")[1])
        for ref in ("brain-implement/references/implement-details.md",
                    "brain-write-spec/references/spec-details.md",
                    "brain-design-implementation/references/blueprint-details.md"):
            self.assertNotIn("status: approved", read(ref).lower())

if __name__ == "__main__":
    unittest.main()
