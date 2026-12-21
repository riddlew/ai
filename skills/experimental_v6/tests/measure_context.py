"""Compare selected document bytes for the optional planner. No model calls."""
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


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        brain = Path(tmp)/".brain"
        shutil.copytree(HERE/"fixture/selective/legacy", brain)
        (brain/"ui.md").write_text("Labels use sentence case.\n")
        for version in ("experimental_v5", "experimental_v6"):
            measure(version, brain)
