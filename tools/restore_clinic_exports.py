#!/usr/bin/env python3
"""Restore byte-exact clinic deliveries from portable repository data."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import shutil
import zipfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('compress_type', 'create_system', 'create_version', 'extract_version', 'reserved', 'flag_bits', 'volume', 'internal_attr', 'external_attr')


def checked_path(root, rel):
    path = (root / rel).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError('Manifest path escapes its root: ' + rel)
    return path


def source_bytes(rel):
    path = checked_path(ROOT, rel)
    media_manifest = ROOT / 'archives/clinic-film-v3-media/manifest.json'
    outputs = json.loads(media_manifest.read_text())['outputs'] if media_manifest.is_file() else {}
    record = outputs.get(rel)
    if record is not None:
        chunks = []
        for part in record['parts']:
            chunk = checked_path(ROOT, part['path']).read_bytes()
            if len(chunk) != part['size_bytes'] or hashlib.sha256(chunk).hexdigest() != part['sha256']:
                raise ValueError('Media part failed verification: ' + part['path'])
            chunks.append(chunk)
        data = b''.join(chunks)
        if len(data) != record['size_bytes'] or hashlib.sha256(data).hexdigest() != record['sha256']:
            raise ValueError('Reconstructed media failed verification: ' + rel)
    else:
        data = path.read_bytes()
    return zlib.decompress(data) if rel.endswith(".zlib") else data


def restore(output):
    manifest = json.loads((ROOT / 'archives/clinic-exports/artifacts.json').read_text())
    count = 0
    for artifact in manifest['artifacts']:
        target = checked_path(output, artifact['original_path'])
        target.parent.mkdir(parents=True, exist_ok=True)
        method = artifact['method']
        if method == 'copy':
            target.write_bytes(source_bytes(artifact['source']))
        elif method == 'segments':
            with target.open('wb') as stream:
                for segment in artifact['segments']:
                    stream.write(segment['text'].encode('utf-8') if 'text' in segment else base64.b64encode(source_bytes(segment['base64_source'])))
        elif method == 'zip_binary_segments':
            with target.open('wb') as stream:
                for segment in artifact['segments']:
                    if 'bytes_base64' in segment:
                        stream.write(base64.b64decode(segment['bytes_base64']))
                    elif 'raw_source' in segment:
                        stream.write(source_bytes(segment['raw_source']))
                    else:
                        compressor = zlib.compressobj(segment['level'], zlib.DEFLATED, -15)
                        stream.write(compressor.compress(source_bytes(segment['deflate_source'])) + compressor.flush())
        elif method == 'zip':
            with zipfile.ZipFile(target, 'w') as archive:
                archive.comment = base64.b64decode(artifact['comment'])
                for entry in artifact['entries']:
                    info = zipfile.ZipInfo(entry['filename'], tuple(entry['date_time']))
                    for field in FIELDS:
                        setattr(info, field, entry[field])
                    info.comment = base64.b64decode(entry['comment'])
                    info.extra = base64.b64decode(entry['extra'])
                    archive.writestr(info, source_bytes(entry['source']), compress_type=entry['compress_type'], compresslevel=artifact['compression_level'])
        else:
            raise ValueError('Unknown restoration method: ' + method)
        data = target.read_bytes()
        if len(data) != artifact['size_bytes'] or hashlib.sha256(data).hexdigest() != artifact['sha256']:
            raise ValueError('Restored file failed verification: ' + str(target))
        count += 1
    print(f'Restored and verified {count} clinic artifacts to {output}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    restore(parser.parse_args().output.resolve())
