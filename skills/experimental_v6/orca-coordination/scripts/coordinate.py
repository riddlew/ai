"""Compatibility entry point for standalone .orca stores and shared Brain boards."""
import os
from pathlib import Path
import runpy


def main():
    helper = Path(__file__).resolve().parents[2] / "brain-board/scripts/coordinate.py"
    if not helper.is_file():
        raise SystemExit("Install brain-board beside orca-coordination")
    runpy.run_path(str(helper))["main"](legacy=True)


if __name__ == "__main__":
    main()
