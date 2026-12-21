"""Compare selected document bytes for the planner or bundled commands. No model calls."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
VERSIONS = HERE.parents[1]


def measure(version, brain):
    tool = VERSIONS / version / "brain-init/scripts/brain-context"

    def run(action, *args):
        return subprocess.check_output(
            ["sh", tool, action, "--brain", brain, *args], text=True).splitlines()

    rows = []
    for line in run("map"):
        if line.startswith("#") or not line:
            rows.append(line)
            continue
        path, _, _, fingerprint = line.split("\t")
        scope = "src/ui/" if path == "ui.md" else "src/wire/"
        rows.append("\t".join((path, "scoped", "path:" + scope, fingerprint)))
    (brain / "context-map.tsv").write_text("\n".join(rows) + "\n")
    for area in ("ui", "wire"):
        result = run("plan", "--branch", "main", "--path", f"src/{area}/helper.py")
        files = [row.split("\t")[1] for row in result if row.startswith("READ\t")]
        if area == "wire":
            assert {"sources/icd.md", "knowledge/wire/temperature.md"} <= set(files)
        else:
            assert "ui.md" in files and "sources/icd.md" not in files
        assert "09_user_decisions.md" in files
        size = sum((brain / name).stat().st_size for name in files)
        print(version, area, len(files), "files", size, "bytes")


def tooling(base):
    """Count the skill and operation-specific references. Exclude common project context."""
    root = HERE.parent
    revision = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", base + "^{commit}"],
        cwd=root, text=True).strip()

    def previous(path):
        return len(subprocess.check_output(["git", "show", f"{revision}:./{path}"], cwd=root))

    guide = previous("brain-init/references/deterministic-tooling.md")
    contract = "brain-init/references/feature-document-contract.md"
    print("UTF-8 bytes: operation, before without CLI guide, before with guide, current routine")
    for skill, shared in (("init", []), ("brainstorm", [contract]), ("write-plans", [contract]),
                          ("plan", []), ("diagnose", []), ("update", []),
                          ("review-code", ["brain-review-code/references/report-storage.md"]),
                          ("implement", []), ("pair-program", [])):
        paths = [f"brain-{skill}/SKILL.md", *shared]
        before = sum(previous(path) for path in paths)
        if skill in ("implement", "pair-program"):
            paths.append("brain-implement/references/execution-commands.md")
        after = sum((root / path).stat().st_size for path in paths)
        print(skill, before, before + guide, after)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tooling-base", help="compare command instructions against this Git revision")
    args = parser.parse_args()
    if args.tooling_base:
        tooling(args.tooling_base)
        raise SystemExit
    with tempfile.TemporaryDirectory() as tmp:
        brain = Path(tmp)/".brain"
        shutil.copytree(HERE/"fixture/selective/legacy", brain)
        (brain/"ui.md").write_text("Labels use sentence case.\n")
        for version in ("experimental_v5", "experimental_v6"):
            measure(version, brain)
