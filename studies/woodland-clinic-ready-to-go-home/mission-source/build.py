import argparse
from base64 import b64encode
from io import BytesIO
import json
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

from PIL import Image

build = Path(__file__).parent
root = build.parent
parser = argparse.ArgumentParser(description="Build the standalone Mission 1 HTML.")
parser.add_argument("--workbook", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
namespaces = {
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
}
with ZipFile(args.workbook) as workbook:
    contents = ElementTree.fromstring(workbook.read("content.xml"))
sheet = contents.find(".//table:table[@table:name='q43']", namespaces)
rows = []
for row in sheet.findall(".//table:table-row", namespaces):
    cells = [" ".join("".join(p.itertext()) for p in cell.findall("text:p", namespaces)).strip()
             for cell in row]
    if any(cells):
        rows.append([cell for cell in cells if cell])

def parse_response(row):
    label, count_2024, percent_2024, count_2025, percent_2025, *_ = row
    return {
        "label": label,
        "values": [
            [int(count_2024), int(percent_2024.rstrip("%")) / 100],
            [int(count_2025), int(percent_2025.rstrip("%")) / 100],
        ],
    }

survey = {
    "years": [int(year) for year in rows[2]],
    "responses": [parse_response(row) for row in rows[3:6]],
    "total": parse_response(rows[6]),
}
assert survey["years"] == [2024, 2025]
assert survey["responses"][2]["values"] == [[8389, 0.23], [8023, 0.24]]
assert survey["total"]["values"] == [[36357, 1.0], [33204, 1.0]]
assert "Respondents who stated they did not need any support have been excluded" in rows[7][0]

def encode_preview(path, max_size):
    art = Image.open(path).convert("RGB")
    art.thumbnail(max_size, Image.Resampling.LANCZOS)
    out = BytesIO()
    art.save(out, "WEBP", quality=85, method=6)
    return b64encode(out.getvalue()).decode("ascii")

html = (build / "mission-template.html").read_text()
html = html.replace("@@SURVEY@@", json.dumps(survey, ensure_ascii=False, indent=2))
html = html.replace("@@CAST@@", encode_preview(
    root / "character-lineup-v1.png", (960, 640)))
html = html.replace("@@DINO@@", encode_preview(root.parents[1] / "characters" / "DINO-001" / "approved" / "hero.png", (480, 480)))
assert "@@" not in html
args.output.write_text(html)
print(json.dumps(survey), len(html))
