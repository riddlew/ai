"""Exercise real Git worktrees and external Brain writes across runtimes."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "brain-init/scripts/brain-tool"


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def invoke(runtime, *args):
    return subprocess.run(["sh", str(TOOL), *map(str, args)],
                          env={**os.environ, "BRAIN_RUNTIME": runtime},
                          text=True, capture_output=True)


class SharedBrainContract(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.workspace = Path(self.tmp.name).resolve() / "project space"
        self.workspace.mkdir()
        self.primary = self.workspace / "not-main"
        self.primary.mkdir()
        git(self.primary, "init", "-q", "-b", "trunk")
        git(self.primary, "-c", "user.name=Test", "-c", "user.email=test@example.com",
            "commit", "-q", "--allow-empty", "-m", "initial")
        self.feature = self.workspace / "feature"
        git(self.primary, "worktree", "add", "-qb", "feature", str(self.feature))
        self.brain = self.workspace / ".brain"

    def resolve(self, repo, *args, runtime="sh"):
        return invoke(runtime, "resolve", "--repo", repo, *args)

    def assert_resolved(self, result, brain, repo):
        self.assertEqual(0, result.returncode, result.stderr)
        values = dict(line.split("=", 1) for line in result.stdout.splitlines())
        self.assertEqual(str(brain), values["BRAIN_ROOT"])
        self.assertEqual(str(repo), values["REPO_ROOT"])
        self.assertEqual(str(self.primary), values["PRIMARY_ROOT"])

    def test_discover_shared_from_both_worktrees_and_nested_directory(self):
        missing = self.resolve(self.feature)
        self.assertEqual(2, missing.returncode, missing.stderr)
        self.assertEqual("NO_BRAIN\n", missing.stdout, missing.stderr)
        self.assert_resolved(self.resolve(self.primary, "--layout", "shared"),
                             self.brain, self.primary)
        self.brain.mkdir()
        (self.brain / "00_index.md").touch()
        nested = self.feature / "src"
        nested.mkdir()
        for runtime in ("python", "node", "sh"):
            for cwd, root in ((self.primary, self.primary), (nested, self.feature)):
                self.assert_resolved(self.resolve(cwd, runtime=runtime), self.brain, root)

    def test_cli_and_orca_use_the_same_resolved_store(self):
        self.brain.mkdir()
        (self.brain / "00_index.md").write_text("# Brain")
        for repo, skill in [(self.primary, "brain-board"), (self.feature, "orca-coordination")]:
            result = self.resolve(repo)
            self.assert_resolved(result, self.brain, repo)
            brain = dict(row.split("=", 1) for row in result.stdout.splitlines())["BRAIN_ROOT"]
            command = [sys.executable, TOOL.parents[2]/skill/"scripts/coordinate.py", "--brain", brain]
            if repo == self.primary:
                command.extend(["--authorized-root", brain, "--apply", "create", "one",
                                "--owner", "developer", "--stage", "development",
                                "--title", "Change", "--next", "Check", "--worktree", str(repo)])
            else:
                command.extend(["show", "one"])
            output = subprocess.check_output(command, cwd=repo, text=True)
            if repo == self.feature:
                self.assertIn("Worktree: " + str(self.primary), output)
            self.assertFalse((repo / ".brain").exists())
            self.assertFalse((repo / ".orca").exists())

    def test_non_sibling_worktree_does_not_enable_parent_discovery(self):
        self.brain.mkdir()
        (self.brain / "00_index.md").touch()
        git(self.primary, "worktree", "move", str(self.feature),
            str(self.workspace.parent / "elsewhere"))
        result = self.resolve(self.primary)
        self.assertEqual(2, result.returncode, result.stderr)
        self.assertEqual("NO_BRAIN\n", result.stdout, result.stderr)

    def test_conflicts_and_broken_saved_paths_fail_closed(self):
        self.brain.mkdir()
        (self.brain / "00_index.md").touch()
        local = self.primary / ".brain"
        local.mkdir()
        (local / "00_index.md").touch()
        self.assertEqual(1, self.resolve(self.feature).returncode)
        self.assert_resolved(self.resolve(self.feature, "--brain", self.brain),
                             self.brain, self.feature)
        (self.primary / "AGENTS.md").write_text("Project brain: /missing-brain\n")
        self.assertEqual(1, self.resolve(self.feature).returncode)

    def test_external_init_and_primary_saved_path(self):
        for runtime in ("python", "node", "sh"):
            with self.subTest(runtime=runtime):
                external = Path(self.tmp.name).resolve() / ("external-" + runtime)
                external.mkdir()
                policy = self.primary / "AGENTS.md"
                if policy.exists():
                    policy.unlink()
                args = ("init", "--repo", self.primary, "--brain", external,
                        "--tracking", "external", "--main-branch", "trunk",
                        "--save-location", "--apply", "--authorized-root", self.primary)
                denied = invoke(runtime, *args)
                self.assertNotEqual(0, denied.returncode)
                self.assertFalse((external / "00_index.md").exists())
                self.assertFalse(policy.exists())
                result = invoke(runtime, *args, "--authorized-brain-root", external)
                self.assertEqual(0, result.returncode, result.stderr)
                self.assertIn("Git: external", (external / "00_index.md").read_text())
                self.assertIn("Main branch: trunk", (external / "00_index.md").read_text())
                self.assert_resolved(self.resolve(self.feature), external, self.feature)
                self.assertNotIn(".brain/", (self.primary / ".git/info/exclude").read_text())

    def test_init_keeps_project_instructions_and_personal_override_separate(self):
        templates = TOOL.parents[4] / ".codex"
        project = (templates / "AGENTS.example.md").read_text()
        personal = (templates / "AGENTS.override.example.md").read_text()
        policy = self.primary / "AGENTS.md"
        override = self.primary / "AGENTS.override.md"
        override.write_text(personal)
        for runtime in ("python", "node", "sh"):
            with self.subTest(runtime=runtime):
                policy.write_text(project)
                external = self.workspace / ("external-" + runtime)
                external.mkdir()
                result = invoke(runtime, "init", "--repo", self.primary, "--brain", external,
                                "--tracking", "external", "--main-branch", "trunk",
                                "--save-location", "--apply", "--authorized-root", self.primary,
                                "--authorized-brain-root", external)
                self.assertEqual(0, result.returncode, result.stderr)
                self.assertIn(project, policy.read_text())
                self.assertIn(f"Project brain: {external}", policy.read_text())
                self.assertEqual(personal, override.read_text())

    def test_mechanical_lock_blocks_every_runtime_without_mutation(self):
        self.brain.mkdir()
        (self.brain / "00_index.md").touch()
        lock = self.brain / ".brain-write-lock"
        lock.mkdir()
        args = ("doc", "new", "--brain", self.brain, "--feature", "new-work",
                "--kind", "brief", "--apply", "--authorized-root", self.brain)
        for runtime in ("python", "node", "sh"):
            result = invoke(runtime, *args)
            self.assertNotEqual(0, result.returncode)
            self.assertIn("concurrent Brain writer", result.stderr)
            self.assertFalse((self.brain / "features").exists())
        lock.rmdir()
        result = invoke("sh", *args)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertTrue((self.brain / "features/001-new-work/01-brief/brief.md").is_file())
        self.assertFalse(lock.exists())


if __name__ == "__main__":
    unittest.main()
