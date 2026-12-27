"""Numbered feature-directory naming and lookup."""
from pathlib import Path
import re

STUB = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
NUMBERED = re.compile(r"([0-9]{3})-([a-z0-9]+(?:-[a-z0-9]+)*)\Z")


def feature_stub(name: str) -> str:
    match = NUMBERED.fullmatch(name)
    return match[2] if match else name


def feature_names(root: Path) -> list[str]:
    if root.is_symlink() or (root.exists() and not root.is_dir()):
        raise ValueError(f"invalid feature root: {root}")
    if not root.exists():
        return []
    names, numbers = [], set()
    for child in sorted(root.iterdir()):
        if child.is_symlink():
            raise ValueError(f"unsafe feature symlink: {child}")
        if not child.is_dir():
            continue
        match = NUMBERED.fullmatch(child.name)
        if not match or match[1] == "000":
            raise ValueError(f"expected NNN-<stub> feature directory: {child}")
        if match[1] in numbers:
            raise ValueError(f"duplicate feature number: {match[1]}")
        numbers.add(match[1])
        names.append(child.name)
    return names


def resolve_feature(root: Path, value: str, *, create: bool = False,
                    allow_missing: bool = False) -> str:
    if not STUB.fullmatch(value):
        raise ValueError(f"invalid feature identifier: {value}")
    names = feature_names(root)
    if NUMBERED.fullmatch(value):
        if value in names:
            return value
        raise ValueError(f"unknown numbered feature: {value}")
    matches = [name for name in names if feature_stub(name) == value]
    if len(matches) > 1:
        raise ValueError(f"ambiguous feature stub: {value}; use the full numbered name")
    if matches:
        return matches[0]
    if create:
        number = max((int(name[:3]) for name in names), default=0) + 1
        if number > 999:
            raise ValueError("exhausted feature numbers (001-999)")
        return f"{number:03d}-{value}"
    if allow_missing:
        return value
    raise ValueError(f"unknown feature: {value}")
