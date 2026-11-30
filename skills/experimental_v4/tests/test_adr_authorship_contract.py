"""Static regression contracts for ADR creation during normal Brain workflows.

These tests check instruction/ownership consistency, not agent execution.
Behavioral scenarios must separately verify an agent's actual ADR output.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ADRAuthorshipContract(unittest.TestCase):
    def test_shared_contract_sets_material_eligibility_without_reversal_gate(self):
        contract = read("brain-init/references/adr-authoring.md").lower()
        for required in (
            "established", "credible alternatives", "future maintainer",
            "reversal difficulty is", "not** a prerequisite", "skip", "trivial",
            "without asking a separate", "no separate", "not established",
        ):
            self.assertIn(required, contract)
        self.assertNotIn("reversing it would need meaningful coordination", contract)

    def test_both_producers_can_author_in_normal_flow(self):
        for skill in ("brain-brainstorm", "brain-write-plans"):
            with self.subTest(skill=skill):
                primary = read(f"{skill}/SKILL.md")
                self.assertIn("adr-authoring.md", primary)
                self.assertIn(".brain/adrs/NNNN-", primary)
                self.assertIn("brain-update", primary)
                self.assertIn("consequential", primary.lower())
        self.assertIn("brain-write-plans", read("brain-brainstorm/references/brainstorm-details.md"))
        self.assertIn("brain-init/references/adr-authoring.md", read("brain-write-plans/references/planning-details.md"))

    def test_adr_ids_dedup_supersession_and_branch_scope(self):
        contract = read("brain-init/references/adr-authoring.md")
        for required in (
            "NNNN-<slug>.md", "four-digit", "next unused",
            "existing", "never duplicates", "Supersedes:",
            "unchanged", "branch", "not yet implemented",
            "authorized", "write", "parents:",
        ):
            self.assertIn(required, contract)
        for section in ("Context", "Decision", "Alternatives",
                        "Rationale", "Consequences", "References"):
            self.assertIn("## " + section, contract)

    def test_sync_indexes_without_writing_adr_bodies(self):
        update = read("brain-update/SKILL.md")
        details = read("brain-update/references/update-details.md")
        self.assertIn("Run only on explicit user invocation", update)
        self.assertIn("Do not create or revise ADR bodies", update)
        self.assertIn("indexes ADRs but does not author", read("brain-init/references/CLAUDE.local.md"))
        self.assertIn("Never create a new ADR", details)
        self.assertIn("mark the **index row**", details)
        self.assertIn("09_user_decisions.md", details)
        self.assertNotIn("significant hard-to-reverse alternatives as ADRs", update)

    def test_shared_policy_and_feature_contract_preserve_owners(self):
        policy = read("brain-init/references/CLAUDE.local.md")
        feature = read("brain-init/references/feature-document-contract.md")
        self.assertIn("both may author `.brain/adrs/`", policy.lower())
        self.assertIn("| `.brain/adrs/` | `brain-brainstorm` or `brain-write-plans`", feature)
        self.assertIn("never in `parents:`", feature)
        self.assertIn("`brain-update`", feature)
        self.assertIn("`execution.md`", policy)
        self.assertIn("without a spec, plan, tasks or prior brainstorm", policy.lower())

    def test_bundled_guides_and_retired_name_references(self):
        readme = read("brain-init/references/README.md")
        usage = read("brain-init/references/USAGE.md")
        self.assertIn("adr-authoring.md", readme)
        self.assertIn("adr-authoring.md", usage)
        self.assertIn("**20 Claude Code skills**", readme)
        for path in (
            "brain-brainstorm/references/brainstorm-details.md",
            "brain-init/references/start-machine-example.md",
        ):
            for retired in ("brain-write-spec", "brain-design-implementation"):
                self.assertNotIn(retired, read(path))
        self.assertIn(".brain/adrs/", usage)


if __name__ == "__main__":
    unittest.main()
