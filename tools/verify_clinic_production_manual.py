#!/usr/bin/env python3
"""Verify the clinic manual's source contract; optionally reproduce extracted RGB frames.

Default is read-only and uses only Python's standard library. --smoke-source needs
the recorded image runtime, inherited through the caller's environment. Never
imports the historical renderer into the verifier process or writes its evidence.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONTRACT = ROOT / 'docs/clinic-production/scene-contract.json'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def safe_path(root, relative):
    path = (root / relative).resolve()
    require(path.is_relative_to(root.resolve()), 'Path escapes root: ' + relative)
    require(path.is_file(), 'File missing: ' + relative)
    return path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(relative):
    return json.loads(safe_path(ROOT, relative).read_text())


def verify(contract):
    require(contract['schema_version'] == 1, 'Unsupported contract schema')
    require(contract['scene_id'] == 'clinic-mixup-film-v3', 'Wrong scene')
    output = contract['output']
    require(output['duration_seconds'] == 55 and output['fps'] == 24 and
            output['frame_count'] == 1320 and output['size_pixels'] == [1600, 900],
            'Output specification differs')
    for row in contract['source_bindings']:
        path = safe_path(ROOT, row['path'])
        require(path.stat().st_size == row['size_bytes'] and digest(path) == row['sha256'],
                'Bound source differs: ' + row['path'])

    scene = load('studies/clinic-mixup/film-v1/scene-list.json')
    story = load('studies/clinic-mixup/storyboard-v1/storyboard.json')
    require(scene['dialogue'] == contract['dialogue'], 'Dialogue contract differs')
    require(scene['captions'] == contract['captions'], 'Caption contract differs')
    require(len(scene['dialogue']) == 8 and len(scene['captions']) == 13, 'Unexpected line/caption count')
    require(story['frames'] == contract['storyboard'] and len(story['frames']) == 10,
            'Storyboard contract differs')
    require(story['continuity'] == contract['continuity'], 'Continuity contract differs')
    require(contract['silent_intervals_seconds'] == [[19, 27], [38.4, 42.3], [49.2, 55]],
            'Quiet intervals differ')
    for start, end in contract['silent_intervals_seconds']:
        require(all(line['end'] <= start or line['start'] >= end for line in scene['dialogue']),
                'Speech scheduled inside a quiet hold')
    for left, right in zip(scene['captions'], scene['captions'][1:]):
        require(left['end'] <= right['start'], 'Overlapping caption cues')
    shots = contract['shots']
    require(shots[0]['start_seconds'] == 0 and shots[-1]['end_seconds'] == 55,
            'Shot coverage does not span scene')
    for left, right in zip(shots, shots[1:]):
        require(left['end_seconds'] == right['start_seconds'], 'Shot gap or overlap')
    require(all(row['start_seconds'] < row['end_seconds'] for row in shots), 'Invalid shot interval')

    source_ast = ast.parse(safe_path(ROOT, 'studies/clinic-mixup/film-v3/build.py').read_text())
    constants = {}
    for node in source_ast.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in ['SHIFT', 'EYES', 'BLINKS']:
                    constants[target.id] = json.loads(json.dumps(ast.literal_eval(node.value)))
    require(constants['SHIFT'] == contract['body']['tracks'], 'Body keyframes differ')
    require(constants['EYES'] == contract['body']['eye_landmarks'], 'Eye landmarks differ')
    require(constants['BLINKS'] == contract['body']['legacy_blink_times_not_executed'],
            'Legacy blink metadata differs')

    identity = load('characters/DINO-001/identity.json')
    for relative, expected in identity['approved_file_sha256'].items():
        require(digest(safe_path(ROOT, 'characters/DINO-001/' + relative)) == expected,
                'Approved reference changed: ' + relative)
    qa = load('studies/clinic-mixup/film-v3/evidence/verification.json')
    for key, expected in contract['audio']['source_wav_sha256'].items():
        require(qa['source_voice_sha256'][key] == expected and
                digest(safe_path(ROOT, 'studies/clinic-mixup/audio/' + key + '.wav')) == expected,
                'Original recording changed: ' + key)
    faces = load('studies/clinic-mixup/film-v3/evidence/face-hand-verification.json')
    require(len(faces['mouths']) == 9 and len(faces['hands']) == 3, 'Face/hand evidence count differs')
    for row in faces['mouths'].values():
        require(row['amounts_checked'] == 19 and row['rectangle_edge_max_change'] == 0 and
                row['nose_max_change'] == 0 and row['alpha_and_exterior_identical'],
                'Face evidence failed')
    require(contract['hand_repairs'] == load('studies/clinic-mixup/film-v3/evidence/hand-repair.json'),
            'Hand repair contract differs')

    artifacts = load('archives/clinic-exports/artifacts.json')['artifacts']
    require(len(artifacts) == contract['reproduction']['original_delivery_count'] == 35,
            'Exact-export count differs')
    indexed = {row['original_path']: row for row in artifacts}
    for expected in contract['reproduction']['deliveries']:
        actual = indexed[expected['path']]
        require(all(actual[key] == expected[key] for key in ['size_bytes', 'sha256']),
                'Original delivery binding differs: ' + expected['path'])
    media = load(contract['reproduction']['master_parts_manifest'])['outputs']
    master = media['studies/clinic-mixup/film-v3/Dino_Clinic_Scene_v3.mp4']
    require(len(master['parts']) == 15, 'Master part count differs')
    combined = hashlib.sha256()
    length = 0
    for row in master['parts']:
        data = safe_path(ROOT, row['path']).read_bytes()
        require(len(data) == row['size_bytes'] and hashlib.sha256(data).hexdigest() == row['sha256'],
                'Master part differs: ' + row['path'])
        combined.update(data)
        length += len(data)
    require(length == master['size_bytes'] and combined.hexdigest() == master['sha256'] == qa['movie_sha256'],
            'Reconstructed master differs')
    preview = load('studies/clinic-mixup/film-v3/evidence/preview-verification.json')
    preview_path = safe_path(ROOT, 'studies/clinic-mixup/film-v3/Dino_Clinic_Scene_v3_Preview.mp4')
    require(digest(preview_path) == preview['sha256'] and preview_path.stat().st_size == preview['size_bytes'],
            'Preview differs')

    approval = safe_path(ROOT, contract['approval']['record']).read_text()
    require(contract['approval']['director_quote'] in approval and master['sha256'] in approval,
            'Approval not bound to accepted output')
    require(contract['quality_gates']['normal_speed_browser_playback'].startswith('not performed'),
            'Unperformed browser test misreported')
    require(not contract['permissions']['main_merge_authorized'] and
            not contract['permissions']['pages_publication_authorized'], 'Publication scope differs')

    # Check local Markdown navigation without interpreting external links or anchors.
    manual = ROOT / 'docs/clinic-production'
    linked = 0
    for path in manual.glob('*.md'):
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text()):
            if '://' not in target and not target.startswith('#'):
                require((path.parent / target.split('#')[0]).is_file(),
                        'Broken manual link: ' + target)
                linked += 1
    return {'status': 'passed', 'bound_source_files': len(contract['source_bindings']),
            'dialogue_lines': 8, 'caption_cues': 13, 'storyboard_frames': 10,
            'shot_intervals': len(shots), 'master_parts_checked': 15,
            'exact_export_recipes': 35, 'local_manual_links_checked': linked,
            'scope': 'Contract/source/evidence/media-part checks; not a new visual or player review'}


def smoke(source_root, contract):
    source_root = source_root.resolve()
    inventory = json.loads(safe_path(source_root, 'SOURCE_INVENTORY.json').read_text())
    require(len(inventory) == contract['reproduction']['source_zip_inventory_count'],
            'Extracted source inventory count differs')
    for row in inventory:
        path = safe_path(source_root, row['path'])
        require(path.stat().st_size == row['size_bytes'] and digest(path) == row['sha256'],
                'Extracted source differs: ' + row['path'])
    code = """import sys,json,hashlib
from pathlib import Path
source=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(source/'studies/clinic-mixup/film-v3'))
import build
out={}
for t in [13.8,33.3]:
    image=build.render(t)
    assert image.size==(1600,900) and image.mode=='RGB'
    out[str(t)]=hashlib.sha256(image.tobytes()).hexdigest()
print(json.dumps(out))
"""
    process = subprocess.run([sys.executable, '-c', code, str(source_root)],
                             cwd=source_root, text=True, capture_output=True, check=True)
    frames = json.loads(process.stdout)
    require(frames == contract['reproduction']['rgb_sha256'], 'Fresh-source RGB samples differ')
    return {'status': 'passed', 'source_inventory_files': len(inventory),
            'fresh_process_rgb_sha256': frames,
            'scope': 'Two raw RGB renders from original extracted source; no full encode or player test'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--contract', type=Path, default=DEFAULT_CONTRACT)
    parser.add_argument('--smoke-source', type=Path)
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    try:
        contract = json.loads(args.contract.read_text())
        result = verify(contract)
        result['contract_sha256'] = digest(args.contract)
        if args.smoke_source:
            result['source_smoke'] = smoke(args.smoke_source, contract)
        rendered = json.dumps(result, indent=2) + '\n'
        if args.receipt:
            target = args.receipt.resolve()
            require(not target.is_relative_to(ROOT / 'studies') and
                    not target.is_relative_to(ROOT / 'archives'), 'Cannot overwrite historical evidence')
            require(target != args.contract.resolve(), 'Cannot overwrite contract with receipt')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(rendered)
        print(rendered, end='')
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        print('Verification failed: ' + str(error), file=sys.stderr)
        if isinstance(error, subprocess.CalledProcessError) and error.stderr:
            print(error.stderr, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
