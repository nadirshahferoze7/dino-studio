"""Build an offline HTML experience with embedded WebP sprites and MP3 audio."""
from pathlib import Path
import base64
from io import BytesIO
import json
import subprocess
from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt

root = Path(__file__).resolve().parents[1]
media = {}

def embed(name, mime, data):
    media[name] = f'data:{mime};base64,' + base64.b64encode(data).decode('ascii')

def add_image(name, file, max_size, quality):
    img = Image.open(root / file)
    if '/' in name:
        rgba = np.array(img.convert('RGBA'))
        inside = rgba[:, :, 3] > 150
        depth = distance_transform_edt(inside)
        rim = inside & (depth <= 6)
        if np.any(depth > 6):
            nearest = distance_transform_edt(depth <= 6, return_distances=False, return_indices=True)
            source = rgba[nearest[0][rim], nearest[1][rim], :3]
            rgba[rim, :3] = (rgba[rim, :3].astype(float) * .28 + source * .72).astype(np.uint8)
        rgba[:, :, 3] = np.minimum(rgba[:, :, 3], np.clip((depth - .45) / 1.6, 0, 1) * 255)
        img = Image.fromarray(rgba)
    img.thumbnail(max_size, Image.Resampling.LANCZOS)
    encoded = BytesIO()
    img.save(encoded, 'WEBP', quality=quality, method=6)
    embed(name, 'image/webp', encoded.getvalue())

add_image('room', 'art/clinic-room.png', (1400, 950), 84)
for key, prop in [('band','wristband-dino'),('wrong','card-mismatch'),('matched','card-confirmed')]:
    add_image(key, f'art/{prop}.png', (740,370), 91)

used = {
    'dino': 'waiting relief speaks-open speaks-narrow raises-wrist reads-card concern raises-hand nods',
    'nurse': 'idle speaks listens checks-card offers-card reassures',
    'fox': 'seated looks-over',
}
for actor, names in used.items():
    for name in names.split():
        add_image(f'{actor}/{name}', f'art/{actor}/{name}.png', (320,320), 83)
for line in json.loads((root/'spec.json').read_text())['lines']:
    key = line['key']
    if key == 'fox-waiting':
        continue
    data = subprocess.check_output(['ffmpeg','-v','error','-i',str(root/'audio'/f'{key}.wav'),'-codec:a','libmp3lame','-b:a','56k','-f','mp3','-'])
    embed(key, 'audio/mpeg', data)
template = (root/'production/experience.html').read_text()
assert template.count('__MEDIA_DATA__') == 1
(root/'index.html').write_text(template.replace('__MEDIA_DATA__', json.dumps(media,separators=(',',':'))))
