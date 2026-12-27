"""Exercise the commands from the skill text on a disposable checkout."""
from pathlib import Path
import re
import shlex
from string import Template
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DocumentedCommands(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name).resolve() / "demo repo"
        self.brain = self.repo / ".brain"
        subprocess.run(["git", "init", "-q", "-b", "main", self.repo], check=True)
        subprocess.run(["git", "-c", "user.name=CI", "-c", "user.email=ci@example.org",
                        "commit", "--allow-empty", "-qm", "initial"], cwd=self.repo, check=True)
        self.values = dict(REPO_ROOT=self.repo, BRAIN_ROOT=self.brain, TRACKING="ignored",
                           MAIN_BRANCH="main", FEATURE="demo", SLUG="wire", BRANCH="feature/wire",
                           DATE="2026-01-01", EVENT="tested", DETAIL="Unit tests passed at abc123",
                           BASE_SHA=subprocess.check_output(["git", "rev-parse", "HEAD"],
                                                            cwd=self.repo, text=True).strip())

    def command(self, skill, match, ref="SKILL.md", **values):
        folder = ROOT / ("brain-" + skill)
        source = (folder / ref).read_text()
        commands = re.findall(r'`(sh "[^`]+/brain-tool" [^`]+)`', source)
        command, = [cmd for cmd in commands if match in cmd]
        inputs = dict(self.values, CLAUDE_SKILL_DIR=folder, **values)
        # Expand quoted values as single arguments. Never execute arbitrary Markdown as shell.
        argv = [Template(arg).substitute(inputs) for arg in shlex.split(command)]
        self.assertEqual(["sh", str(ROOT / "brain-init/scripts/brain-tool")],
                         [argv[0], str(Path(argv[1]).resolve())])
        self.assertNotIn("--apply", argv)
        return argv

    def execute(self, args):
        result = subprocess.run(args, cwd=self.repo, text=True, capture_output=True)
        self.assertEqual(0, result.returncode, (args, result.stderr))
        return result.stdout

    def write(self, cmd, target, root=None):
        self.assertIn("dry-run", self.execute(cmd))
        self.assertFalse(target.exists())
        self.execute([*cmd, "--apply", "--authorized-root", root or self.brain])
        self.assertTrue(target.is_file())

    def test_setup_brief_planning_validation_and_evidence(self):
        self.write(self.command("init", " init --"), self.brain / "00_index.md", self.repo)
        for skill in ("init", "update", "board"):
            self.assertIn(f"BRAIN_ROOT={self.brain}", self.execute(self.command(skill, " resolve ")))
        feature = self.brain / "features/001-demo"
        self.write(self.command("brainstorm", "--kind brief"), feature / "01-brief/brief.md")
        for kind in ("specification", "component", "plan", "task"):
            cmd = self.command("write-plans", " doc new ", KIND=kind)
            self.assertIn("dry-run", self.execute(cmd + ["--parent", "BRF-001"]))
        self.assertIn("VALID", self.execute(self.command("write-plans", " validate ") + ["--check-coverage"]))
        ref = "references/execution-commands.md"
        self.write(self.command("implement", " doc new ", ref), feature / "execution.md")
        cmd = self.command("implement", " record ", ref)
        self.assertIn("dry-run", self.execute(cmd))
        self.execute([*cmd, "--apply", "--authorized-root", self.brain])
        self.assertIn(self.values["DETAIL"], (feature / "execution.md").read_text())

    def test_reports_tickets_and_git(self):
        self.write(self.command("init", " init --"), self.brain / "00_index.md", self.repo)
        for kind in ("code", "security", "architecture", "merge-request"):
            self.assertIn(f"TYPE={kind}", (ROOT / f"brain-review-{kind}/SKILL.md").read_text())
            cmd = self.command("review-code", " doc new ", "references/report-storage.md", TYPE=kind)
            self.write(cmd, self.brain / f"reviews/{kind}/01-wire/review.md")
        self.write(self.command("diagnose", "--kind diagnosis"), self.brain / "diagnoses/01-wire.md")
        self.write(self.command("plan", "--kind planning-index"), self.brain / "planning/demo/INDEX.md")
        self.write(self.command("plan", "--kind planning-ticket"), self.brain / "planning/demo/001-wire.md")
        self.assertIn("HEAD", self.execute(self.command("update", " --since ")))
        self.assertIn("HEAD", self.execute(self.command("review-code", " --since ",
                                                        "references/code-review-details.md")))
        subprocess.run(["git", "switch", "-qc", self.values["BRANCH"]], cwd=self.repo, check=True)
        self.write(self.command("update", " --pending ", "references/update-details.md"), self.brain / "pending/feature--wire.md")
