"""Static contracts for the v5 workflow. These do not run model evaluations."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DesignReviewContract(unittest.TestCase):
    def check_terms(self, path, *terms):
        content = (ROOT / path).read_text(encoding="utf-8").lower()
        for term in terms:
            with self.subTest(path=path, term=term):
                self.assertIn(term.lower(), content)

    def test_shared_authority_and_handoff(self):
        self.check_terms("brain-init/references/CLAUDE.local.md",
                         "agent messages", "cannot authorize", "active writer",
                         "cross-session handoff", "uncommitted", "user approvals",
                         "verification evidence", "next action", "no new document")

    def test_design_tradeoffs_and_independent_planning(self):
        for skill in ("brain-brainstorm", "brain-write-plans"):
            self.check_terms(f"{skill}/SKILL.md", "engineering-details.md",
                             "independent test planning", "inline")
        self.check_terms("brain-init/references/engineering-details.md",
                         "DDD", "SOLID", "design patterns", "security", "privacy",
                         "performance", "resource limits", "operational")
        self.check_terms("brain-test/SKILL.md", "independent test planning",
                         "explicit opt-in", "independent verification", "working inline")

    def test_reverification_and_pr_readiness(self):
        self.check_terms("brain-implement/SKILL.md", "independent verification",
                         "PR readiness", "affected checks")
        self.check_terms("brain-implement/references/implement-details.md",
                         "acceptance criteria", "unresolved findings", "user approvals",
                         "PR creation", "explicit authorization")
        self.check_terms("brain-test/references/testing-details.md",
                         "invalidated", "unaffected", "independent verification",
                         "configuration", "rerun", "revision")
        self.check_terms("brain-review-code/SKILL.md",
                         "independent verification", "invalidated")

    def test_review_of_brief_only_work_and_fixes(self):
        self.check_terms("brain-review-code/SKILL.md", "01-brief/brief.md",
                         "success criterion", "re-review", "specialist", "explicit user opt-in")
        self.check_terms("brain-review-code/references/code-review-details.md",
                         "01-brief/brief.md", "success criteria", "tentative",
                         "partially resolved", "unresolved", "no longer applicable",
                         "unverifiable", "regressions", "full review",
                         "privacy", "performance", "resource", "dependency changes",
                         "documentation", "DDD", "SOLID", "brain-review-security",
                         "brain-review-architecture", "testing-details.md")

    def test_guides_include_the_optional_workflow(self):
        for guide in ("README.md", "USAGE.md"):
            self.check_terms(f"brain-init/references/{guide}", "brief-only",
                             "re-review", "PR readiness", "independent test planning")
