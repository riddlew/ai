#!/usr/bin/env python3
"""Check references and metadata in the new .brain/features/ hierarchy.

Uses only Python's standard library and the intentionally small YAML
frontmatter subset defined in feature-document-contract.md.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

LEVELS = {
    "01-brief": ("brief", "BRF", 1),
    "02-specifications": ("specification", "SPEC", 2),
    "03-components": ("component", "CMP", 3),
    "04-implementation-plans": ("implementation-plan", "PLAN", 4),
    "05-tasks": ("task", "TASK", 5),
}
SEQUENCES = {"parents", "requirements", "depends_on", "amends", "supersedes", "parent_hashes"}
REQUIRED = {"id", "kind", "parents", "requirements", "depends_on"}
REQUIREMENT = re.compile(r"^(SPEC-\d{3})#(REQ-\d{3})$")
PARENT_HASH = re.compile(r"^((?:BRF|SPEC|CMP|PLAN|TASK)-\d{3})@([0-9a-f]{40})$")
DECLARED_REQUIREMENT = re.compile(r"^\s*(?:[-*]\s*)?(REQ-\d{3}):", re.MULTILINE)
DECISION_REF = re.compile(r"^((?:BRF|SPEC|CMP|PLAN|TASK)-\d{3})#([A-Za-z][A-Za-z0-9_-]*)$")


def _items(value: str) -> list[str]:
    value = value.strip()
    if value in ("", "[]"):
        return []
    if not (value.startswith("[") and value.endswith("]")):
        raise ValueError("sequence values must use [items] or indented - items")
    value = value[1:-1]
    return [item.strip().strip("'\"") for item in value.split(",") if item.strip()]


def git_blob_sha(path: Path) -> str:
    """Content fingerprint; works for ignored/untracked project-brain files."""
    content = path.read_bytes()
    header = f"blob {len(content)}\0".encode("ascii")
    return hashlib.sha1(header + content).hexdigest()


def parse_document(path: Path) -> tuple[dict, str]:
    """Parse a limited metadata map, including simple YAML sequences."""
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing opening YAML frontmatter delimiter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("missing closing YAML frontmatter delimiter") from exc

    values: dict = {}
    active: str | None = None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  - ") and active in SEQUENCES:
            values[active].append(line[4:].strip().strip("'\""))
            continue
        match = re.fullmatch(r"([a-z_]+):\s*(.*)", line)
        if match is None:
            raise ValueError(f"unsupported YAML frontmatter syntax: {line!r}")
        key, value = match.groups()
        if key in values:
            raise ValueError(f"duplicate metadata key: {key}")
        if key in SEQUENCES:
            values[key] = _items(value)
            active = key if not value else None
        else:
            values[key] = value.strip().strip("'\"")
            active = None
    return values, "\n".join(lines[end + 1:])


def validate_feature(feature: Path, check_coverage: bool = False) -> list[str]:
    errors: list[str] = []
    documents: dict[str, dict] = {}
    by_level: dict[int, list[dict]] = {i: [] for i in range(1, 6)}

    for folder, (kind, prefix, level) in LEVELS.items():
        location = feature / folder
        if not location.exists():
            continue
        for file in sorted(location.glob("*.md")):
            try:
                metadata, body = parse_document(file)
            except (OSError, ValueError) as exc:
                errors.append(f"{file}: {exc}")
                continue

            missing = REQUIRED - metadata.keys()
            if missing:
                errors.append(f"{file}: missing metadata: {', '.join(sorted(missing))}")
                continue
            if metadata["kind"] != kind:
                errors.append(f"{file}: kind must be {kind}")
            if not re.fullmatch(rf"{prefix}-\d{{3}}", metadata["id"]):
                errors.append(f"{file}: invalid {kind} id {metadata['id']!r}")
            for key in SEQUENCES:
                metadata.setdefault(key, [])
                if not isinstance(metadata[key], list):
                    errors.append(f"{file}: {key} must be a sequence")
                if len(metadata[key]) != len(set(metadata[key])):
                    errors.append(f"{file}: duplicate entries in {key}")

            doc_id = metadata["id"]
            if doc_id in documents:
                errors.append(f"{file}: duplicate id {doc_id} (also {documents[doc_id]['path']})")
                continue
            doc = {"path": file, "id": doc_id, "kind": kind,
                   "level": level, "meta": metadata, "body": body}
            documents[doc_id] = doc
            by_level[level].append(doc)

    # Specification requirements must be unique so stable qualified IDs are reliable.
    for spec in by_level[2]:
        ids = DECLARED_REQUIREMENT.findall(spec["body"])
        if len(ids) != len(set(ids)):
            errors.append(f"{spec['path']}: duplicate declared requirement ID")

    for doc in documents.values():
        meta, path = doc["meta"], doc["path"]
        if doc["level"] == 1 and meta["parents"]:
            errors.append(f"{path}: brief must not have parents")
        # A specification may stand alone even when another scope has a brief.
        # For later stages, a requirement-bearing document cannot omit its
        # governing chain simply because the filenames are different.
        if doc["level"] > 2 and meta["requirements"] and not meta["parents"]:
            errors.append(f"{path}: requirements need at least one governing parent")
        # Historical approval status and parent hashes are intentionally inert.
        for parent_id in meta["parents"]:
            parent = documents.get(parent_id)
            if parent is None:
                errors.append(f"{path}: unknown parent {parent_id}")
            elif parent["level"] >= doc["level"]:
                errors.append(f"{path}: parent {parent_id} must be from an earlier level")
        for dep_id in meta["depends_on"]:
            dep = documents.get(dep_id)
            if dep is None:
                errors.append(f"{path}: unknown dependency {dep_id}")
            elif dep["level"] != doc["level"]:
                errors.append(f"{path}: dependency {dep_id} must be at the same level")
            elif dep_id == doc["id"]:
                errors.append(f"{path}: self-dependency {dep_id}")
        parent_requirements: set[str] = set()
        for parent_id in meta["parents"]:
            parent = documents.get(parent_id)
            if parent is None:
                continue
            if parent["kind"] == "specification":
                parent_requirements.update(
                    f"{parent_id}#{req}" for req in DECLARED_REQUIREMENT.findall(parent["body"])
                )
            else:
                parent_requirements.update(parent["meta"]["requirements"])
        if bool(meta["amends"]) != bool(meta["supersedes"]):
            errors.append(f"{path}: amendments require both amends and supersedes")
        for original_id in meta["amends"]:
            original = documents.get(original_id)
            if original is None or original["level"] != doc["level"] or original_id == doc["id"]:
                errors.append(f"{path}: invalid amendment target {original_id}")
        for ref in meta["supersedes"]:
            match = DECISION_REF.fullmatch(ref)
            if match is None or match.group(1) not in meta["amends"]:
                errors.append(f"{path}: invalid supersession {ref}")
                continue
            original = documents.get(match.group(1))
            if original is None:
                continue
            anchor = match.group(2)
            known_anchors: set[str] = set()
            for line in original["body"].splitlines():
                bullet = re.match(r"^\s*[-*]\s+([A-Za-z][A-Za-z0-9_-]*):", line)
                heading = re.match(r"^#{1,6}\s+(.+)$", line)
                if bullet:
                    known_anchors.add(bullet.group(1))
                if heading:
                    known_anchors.add(re.sub(r"\s+", "-", heading.group(1).strip().lower()))
            if anchor not in known_anchors:
                errors.append(f"{path}: superseded anchor not found {ref}")
        for req in meta["requirements"]:
            if doc["level"] >= 3 and meta["parents"] and req not in parent_requirements:
                errors.append(f"{path}: requirement {req} is not supported by a parent")
            match = REQUIREMENT.fullmatch(req)
            if match is None:
                errors.append(f"{path}: invalid qualified requirement {req!r}")
                continue
            spec_id, requirement_id = match.groups()
            spec = documents.get(spec_id)
            if spec is None or spec["kind"] != "specification":
                errors.append(f"{path}: unknown specification {spec_id} in {req}")
            elif requirement_id not in set(DECLARED_REQUIREMENT.findall(spec["body"])):
                errors.append(f"{path}: unknown requirement {req}")

    # Dependency and amendment cycles are independently invalid.
    for field in ("depends_on", "amends"):
        visiting: set[str] = set()
        visited: set[str] = set()

        def walk(doc_id: str, path: tuple[str, ...]) -> None:
            if doc_id in visiting:
                errors.append(f"{documents[doc_id]['path']}: {field} cycle: {' -> '.join((*path, doc_id))}")
                return
            if doc_id in visited:
                return
            visiting.add(doc_id)
            for next_id in documents[doc_id]["meta"][field]:
                if next_id in documents and next_id != doc_id:
                    walk(next_id, (*path, doc_id))
            visiting.remove(doc_id)
            visited.add(doc_id)

        for doc_id in documents:
            walk(doc_id, ())

    claims: dict[str, str] = {}
    for doc_id, doc in documents.items():
        for ref in doc["meta"]["supersedes"]:
            if ref in claims:
                errors.append(f"{doc['path']}: conflicting supersession {ref} "
                              f"claimed by {claims[ref]} and {doc_id}")
            else:
                claims[ref] = doc_id

    if check_coverage:
        required = {
            doc["id"]: {f"{doc['id']}#{req}" for req in DECLARED_REQUIREMENT.findall(doc["body"])}
            for doc in by_level[2]
        }
        # Only check stages and specification scopes that actually participate.
        for level in range(3, 6):
            participants: dict[str, list[dict]] = {}
            for doc in by_level[level]:
                scope = {
                    match.group(1)
                    for value in doc["meta"]["requirements"]
                    if (match := REQUIREMENT.fullmatch(value))
                }
                scope.update(parent for parent in doc["meta"]["parents"] if parent.startswith("SPEC-"))
                for spec_id in scope:
                    participants.setdefault(spec_id, []).append(doc)
            for spec_id, scoped_docs in participants.items():
                if spec_id not in required:
                    continue
                covered = {req for doc in scoped_docs for req in doc["meta"]["requirements"]}
                for req in sorted(required[spec_id] - covered):
                    errors.append(
                        f"{feature / next(k for k, v in LEVELS.items() if v[2] == level)}: "
                        f"no document covers {req}"
                    )
    return errors



def describe_parent_hashes(path: Path) -> list[str]:
    """Legacy compatibility helper; parent hashes are never required for new documents."""
    metadata, _ = parse_document(path)
    feature = path.parent.parent
    known: dict[str, Path] = {}
    for folder in LEVELS:
        for candidate in (feature / folder).glob("*.md"):
            child_meta, _ = parse_document(candidate)
            known[child_meta["id"]] = candidate
    result: list[str] = []
    for parent_id in metadata.get("parents", []):
        if parent_id not in known:
            raise ValueError(f"unknown parent {parent_id} in {feature}")
        result.append(f"{parent_id}@{git_blob_sha(known[parent_id])}")
    return result


def validate_features(features_root: Path, check_coverage: bool = False) -> list[str]:
    if not features_root.exists():
        return []  # A new brain need not have a features directory yet.
    if not features_root.is_dir():
        return [f"{features_root}: expected directory, found non-directory"]
    errors: list[str] = []
    numbers = set()
    for feature in sorted(features_root.iterdir()):
        if feature.is_symlink():
            errors.append(f"{feature}: unsafe feature symlink")
            continue
        if not feature.is_dir():
            continue
        match = re.fullmatch(r"([0-9]{3})-[a-z0-9]+(?:-[a-z0-9]+)*", feature.name)
        if not match or match[1] == "000":
            errors.append(f"{feature}: expected NNN-<stub> feature directory")
            continue
        if match[1] in numbers:
            errors.append(f"{feature}: duplicate feature number {match[1]}")
        numbers.add(match[1])
        errors.extend(validate_feature(feature, check_coverage))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("features_root", type=Path, nargs="?", help="path to .brain/features")
    parser.add_argument("--show-parent-hashes", type=Path, metavar="DOCUMENT",
                        help="print hashes for a child's current parents, without editing files")
    parser.add_argument("--check-coverage", action="store_true",
                        help="check requirement coverage for populated downstream stages")
    args = parser.parse_args()
    if args.show_parent_hashes is not None:
        try:
            values = describe_parent_hashes(args.show_parent_hashes)
        except (OSError, ValueError) as exc:
            parser.exit(1, f"{exc}\n")
        print("parent_hashes: [" + ", ".join(values) + "]")
        return 0
    if args.features_root is None:
        parser.error("features_root is required unless --show-parent-hashes is supplied")
    errors = validate_features(args.features_root, args.check_coverage)
    if errors:
        for error in errors:
            print(error)
        print(f"{len(errors)} feature-document error(s)")
        return 1
    print(f"Feature documents valid: {args.features_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
