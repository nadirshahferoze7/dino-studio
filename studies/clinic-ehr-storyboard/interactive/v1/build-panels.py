"""Export the artwork region of each director-approved v3 storyboard page."""
from hashlib import sha256
from pathlib import Path

import fitz
from PIL import Image

here = Path(__file__).resolve().parent
source = here.parents[1] / "Dino_EHR_Storyboard_v3.pdf"
destination = here / "panels"
expected = "d1d43ed2b851e60a21d7affd28fa071a9c1a9e0a00f595fe64c2cd330f1282e8"
if sha256(source.read_bytes()).hexdigest() != expected:
    raise SystemExit("Expected the exact approved v3 PDF.")
destination.mkdir(exist_ok=True)
with fitz.open(source) as storyboard:
    for number, page in enumerate(storyboard, 1):
        panel = page.get_pixmap(
            matrix=fitz.Matrix(2, 2), clip=fitz.Rect(26, 132, 454, 402), alpha=False
        )
        artwork = Image.frombytes("RGB", (panel.width, panel.height), panel.samples)
        artwork.save(destination / f"scene-{number}.webp", quality=90, method=6)
