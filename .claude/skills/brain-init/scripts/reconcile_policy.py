#!/usr/bin/env python3
"""Safely replace a recognized legacy Brain-managed policy.

Preview is the default. Unknown/customized policy bodies are NEVER overwritten.
This helper is optional: brain-init may reconcile manually when Python is absent.
"""
import argparse
import difflib
import os
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CURRENT = ROOT / "references" / "CLAUDE.local.md"
LEGACY = ROOT / "references" / "legacy-CLAUDE.local.v4.md"
PRE_REHEARSAL = ROOT / "references" / "legacy-CLAUDE.local.pre-rehearsal.md"
PRE_SHARED = ROOT / "references" / "legacy-CLAUDE.local.pre-shared.md"
PRE_HANDOFF = ROOT / "references" / "legacy-CLAUDE.local.pre-handoff.md"
V5 = ROOT / "references" / "legacy-CLAUDE.local.v5.md"
SAVED = re.compile(r"(?m)^Project brain:[^\r\n]*\r?\n?")
CUSTOM_HEAD = re.compile(r"^\n*(?:##? (?:Project-specific instructions|Local project instructions|Project customizations|Custom project instructions)\b)", re.I)


def separate_saved(text):
    lines = SAVED.findall(text)
    if len(lines) > 1:
        raise ValueError("multiple Project brain: lines; review manually")
    saved = lines[0].strip() if lines else None
    if saved == "Project brain:":
        raise ValueError("empty Project brain: path; review manually")
    return SAVED.sub("", text), saved


def proposal(original, current, legacy, pre_rehearsal=None, pre_shared=None, pre_handoff=None):
    body, saved = separate_saved(original)
    canonical, _ = separate_saved(current)
    historic, _ = separate_saved(legacy)
    # Only a known, unmodified managed policy can be replaced automatically.
    # Unknown instructions *inside* managed sections are not reliably separable.
    known_policies = [canonical, historic, separate_saved(V5.read_text(encoding="utf-8"))[0]]
    for previous in (pre_rehearsal, pre_shared, pre_handoff):
        if previous is not None:
            known_policies.append(separate_saved(previous)[0])
    for known in known_policies:
        if body == known:
            extra = ""
            break
        if body.startswith(known):
            extra = body[len(known):]
            if not CUSTOM_HEAD.match(extra):
                raise ValueError("unrecognized text following managed policy; review manually")
            break
    else:
        raise ValueError("policy differs from known bundled versions or is customized; review manually")
    candidate = canonical.rstrip("\n") + "\n"
    if saved:
        candidate += saved + "\n"
    if extra:
        candidate += "\n" + extra.lstrip("\n")
    return candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--authorized-root", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if not args.policy.is_file():
        parser.error("policy file does not exist; normal brain-init creates it")
    try:
        old = args.policy.read_text(encoding="utf-8")
        new = proposal(old, CURRENT.read_text(encoding="utf-8"), LEGACY.read_text(encoding="utf-8"),
                            PRE_REHEARSAL.read_text(encoding="utf-8"), PRE_SHARED.read_text(encoding="utf-8"),
                            PRE_HANDOFF.read_text(encoding="utf-8"))
    except (ValueError, UnicodeError) as exc:
        print("REVIEW REQUIRED: " + str(exc))
        return 2
    if old == new:
        print("CURRENT: policy already reconciled; no writes")
        return 0
    if not args.apply:
        print("PREVIEW: proposed Brain-managed policy replacement (no writes)")
        sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
            fromfile="installed CLAUDE.local.md", tofile="current bundled policy"))
        return 0
    if args.authorized_root is None:
        parser.error("--apply requires --authorized-root")
    target = args.policy.resolve()
    root = args.authorized_root.resolve()
    if target != root and root not in target.parents:
        parser.error("policy is outside authorized write root")
    # Re-check before committing; a changed source must not be overwritten.
    if args.policy.read_text(encoding="utf-8") != old:
        print("REVIEW REQUIRED: policy changed during reconciliation")
        return 2
    mode = args.policy.stat().st_mode
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=args.policy.parent,
                                     prefix=".brain-policy-", delete=False) as stream:
        tmp = Path(stream.name)
        stream.write(new)
    try:
        os.chmod(tmp, mode)
        os.replace(tmp, args.policy)
    finally:
        tmp.unlink(missing_ok=True)
    print("UPDATED: recognized Brain policy replaced; preserved saved location and custom addendum")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
