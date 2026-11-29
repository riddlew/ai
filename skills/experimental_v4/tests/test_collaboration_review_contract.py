"""Static contracts for Brain code-review checkpoints and independent mode axes.

These tests guard instruction regressions; they do not assert live Claude behavior.
"""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


class CollaborationReviewContract(unittest.TestCase):
    def test_implement_defines_all_three_collaboration_modes(self):
        primary = read("brain-implement/SKILL.md")
        details = read("brain-implement/references/implement-details.md")
        policy = read("brain-init/references/CLAUDE.local.md")
        for text in (primary, details):
            with self.subTest(file=text[:40]):
                self.assertIn("Collaborative (default)", text)
                self.assertIn("Guided", text)
                self.assertIn("Autonomous", text)
                self.assertIn("wait for", text.lower())
                self.assertIn("explicit opt-in", text.lower())
                self.assertIn("without a spec", primary.lower())
        self.assertIn("**collaborative**", policy)
        self.assertIn("**Guided**", policy)
        self.assertIn("**autonomous**", policy)
        self.assertIn("**Inline is the default**", policy)

    def test_code_review_is_not_document_approval(self):
        primary = read("brain-implement/SKILL.md")
        details = read("brain-implement/references/implement-details.md")
        self.assertIn("**Review evidence and optional commit:**", primary)
        self.assertIn("### Review evidence and optional commit", details)
        self.assertIn("**wait before the next increment**", primary)
        self.assertIn("user has accepted the increment", details)
        self.assertIn("document approval states", primary)
        self.assertIn("Commits and staging always require explicit authorization", primary)
        self.assertIn("Final fix-pass edits also receive user review", details)
        self.assertIn("technically verified", details)
        self.assertIn("No formal document is required", details)

    def test_subagents_preserve_review_without_fixed_retries(self):
        primary = read("brain-implement/SKILL.md")
        subagent = read("brain-implement/references/subagent-driven.md")
        prompt = read("brain-implement/references/implementer-prompt.md")
        self.assertIn("explicit opt-in", primary)
        self.assertIn("7. **Collaboration checkpoint.**", subagent)
        self.assertIn("Wait for the user's code-review approval", subagent)
        self.assertIn("**autonomous** mode continue", subagent)
        self.assertIn("Evidence-driven fix loop", subagent)
        self.assertIn("never use a fixed round count", subagent)
        self.assertIn("change the diagnostic approach", prompt)
        for obsolete in ("Rounds 1-3:", "Rounds 4-5:", "After round 5.",
                         "After three failed attempts"):
            self.assertNotIn(obsolete, subagent + prompt)

    def test_pair_authorship_and_per_slice_review(self):
        pair = read("brain-pair-program/SKILL.md")
        details = read("brain-pair-program/references/pair-program-details.md")
        learning = read("brain-pair-program/references/learning-mode.md")
        policy = read("brain-init/references/CLAUDE.local.md")
        for term in ("AI-led", "developer-led", "Learning Mode"):
            self.assertIn(term, pair)
        self.assertIn("**Wait** if unspecified", pair)
        self.assertIn("ask for user review/approval or revisions and wait", pair)
        self.assertIn("wait after every incremental change", details)
        self.assertIn("does not take over editing", learning)
        self.assertIn("separate authorship choice", policy)
        self.assertIn("Default inline execution is not consent to AI-led code editing", policy)

    def test_routing_uses_pending_code_review_not_document_status(self):
        next_skill = read("brain-next/SKILL.md")
        routing = read("brain-next/references/next-routing.md")
        self.assertIn("pending collaborative/guided code review", next_skill)
        self.assertIn("pending collaborative/guided implementation code-review checkpoint", routing)
        self.assertIn("document approval metadata does not", routing)
        self.assertIn("actual Git/test evidence", routing)
        self.assertIn("read-only", next_skill.lower())

    def test_manual_sync_keeps_full_root_consistency(self):
        update = read("brain-update/SKILL.md")
        detail = read("brain-update/references/update-details.md")
        policy = read("brain-init/references/CLAUDE.local.md")
        self.assertIn("disable-model-invocation: true", update)
        self.assertIn("Read every project-knowledge root file", update)
        self.assertIn("Read **every project-knowledge root file and index**", detail)
        self.assertIn("reads every project-knowledge root file", policy)
        self.assertIn("no other Brain skill invokes this automatically", update)


if __name__ == "__main__":
    unittest.main()
