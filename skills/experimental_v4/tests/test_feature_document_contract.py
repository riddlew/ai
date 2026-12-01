"""Static hierarchy-contract tests; no agent behavior is asserted."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "brain-init" / "scripts" / "validate_feature_docs.py"
spec = importlib.util.spec_from_file_location("feature_validator", SCRIPT)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

LEVELS = {
    "brief": "01-brief",
    "specification": "02-specifications",
    "component": "03-components",
    "implementation-plan": "04-implementation-plans",
    "task": "05-tasks",
}


class FeatureDocumentContract(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.feature = Path(self.temp.name) / "features" / "001-start-machine"
        self.feature.mkdir(parents=True)
        self.write("BRF-001", "brief")
        self.write("SPEC-001", "specification", parents=["BRF-001"],
                   body="# Spec\n\n## Requirements\n- REQ-001: StartMachine is accepted\n- REQ-002: Invalid requests are rejected")
        self.write("CMP-001", "component", parents=["SPEC-001"],
                   requirements=["SPEC-001#REQ-001", "SPEC-001#REQ-002"])
        self.write("PLAN-001", "implementation-plan", parents=["CMP-001"],
                   requirements=["SPEC-001#REQ-001", "SPEC-001#REQ-002"])
        self.write("TASK-001", "task", parents=["PLAN-001"],
                   requirements=["SPEC-001#REQ-001", "SPEC-001#REQ-002"])

    def write(self, doc_id, kind, parents=None, requirements=None, depends_on=None,
              status="approved", body="# Example"):
        def yaml_list(values):
            return "[" + ", ".join(values or []) + "]"
        parent_hashes = []
        for parent in parents or []:
            for parent_kind, directory in LEVELS.items():
                parent_file = self.feature / directory / f"{parent}.md"
                if parent_file.exists():
                    parent_hashes.append(f"{parent}@{validator.git_blob_sha(parent_file)}")
                    break
        content = (f"---\nid: {doc_id}\nkind: {kind}\nstatus: {status}\n"
                   f"parents: {yaml_list(parents)}\n"
                   f"requirements: {yaml_list(requirements)}\n"
                   f"depends_on: {yaml_list(depends_on)}\n"
                   f"parent_hashes: {yaml_list(parent_hashes)}\n---\n{body}\n")
        directory = self.feature / LEVELS[kind]
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{doc_id}.md"
        path.write_text(content, encoding="utf-8")
        return path

    def test_valid_full_hierarchy_and_coverage(self):
        self.assertEqual([], validator.validate_feature(self.feature, True))

    def test_broken_parent_is_rejected(self):
        self.write("TASK-002", "task", parents=["PLAN-999"])
        self.assertIn("unknown parent PLAN-999", "\n".join(validator.validate_feature(self.feature)))

    def test_wrong_level_parent_is_rejected(self):
        self.write("TASK-002", "task", parents=["TASK-001"])
        self.assertIn("must be from an earlier level",
                      "\n".join(validator.validate_feature(self.feature)))

    def test_dependency_cycle_is_rejected(self):
        self.write("TASK-001", "task", parents=["PLAN-001"], depends_on=["TASK-002"])
        self.write("TASK-002", "task", parents=["PLAN-001"], depends_on=["TASK-001"])
        self.assertIn("cycle", "\n".join(validator.validate_feature(self.feature)))

    def test_unknown_requirement_is_rejected(self):
        self.write("TASK-002", "task", parents=["PLAN-001"],
                   requirements=["SPEC-001#REQ-999"])
        self.assertIn("unknown requirement SPEC-001#REQ-999",
                      "\n".join(validator.validate_feature(self.feature)))

    def test_uncovered_requirement_is_rejected_when_checking_coverage(self):
        self.write("TASK-001", "task", parents=["PLAN-001"],
                   requirements=["SPEC-001#REQ-001"])
        self.assertIn("no document covers SPEC-001#REQ-002",
                      "\n".join(validator.validate_feature(self.feature, True)))
        self.assertEqual([], validator.validate_feature(self.feature, False))

    def test_one_spec_may_skip_component_level_when_another_uses_it(self):
        self.write("SPEC-002", "specification", parents=[],
                   body="- REQ-001: Independent small change")
        self.assertEqual([], validator.validate_feature(self.feature, True))

    def test_legacy_draft_metadata_does_not_mask_missing_coverage(self):
        self.write("SPEC-002", "specification", parents=[],
                   body="- REQ-001: Another behavior")
        self.write("CMP-002", "component", parents=["SPEC-002"],
                   requirements=["SPEC-002#REQ-001"], status="draft")
        self.write("CMP-001", "component", parents=["SPEC-001"],
                   requirements=["SPEC-001#REQ-001"])
        errors = "\n".join(validator.validate_feature(self.feature, True))
        self.assertIn("no document covers SPEC-001#REQ-002", errors)
        self.assertNotIn("no approved document covers SPEC-002#REQ-001", errors)

    def test_skipped_middle_levels_are_allowed(self):
        for level in ("03-components", "04-implementation-plans"):
            for path in (self.feature / level).glob("*.md"):
                path.unlink()
        self.write("TASK-001", "task", parents=["SPEC-001"],
                   requirements=["SPEC-001#REQ-001", "SPEC-001#REQ-002"])
        self.assertEqual([], validator.validate_feature(self.feature, True))

    def test_independent_spec_is_allowed_alongside_unrelated_brief(self):
        self.write("SPEC-002", "specification", parents=[],
                   body="- REQ-001: Independently authorized behavior")
        self.assertEqual([], validator.validate_feature(self.feature, False))

    def test_requirement_bearing_component_needs_governing_parent(self):
        self.write("CMP-002", "component", parents=[],
                   requirements=["SPEC-001#REQ-001"])
        errors = "\n".join(validator.validate_feature(self.feature))
        self.assertIn("requirements need at least one governing parent", errors)

    def test_legacy_status_does_not_block_child(self):
        self.write("PLAN-001", "implementation-plan", parents=["CMP-001"],
                   requirements=["SPEC-001#REQ-001", "SPEC-001#REQ-002"],
                   status="needs-revision")
        self.assertEqual([], validator.validate_feature(self.feature))

    def test_requirement_must_be_in_parent_scope(self):
        self.write("CMP-001", "component", parents=["SPEC-001"],
                   requirements=["SPEC-001#REQ-001"])
        self.assertIn("not supported by a parent",
                      "\n".join(validator.validate_feature(self.feature)))

    def test_duplicate_spec_requirements_are_rejected(self):
        self.write("SPEC-001", "specification", parents=["BRF-001"],
                   body="- REQ-001: First rule\n- REQ-001: Conflicting rule")
        self.assertIn("duplicate declared requirement ID",
                      "\n".join(validator.validate_feature(self.feature)))

    def test_legacy_draft_metadata_does_not_suppress_complete_coverage(self):
        self.write("CMP-001", "component", parents=["SPEC-001"],
                   requirements=["SPEC-001#REQ-001"])
        self.write("CMP-002", "component", parents=["SPEC-001"],
                   requirements=["SPEC-001#REQ-002"], status="draft")
        errors = validator.validate_feature(self.feature, True)
        self.assertFalse(any("no document covers" in error for error in errors))
        self.assertTrue(all("not supported by a parent" in error for error in errors))

    def test_absent_features_directory_is_valid_empty_brain(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual([], validator.validate_features(Path(tmp) / ".brain" / "features", True))

    def test_non_directory_features_path_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "features"
            file.write_text("not a directory")
            self.assertIn("expected directory", "\n".join(validator.validate_features(file)))

    def test_legacy_draft_dependency_is_valid(self):
        self.write("TASK-002", "task", parents=["PLAN-001"],
                   requirements=["SPEC-001#REQ-001"], status="draft")
        self.write("TASK-001", "task", parents=["PLAN-001"],
                   requirements=["SPEC-001#REQ-001", "SPEC-001#REQ-002"],
                   depends_on=["TASK-002"])
        self.assertEqual([], validator.validate_feature(self.feature))

    def test_legacy_parent_fingerprint_is_inert_after_revision(self):
        spec = self.feature / "02-specifications" / "SPEC-001.md"
        spec.write_text(spec.read_text() + "\nAn approved behavior changed.\n")
        errors = "\n".join(validator.validate_feature(self.feature))
        self.assertEqual("", errors)

    def test_legacy_parent_hash_field_is_inert(self):
        path = self.feature / "03-components" / "CMP-001.md"
        content = path.read_text()
        content = content.replace("parent_hashes: [SPEC-001@", "parent_hashes: [INVALID@")
        path.write_text(content)
        errors = "\\n".join(validator.validate_feature(self.feature))
        self.assertEqual("", errors)

    def test_hash_helper_reports_current_parent(self):
        child = self.feature / "03-components" / "CMP-001.md"
        self.assertEqual(
            [f"SPEC-001@{validator.git_blob_sha(self.feature / '02-specifications' / 'SPEC-001.md')}"],
            validator.describe_parent_hashes(child),
        )

    def test_non_sequence_yaml_is_rejected(self):
        path = self.feature / "05-tasks" / "TASK-001.md"
        path.write_text(path.read_text().replace("parents: [PLAN-001]", "parents: PLAN-001"))
        self.assertIn("sequence values must use", "\n".join(validator.validate_feature(self.feature)))

    def test_block_yaml_list_is_supported(self):
        path = self.feature / "05-tasks" / "TASK-001.md"
        content = path.read_text().replace("parents: [PLAN-001]",
                                             "parents:\n  - PLAN-001")
        path.write_text(content)
        self.assertEqual([], validator.validate_feature(self.feature))


    def test_new_documents_without_status_or_hash_are_valid(self):
        for folder in LEVELS.values():
            for path in (self.feature / folder).glob("*.md"):
                data = path.read_text()
                data = "\n".join(
                    line for line in data.splitlines()
                    if not line.startswith(("status:", "parent_hashes:"))
                ) + "\n"
                path.write_text(data)
        self.assertEqual([], validator.validate_feature(self.feature, True))

    def test_independent_plan_without_parent_is_valid(self):
        self.write("PLAN-002", "implementation-plan", parents=[], requirements=[])
        self.assertEqual([], validator.validate_feature(self.feature))

    def test_conflicting_focused_amendments_are_rejected(self):
        original = self.write("PLAN-002", "implementation-plan",
                              body="- dispatch-strategy: synchronous")
        for number in (3, 4):
            path = self.write(f"PLAN-{number:03}", "implementation-plan")
            content = path.read_text()
            content = content.replace("depends_on: []",
                "depends_on: []\namends: [PLAN-002]\nsupersedes: [PLAN-002#dispatch-strategy]")
            path.write_text(content)
        self.assertIn("conflicting supersession",
                      "\n".join(validator.validate_feature(self.feature)))

    def test_amendment_can_supersede_markdown_heading(self):
        original = self.write("PLAN-002", "implementation-plan",
                              body="# Architecture\n\n## Dispatch Strategy\n\nKeep owner in Session.")
        amended = self.write("PLAN-003", "implementation-plan",
                             body="# New dispatch rule")
        amended.write_text(amended.read_text().replace(
            "depends_on: []", "depends_on: []\namends: [PLAN-002]\nsupersedes: [PLAN-002#dispatch-strategy]"))
        self.assertEqual([], validator.validate_feature(self.feature))

    def test_supersession_heading_must_match_exact_anchor(self):
        self.write("PLAN-002", "implementation-plan",
                   body="## Dispatch Strategy Extension")
        amended = self.write("PLAN-003", "implementation-plan")
        amended.write_text(amended.read_text().replace(
            "depends_on: []",
            "depends_on: []\namends: [PLAN-002]\nsupersedes: [PLAN-002#dispatch-strategy]"))
        self.assertIn("superseded anchor not found",
                      "\n".join(validator.validate_feature(self.feature)))

    def test_supersession_requires_a_real_anchor(self):
        self.write("PLAN-002", "implementation-plan",
                   body="- dispatch-strategy: synchronous")
        path = self.write("PLAN-003", "implementation-plan")
        path.write_text(path.read_text().replace("depends_on: []",
            "depends_on: []\namends: [PLAN-002]\nsupersedes: [PLAN-002#missing-anchor]"))
        self.assertIn("superseded anchor not found",
                      "\n".join(validator.validate_feature(self.feature)))


if __name__ == "__main__":
    unittest.main()
