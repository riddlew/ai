"""Contracts for concise primary skill instructions and preserved on-demand detail.

These check packaging and critical instructions; they are not agent behavior tests.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(p for p in ROOT.glob("*/SKILL.md") if p.parent.name != "orca-coordination")
# The standalone Claude commit command has no detail reference or Brain next-step block.
WORKFLOW_SKILLS = [p for p in SKILLS if p.parent.name != "commit-msg"]
POLICY = ROOT / "brain-init/references/CLAUDE.local.md"


class SimplificationContract(unittest.TestCase):
    def test_every_entrypoint_has_a_valid_purpose_and_on_demand_details(self):
        self.assertEqual(24, len(SKILLS))
        for skill in WORKFLOW_SKILLS:
            with self.subTest(skill=skill.parent.name):
                content = skill.read_text(encoding="utf-8")
                self.assertTrue(content.startswith("---\nname: "))
                self.assertIn("\n---\n", content)
                self.assertIn("# ", content)
                self.assertIn("references/", content)
                self.assertNotIn("read **all** root", content.lower())
                self.assertNotIn("brain-context plan", content)
        # No byte-size cap: high-risk engineering procedures must not be deleted
        # for an arbitrary entrypoint token budget.

    def test_execution_mode_requires_explicit_choice_including_reviews(self):
        policy = POLICY.read_text(encoding="utf-8")
        code = (ROOT / "brain-review-code/SKILL.md").read_text()
        pair = (ROOT / "brain-pair-program/SKILL.md").read_text()
        self.assertIn("Inline is the default", policy)
        self.assertIn("Automatic read-only context rehearsal is the sole exception to explicit subagent opt-in", policy)
        self.assertIn("implementation, independent review, behavioral skill testing and all other delegation require explicit opt-in", policy)
        self.assertIn("Default to inline", code)
        self.assertIn("Independent review subagents require explicit user opt-in", code)
        self.assertIn("must not generate findings", code)
        self.assertIn("implementation and review subagents require explicit user request", pair)
        self.assertIn("Pair mode", pair)
        self.assertIn("ask:", pair.lower())

    def test_cross_cutting_safety_is_visible_in_primary_instructions(self):
        policy = POLICY.read_text(encoding="utf-8")
        implement = (ROOT / "brain-implement/SKILL.md").read_text()
        update = (ROOT / "brain-update/SKILL.md").read_text()
        spec = (ROOT / "brain-write-plans/SKILL.md").read_text()
        for term in ("Worktrees and brain writes", "authorized filesystem boundaries",
                     "pending/<branch>.md", "consequential", "read more", "context-map.tsv"):
            self.assertIn(term.lower(), policy.lower())
        for term in ("review base", "do not copy brain", "tests", "execution.md", "brain-update"):
            self.assertIn(term.lower(), implement.lower())
        for term in ("explicit user invocation", "pending/<branch>.md", "Last synced"):
            self.assertIn(term.lower(), update.lower())
        self.assertIn("preserve existing requirement and example ids", spec.lower())
        self.assertNotIn("status: needs-revision", spec)

    def test_context_discovery_is_not_a_scope_exclusion_or_map_gate(self):
        policy = POLICY.read_text(encoding="utf-8")
        guidance = (ROOT / "brain-init/references/safe-context-loading.md").read_text()
        details = (ROOT / "brain-init/references/safe-context-map-protocol.md").read_text()
        self.assertIn("optional discovery accelerators", policy)
        self.assertIn("not a gate or an exclusion list", policy)
        self.assertIn("Read matching documents and their references", policy)
        self.assertIn("read more", policy.lower())
        self.assertIn("not mandatory", guidance)
        self.assertIn("original sources", guidance)
        self.assertIn("context-map.tsv", details)
        for ext in ("brain-context.py", "brain-context.mjs", "brain-context.sh"):
            self.assertTrue((ROOT / "brain-init/scripts" / ext).exists())

    def test_separate_workflows_and_read_only_guards(self):
        review = (ROOT / "brain-review-merge-request/SKILL.md").read_text()
        architecture = (ROOT / "brain-review-architecture/SKILL.md").read_text()
        backlog = (ROOT / "brain-refine-backlog/SKILL.md").read_text()
        writing = (ROOT / "write-human/SKILL.md").read_text()
        tester = (ROOT / "brain-test-skill/SKILL.md").read_text()
        self.assertIn("read-only", review.lower())
        self.assertIn("standalone architecture review", architecture)
        self.assertIn("Strictly read-only", backlog)
        self.assertIn("explicit voice", writing.lower())
        self.assertIn("editing mode", writing.lower())
        self.assertIn("No test run", tester)
        init = (ROOT / "brain-init/SKILL.md").read_text()
        self.assertIn("Existing-project migration", init)
        self.assertIn("preserving project-specific instructions", init)

    def test_selected_workflow_skills_allow_automatic_invocation_without_waiving_approval(self):
        automatically_invocable = {
            "brain-write-plans", "brain-explain", "brain-pair-program", "brain-implement", "brain-test",
        }
        manual = {"brain-next", "brain-compact", "brain-retro",
                  "brain-distill-content", "brain-review-merge-request",
                  "brain-update", "brain-write-prompt", "write-human"}
        for name in sorted(automatically_invocable | manual):
            with self.subTest(skill=name):
                header = (ROOT / name / "SKILL.md").read_text().split("\n---\n", 1)[0]
                self.assertEqual(name in manual, "disable-model-invocation: true" in header)
        implement = (ROOT / "brain-implement/SKILL.md").read_text()
        self.assertIn("Automatic skill invocation is not authorization", implement)
        self.assertIn("only on an explicit implementation request", implement)

    def test_all_skills_provide_a_non_executing_next_step(self):
        for skill in WORKFLOW_SKILLS:
            with self.subTest(skill=skill.parent.name):
                content = skill.read_text(encoding="utf-8")
                self.assertEqual(1, content.count("**Recommended next step:**"))
                recommendation = content.split("**Recommended next step:**", 1)[1]
                for required in ("final user-facing reply", "If blocked",
                                 "if complete", "not authorization",
                                 "outside copy-ready deliverables"):
                    self.assertIn(required, recommendation)
        writing = (ROOT / "write-human/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("without inserting commentary into it", writing)

    def model_rows(self, readme):
        heading = "## Model tiers and recommended models and effort\n"
        self.assertEqual(1, readme.count(heading))
        section = readme.split(heading, 1)[1]
        return re.findall(
            r"^\| `/([a-z][a-z0-9-]+)` \| \*\*(Sonnet|Opus|Haiku)\*\* \| `(default|medium|high|xhigh)` \| .+ \|$",
            section.split("\n### ", 1)[0], re.M)

    def test_readme_covers_every_installed_skill(self):
        guides = ROOT / "brain-init/references"
        readme = (guides / "README.md").read_text(encoding="utf-8")
        names = [skill.parent.name for skill in SKILLS]
        self.assertIn(f"**{len(names)} Claude Code skills**", readme)
        rows = self.model_rows(readme)
        self.assertCountEqual([name for name, _, _ in rows], names)
        self.assertIn(("commit-msg", "Haiku", "default"), rows)

        catalog = readme.split("## Skills\n", 1)[1].split("\n## ", 1)[0]
        self.assertCountEqual(re.findall(r"^\| `([a-z][a-z0-9-]+)`", catalog, re.M), names)

    def test_usage_examples_cover_skills_and_subcommands(self):
        usage = (ROOT / "brain-init/references/USAGE.md").read_text(encoding="utf-8")
        names = {skill.parent.name for skill in SKILLS}
        examples = usage.split("## Command examples\n", 1)[1].split("\n## ", 1)[0]
        commands = re.findall(r"^\| `/([^`]+)` \| .+ \|$", examples, re.M)
        self.assertEqual({cmd.split()[0] for cmd in commands}, names)
        self.assertTrue(any(cmd.startswith("brain-next ") and "--reconcile" in cmd for cmd in commands))
        self.assertTrue(any(cmd.startswith("brain-compact ") and "--preview-only" in cmd for cmd in commands))
        for skill, actions in {
            "brain-init": ("migrate-v6",),
            "brain-board": ("create", "show", "update", "rebuild"),
            "brain-test": ("plan", "implement", "run", "assess"),
            "brain-update": ("ingest", "verify", "audit", "prune"),
        }.items():
            for action in actions:
                with self.subTest(skill=skill, action=action):
                    self.assertTrue(any(cmd.split()[:2] == [skill, action] for cmd in commands))

    def test_usage_step_models_match_readme_tiers(self):
        readme = (ROOT / "brain-init/references/README.md").read_text(encoding="utf-8")
        tiers = {name: (model, effort) for name, model, effort in self.model_rows(readme)}
        usage = (ROOT / "brain-init/references/USAGE.md").read_text(encoding="utf-8")
        steps = re.findall(r"(?m)^## Step \d+:.*$", usage)
        self.assertEqual(26, len(steps), "Documented steps must remain model-annotated")
        lines = usage.splitlines()
        for i, line in enumerate(lines):
            if not re.match(r"^## Step \d+:", line):
                continue
            with self.subTest(step=line):
                following = next((value for value in lines[i + 1:] if value.strip()), "")
                self.assertTrue(following.startswith("**Model (main session):**") or
                                following.startswith("**Models (main session):**"), line)
        annotations = [line for line in lines
                       if line.startswith(("**Model (main session):**",
                                           "**Models (main session):**"))]
        self.assertGreaterEqual(len(annotations), len(steps))
        checked = 0
        for annotation in annotations:
            if "No skill-specific tier for reviewing source material" in annotation:
                continue
            entries = re.findall(r"\*\*(Sonnet|Opus|Haiku)\*\* \(`(default|medium|high|xhigh)`, `([a-z][a-z0-9-]+)`\)", annotation)
            self.assertTrue(entries, f"Missing model/effort/skill annotation: {annotation}")
            for tier, effort, skill in entries:
                with self.subTest(skill=skill, tier=tier, effort=effort):
                    self.assertIn(skill, tiers)
                    self.assertEqual(tiers[skill], (tier, effort))
                checked += 1
        self.assertGreaterEqual(checked, 25, "Verify examples and session model/effort labels")

    def test_usage_covers_mid_implementation_revisions(self):
        usage = (ROOT / "brain-init/references/USAGE.md").read_text(encoding="utf-8")
        scenario = usage.split("# Scenario 7 — Change established behavior during implementation", 1)[1]
        scenario = scenario.split("# Quick workflow reference", 1)[0]
        for skill in ("brain-write-plans", "brain-implement"):
            self.assertIn(skill, scenario)
        self.assertIn("preserve unaffected", scenario.lower())
        self.assertIn("Do not edit production code", scenario)

    def test_renamed_skills_and_guides_are_consistent(self):
        renames = {
            "brain-blueprint": "brain-write-plans",
            "brain-decompose": "brain-write-plans",
        }
        for old, new in renames.items():
            with self.subTest(skill=new):
                self.assertFalse((ROOT / old).exists())
                skill = (ROOT / new / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("name: " + new + "\n", skill)
        for path in (
            ROOT / "brain-init/references/README.md",
            ROOT / "brain-init/references/USAGE.md",
            ROOT / "brain-init/references/CLAUDE.local.md",
            ROOT / "brain-init/references/feature-document-contract.md",
        ):
            content = path.read_text(encoding="utf-8")
            for old, new in renames.items():
                if path.name != "README.md":
                    self.assertIsNone(re.search(r"(?<![A-Za-z0-9_-])" + re.escape(old) + r"(?![A-Za-z0-9_-])", content), str(path))
                self.assertIn(new, content, str(path))
        readme = (ROOT / "brain-init/references/README.md").read_text(encoding="utf-8")
        self.assertIn("remove the retired `brain-write-spec/`", readme)
        for name in (
            "brain-write-plans", "brain-explain", "brain-implement",
        ):
            self.assertNotIn("`" + name + "` **(manual)**", readme)

    def test_policy_authorization_discovery_and_authority_boundaries(self):
        policy = POLICY.read_text()
        for term in ("An explicit request to implement authorizes code changes",
                     "Automatic skill invocation", "Read matching documents and their references",
                     "other root documents relevant to the task", "**Authority boundaries:**",
                     "binding implementation plans", "never enter `.notes/`"):
            self.assertIn(term.lower(), policy.lower())
        self.assertIn("without a spec, plan, tasks or prior brainstorm", policy.lower())
        self.assertIn("brain-write-plans",
                      (ROOT / "brain-init/references/engineering-details.md").read_text())

    def test_next_routing_is_context_sensitive_without_document_approval(self):
        skill = (ROOT / "brain-next/SKILL.md").read_text()
        routing = (ROOT / "brain-next/references/next-routing.md").read_text()
        for text in (skill, routing):
            self.assertIn("complex/high-risk", text.lower())
            self.assertIn("direct `brain-implement`", text)
            self.assertIn("optional", text.lower())
            self.assertIn("existing", text.lower())
            self.assertNotIn("Required reapprovals remain", text)
            self.assertNotIn("waiting for each required user approval", text)
        self.assertIn("Pending collaborative/guided", skill)
        self.assertIn("requires an explicit user request", skill.lower())
        self.assertIn("Default mode is read-only", skill)
        self.assertIn("without a plan", routing.lower() if "without a plan" in routing.lower() else skill.lower())
        self.assertEqual(1, skill.split("\n---\n", 1)[0].count("disable-model-invocation: true"))

    def test_single_reconciliation_routes_owners_without_approval_loops(self):
        primary = (ROOT / "brain-next/SKILL.md").read_text()
        details = (ROOT / "brain-next/references/next-routing.md").read_text()
        for phrase in ("Default mode is read-only", "per-document or per-stage approval prompts",
                       "minimal affected", "sequentially", "actual Markdown artifact",
                       "subsequent owners were *not* executed", "one bounded reconciliation"):
            self.assertIn(phrase.lower(), primary.lower())
        self.assertIn("**Single-request reconciliation sequence:**", details)
        self.assertIn("Never auto-call `brain-update`", details)
        self.assertIn("Omit any absent optional stage", details)
        self.assertIn("next implementation is a separately authorized request", details.lower())
        self.assertNotIn("reapprove their own documents", primary)

    def test_next_skill_is_read_only_by_default_and_routes_optional_revisions(self):
        skill = (ROOT / "brain-next/SKILL.md").read_text()
        details = (ROOT / "brain-next/references/next-routing.md").read_text()
        for term in ("name: brain-next", "disable-model-invocation: true",
                     "Default mode is read-only", "brain-brainstorm", "brain-implement",
                     "brain-write-plans", "brain-update", "brain-diagnose", "brain-review-code"):
            self.assertIn(term.lower(), skill.lower())
        self.assertIn("read-only", details.lower())
        self.assertNotIn("Check document approval", skill)

    def test_next_prefers_core_workflow_with_optional_complexity_reasons(self):
        skill = (ROOT / "brain-next/SKILL.md").read_text()
        detail = (ROOT / "brain-next/references/next-routing.md").read_text()
        for term in ("brain-brainstorm", "brain-write-plans",
                     "brain-implement",
                     "optional"):
            self.assertIn(term.lower(), skill.lower())
        self.assertIn("dependencies", detail.lower())
        self.assertIn("small or settled explicitly authorized work", skill)

    def test_compact_skill_preview_ownership_and_information_preservation(self):
        skill = (ROOT / "brain-compact/SKILL.md").read_text().lower()
        details = (ROOT / "brain-compact/references/compact-details.md").read_text().lower()
        for term in ("disable-model-invocation: true", "--preview-only",
                     "does not write producer-owned files", "explicit user approval",
                     ".brain/.notes/", "brain-write-plans", "brain-update",
                     "no safe reduction"):
            self.assertIn(term, skill)
        self.assertIn("history", details)
        self.assertIn("authoritative", details)
        self.assertNotIn("affected child `parent_hashes` checks", skill)

    def test_retro_is_manual_read_only_and_conditionally_suggested(self):
        retro = (ROOT / "brain-retro/SKILL.md").read_text(encoding="utf-8")
        details = (ROOT / "brain-retro/references/retro-details.md").read_text(encoding="utf-8")
        next_skill = (ROOT / "brain-next/SKILL.md").read_text(encoding="utf-8")
        routing = (ROOT / "brain-next/references/next-routing.md").read_text(encoding="utf-8")
        implement = (ROOT / "brain-implement/SKILL.md").read_text(encoding="utf-8")
        review = (ROOT / "brain-review-code/SKILL.md").read_text(encoding="utf-8")
        update = (ROOT / "brain-update/SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "brain-init/references/README.md").read_text(encoding="utf-8")
        usage = (ROOT / "brain-init/references/USAGE.md").read_text(encoding="utf-8")
        for required in ("name: brain-retro", "disable-model-invocation: true",
                         "explicitly invoked", "read-only", "never", "at most 1–3",
                         "No justified workflow change", ".brain/.notes/",
                         "brain-update", "brain-review-code", "Recommended next step:"):
            self.assertIn(required.lower(), retro.lower())
        for required in ("evidence", "confidence", "No process change needed",
                         "past chat transcripts", "user"):
            self.assertIn(required.lower(), details.lower())
        for caller in (next_skill, routing, implement, review):
            self.assertIn("/brain-retro", caller)
            self.assertIn("optional", caller.lower())
            self.assertIn("never", caller.lower())
        self.assertNotIn("brain-retro", update)
        self.assertIn("| `/brain-retro` | **Sonnet**", readme)
        self.assertIn("`brain-retro` **(manual)**", readme)
        self.assertIn("## Review workflow friction with brain-retro", usage)
        self.assertIn("**Opus**", usage)

    def test_pair_program_preserves_existing_modes_and_checkpoints(self):
        skill = (ROOT / "brain-pair-program/SKILL.md").read_text().lower()
        detail = (ROOT / "brain-pair-program/references/pair-program-details.md").read_text().lower()
        for term in ("ai-led", "developer-led", "learning mode", "ask:",
                     "wait", "execution mode", "subagents", "actual diff",
                     "real files", "review", "execution.md", "brain-update"):
            self.assertIn(term, skill)
        self.assertIn("without a plan", detail)
        self.assertNotIn("mandatory review and revisions", skill)

    def test_pair_program_learning_mode_is_user_led_and_opt_in(self):
        skill = (ROOT / "brain-pair-program/SKILL.md").read_text().lower()
        learning = (ROOT / "brain-pair-program/references/learning-mode.md").read_text().lower()
        for term in ("ai-led", "developer-led", "learning mode", "ask:", "wait",
                     "subagents", "actual diff", "execution.md"):
            self.assertIn(term, skill)
        for term in ("never automatically edits", "user designs", "conceptual hint",
                     "full method", "debug collaboratively", "do not invent criticism"):
            self.assertIn(term, learning)

    def test_pair_program_learning_mode_teaches_without_spoilers(self):
        pair = ROOT / "brain-pair-program"
        skill = (pair / "SKILL.md").read_text().lower()
        learning = (pair / "references/learning-mode.md").read_text().lower()
        self.assertIn("proactively flag possible knowledge gaps", skill)
        for term in ("without waiting for a question", "concept", "terminology",
                     "design pattern", "if naming it would reveal the solution"):
            self.assertIn(term, learning)

    def test_pair_program_supports_informal_sessions_without_documents(self):
        skill = (ROOT / "brain-pair-program/SKILL.md").read_text().lower()
        detail = (ROOT / "brain-pair-program/references/pair-program-details.md").read_text().lower()
        for term in ("spec or implementation plan is not required", "informal coding",
                     "review-only", "does not authorize ai-led code edits",
                     "do not invent plans or task ids", "no `execution.md` is required"):
            self.assertIn(term, skill)
        for term in ("without a plan", "developer-led", "learning mode", "review-only"):
            self.assertIn(term, detail)

    def test_detailed_workflows_still_exist(self):
        pairs = {
            "brain-init": "init-details.md",
            "brain-next": "next-routing.md",
            "brain-compact": "compact-details.md",
            "brain-retro": "retro-details.md",
            "brain-pair-program": "pair-program-details.md",
            "brain-brainstorm": "brainstorm-details.md",
            "brain-write-plans": "planning-details.md",
            "brain-implement": "implement-details.md",
            "brain-update": "update-details.md",
            "brain-plan": "plan-details.md",
            "brain-review-code": "code-review-details.md",
            "brain-review-architecture": "architecture-review-details.md",
            "brain-review-security": "security-review-details.md",
            "brain-review-merge-request": "mr-review-details.md",
            "brain-diagnose": "diagnose-details.md",
            "brain-explain": "explain-details.md",
            "brain-distill-content": "distill-details.md",
            "brain-refine-backlog": "refine-details.md",
            "brain-test": "testing-details.md",
            "brain-test-skill": "skill-testing-details.md",
            "write-human": "human-writing-details.md",
        }
        for skill, name in pairs.items():
            with self.subTest(skill=skill):
                doc = ROOT / skill / "references" / name
                self.assertTrue(doc.is_file())
                self.assertGreater(len(doc.read_text(encoding="utf-8")), 500)


if __name__ == "__main__":
    unittest.main()
