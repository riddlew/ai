"""Report source maps needing attention. Never fetch URLs, edit files or certify coverage."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re


def fingerprint(repo, locator):
    path = Path(locator)
    if not locator or path.is_absolute() or {'.notes', '..', '.git'} & set(path.parts):
        return None
    target = repo
    for part in path.parts:
        target /= part
        if target.is_symlink():
            return None
    if not target.is_file():
        return None
    digest = sha256()
    with target.open('rb') as stream:
        for chunk in iter(lambda: stream.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def documents(folder):
    if folder.is_symlink():
        raise ValueError(f'unsafe directory: {folder}')
    if not folder.exists():
        return
    def fail(error):
        raise error
    for current, dirs, files in os.walk(folder, onerror=fail):
        dirs[:] = sorted(d for d in dirs if d != '.notes')
        for name in dirs + files:
            if (Path(current) / name).is_symlink():
                raise ValueError(f'unsafe link under {folder}')
        for name in sorted(files):
            if name.endswith('.md'):
                yield Path(current) / name


def inspect(repo, brain):
    pending = []
    for source in documents(brain / 'sources'):
        body = source.read_text(encoding='utf-8')
        paths = re.findall(r'^Authoritative source: `([^`\n]+)`\s*$', body, re.M)
        hashes = re.findall(r'^Content fingerprint: ([0-9a-fA-F]{64})\s*$', body, re.M)
        status = 'unverified'
        if len(paths) == len(hashes) == 1:
            try:
                actual = fingerprint(repo, paths[0])
            except OSError:
                actual = None
            if actual == hashes[0].lower():
                continue
            if actual:
                status = 'stale'
        pending.append(dict(source=source.relative_to(brain).as_posix(), status=status,
                            topics=set(re.findall(r'knowledge/[\w./-]+\.md', body))))
    if pending:
        for topic in documents(brain / 'knowledge'):
            body = topic.read_text(encoding='utf-8')
            for entry in pending:
                if entry['source'] in body:
                    entry['topics'].add(topic.relative_to(brain).as_posix())
    return [dict(entry, topics=sorted(entry['topics'])) for entry in pending]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--brain', type=Path, required=True)
    parser.add_argument('--repo', type=Path, required=True)
    args = parser.parse_args()
    if not (args.brain/'00_index.md').is_file() or not args.repo.is_dir():
        parser.error('use resolved Brain and repository roots')
    print(json.dumps(inspect(args.repo.resolve(), args.brain.resolve())))
