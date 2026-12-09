#!/usr/bin/env python3
"""Restore the exact final clinic collection using Git data and the original export recipes.

Python standard library only. No service, Library, model, network or GitHub
credential is needed after the repository is available. Existing differing output
files are rejected; use a fresh output directory. --verify-only writes no files.
"""
import argparse
import base64
import hashlib
import io
import json
from pathlib import Path
import zipfile
import zlib

from restore_clinic_exports import FIELDS, ROOT, checked_path, source_bytes


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def original_export(record):
    """Read the existing immutable recipe, preserving its original packaging bytes."""
    method = record['method']
    if method == 'copy':
        data = source_bytes(record['source'])
    elif method == 'segments':
        data = b''.join(segment['text'].encode('utf-8') if 'text' in segment else
                        base64.b64encode(source_bytes(segment['base64_source']))
                        for segment in record['segments'])
    elif method == 'zip_binary_segments':
        chunks = []
        for segment in record['segments']:
            if 'bytes_base64' in segment:
                chunks.append(base64.b64decode(segment['bytes_base64']))
            elif 'raw_source' in segment:
                chunks.append(source_bytes(segment['raw_source']))
            else:
                compressor = zlib.compressobj(segment['level'], zlib.DEFLATED, -15)
                chunks.append(compressor.compress(source_bytes(segment['deflate_source'])) + compressor.flush())
        data = b''.join(chunks)
    elif method == 'zip':
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, 'w') as archive:
            archive.comment = base64.b64decode(record['comment'])
            for entry in record['entries']:
                info = zipfile.ZipInfo(entry['filename'], tuple(entry['date_time']))
                for field in FIELDS:
                    setattr(info, field, entry[field])
                info.comment = base64.b64decode(entry['comment'])
                info.extra = base64.b64decode(entry['extra'])
                archive.writestr(info, source_bytes(entry['source']),
                                 compress_type=entry['compress_type'], compresslevel=record['compression_level'])
        data = stream.getvalue()
    else:
        raise ValueError('Unsupported original export method: ' + method)
    require(len(data) == record['size_bytes'] and digest(data) == record['sha256'],
            'Original export differs: ' + record['original_path'])
    return data


def restore(manifest, output, verify_only=False):
    originals = json.loads((ROOT / 'archives/clinic-exports/artifacts.json').read_text())['artifacts']
    indexed = {record['original_path']: record for record in originals}
    cache = {}

    def resolve(source):
        kind = source['kind']
        if kind == 'git':
            return source_bytes(source['path'])
        if kind == 'clinic_export':
            key = source['original_path']
            if key not in cache:
                cache[key] = original_export(indexed[key])
            return cache[key]
        if kind == 'parts':
            chunks = []
            for part in source['parts']:
                data = source_bytes(part['path'])
                require(len(data) == part['size_bytes'] and digest(data) == part['sha256'],
                        'Part differs: ' + part['path'])
                chunks.append(data)
            return b''.join(chunks)
        raise ValueError('Unsupported collection source: ' + kind)

    require(manifest['format'] == 1, 'Unsupported collection format')
    output = output.resolve()
    archive_path = checked_path(output, manifest['archive_name'])
    if not verify_only:
        output.mkdir(parents=True, exist_ok=True)
        if archive_path.exists():
            require(digest(archive_path.read_bytes()) == manifest['archive_sha256'],
                    'Existing archive differs; choose a fresh output directory')
    checksum = hashlib.sha256()
    total = 0
    stream = io.BytesIO() if verify_only else archive_path.with_suffix('.zip.partial').open('wb')
    names = set()
    try:
        def emit(data):
            nonlocal total
            stream.write(data)
            checksum.update(data)
            total += len(data)

        for entry in manifest['entries']:
            name = entry['archive_path']
            require(name not in names, 'Duplicate collection path: ' + name)
            names.add(name)
            target = checked_path(output, name)
            require(name.startswith(manifest['root_directory'] + '/'), 'Unexpected collection root')
            data = resolve(entry['source'])
            require(len(data) == entry['size_bytes'] and digest(data) == entry['sha256'],
                    'Collection entry differs: ' + name)
            if not verify_only:
                target.parent.mkdir(parents=True, exist_ok=True)
                if target.exists():
                    require(target.read_bytes() == data, 'Existing file differs: ' + name)
                else:
                    target.write_bytes(data)
            emit(base64.b64decode(entry['local_header_base64']))
            if entry['compression'] == zipfile.ZIP_STORED:
                encoded = data
            elif entry['compression'] == zipfile.ZIP_DEFLATED:
                compressor = zlib.compressobj(entry['compression_level'], zlib.DEFLATED, -15)
                encoded = compressor.compress(data) + compressor.flush()
            else:
                raise ValueError('Unsupported ZIP compression')
            require(len(encoded) == entry['compressed_size_bytes'] and
                    digest(encoded) == entry['compressed_sha256'], 'ZIP compression bytes differ: ' + name)
            emit(encoded)
        emit(base64.b64decode(manifest['central_directory_and_footer_base64']))
        require(total == manifest['archive_size_bytes'] and checksum.hexdigest() == manifest['archive_sha256'],
                'Reconstructed final archive differs')
        if verify_only:
            stream.seek(0)
            with zipfile.ZipFile(stream) as archive:
                require(archive.testzip() is None and len(archive.infolist()) == len(names), 'ZIP CRC/count failed')
    finally:
        stream.close()
    if not verify_only:
        temporary = archive_path.with_suffix('.zip.partial')
        with zipfile.ZipFile(temporary) as archive:
            require(archive.testzip() is None and len(archive.infolist()) == len(names), 'ZIP CRC/count failed')
        temporary.replace(archive_path)
    return {'status': 'passed', 'collection_files': len(names), 'archive_size_bytes': total,
            'archive_sha256': checksum.hexdigest(), 'zip_crc': 'passed',
            'mode': 'read-only verification' if verify_only else 'restored folder and original ZIP'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('recovered-clinic-final'))
    parser.add_argument('--verify-only', action='store_true')
    parser.add_argument('--manifest', type=Path, default=ROOT / 'archives/clinic-final-delivery-v1/manifest.json')
    args = parser.parse_args()
    try:
        result = restore(json.loads(args.manifest.read_text()), args.output, args.verify_only)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        parser.exit(1, 'Collection restoration failed: ' + str(error) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
