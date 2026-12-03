#!/usr/bin/env python3
"""Verify the clinic handoff's exact source, media, evidence and recovery data."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify():
    manifest = json.loads((ROOT / 'docs/clinic-handoff-manifest.json').read_text())
    failures = []
    for record in manifest['files']:
        path = (ROOT / record['path']).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            failures.append(record['path'] + ': missing or unsafe path')
            continue
        data = path.read_bytes()
        blob = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
        if len(data) != record['size_bytes'] or hashlib.sha256(data).hexdigest() != record['sha256'] or blob != record['git_blob_sha1']:
            failures.append(record['path'] + ': bytes differ')
    for relative, expected in manifest['approved_reference_sha256'].items():
        path = ROOT / 'characters/DINO-001' / relative
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            failures.append(str(path) + ': approved reference differs')
    if failures:
        raise SystemExit('\n'.join(failures))
    print(f"Verified {len(manifest['files'])} clinic handoff files and unchanged approved references.")


if __name__ == '__main__':
    verify()
