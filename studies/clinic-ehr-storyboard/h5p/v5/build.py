"""Build the editable Woodland Clinic prototype from the v3 H5P package."""
import io
import json
import subprocess
import tempfile
import uuid
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent


def widget(library, title, params):
    return {
        "library": library,
        "params": params,
        "subContentId": str(uuid.uuid5(uuid.NAMESPACE_URL, "woodland/v5/" + title)),
        "metadata": {"title": title, "license": "U", "contentType": library.split()[0][4:]},
    }


def forms_image():
    image = Image.new("RGB", (1000, 570), "#edf4ef")
    draw = ImageDraw.Draw(image)
    normal = ImageFont.truetype("DejaVuSans.ttf", 28)
    bold = ImageFont.truetype("DejaVuSans-Bold.ttf", 30)
    draw.text((34, 26), "Which detail did Dino already give?", font=bold, fill="#183a30")
    draw.text((34, 73), "Compare the forms and tap a field on the nurse’s form.", font=normal, fill="#183a30")
    for x, heading, last in [(34, "Reception form", "Checked in"), (517, "Nurse’s form", "Ready for visit")]:
        draw.rounded_rectangle((x, 136, x + 445, 527), radius=16, fill="#ffffff", outline="#89a69b", width=3)
        draw.text((x + 24, 154), heading, font=bold, fill="#183a30")
        for y, label, value in [(222, "Record number", "MR-1042"), (320, "Address", "12 Fern Lane"),
                                (418, "Visit status", last)]:
            draw.line((x + 24, y - 10, x + 420, y - 10), fill="#bfd1c6", width=2)
            draw.text((x + 24, y), label, font=normal, fill="#436059")
            draw.text((x + 24, y + 36), value, font=bold, fill="#183a30")
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return buffer.getvalue()


def hotspot(y, label, detail):
    return {
        "position": {"x": 91.5, "y": y, "legacyPositioning": False},
        "header": label,
        "alwaysFullscreen": True,
        "content": [widget("H5P.Text 1.1", label + " explanation", {"text": "<p>" + detail + "</p>"})],
    }


def set_scene(node, title, body):
    node["type"]["metadata"]["title"] = title
    elements = node["type"]["params"]["presentation"]["slides"][0]["elements"]
    elements[1]["action"]["params"]["text"] = body


def build(output):
    with zipfile.ZipFile(HERE.parent / "v3/Woodland_Clinic_Editable.h5p") as source:
        files = {name: source.read(name) for name in source.namelist()}
    manifest = json.loads(files["h5p.json"])
    data = json.loads(files["content/content.json"])
    graph = data["branchingScenario"]
    nodes = graph["content"]

    files["content/images/compare-forms.png"] = forms_image()
    nodes[8]["type"] = widget("H5P.ImageHotspots 1.10", "Inspect the two forms", {
        "image": {"path": "images/compare-forms.png", "mime": "image/png", "width": 1000, "height": 570},
        "backgroundImageAltText": "Which detail did Dino already give? Both forms show MR-1042 and 12 Fern Lane. "
                                  "Reception status is Checked in. Nurse’s status is Ready for visit.",
        "iconType": "icon",
        "icon": "plus",
        "color": "#175942",
        "hotspots": [
            hotspot(46, "Record number", "Both desks use MR-1042 to find the right record. "
                                        "Which detail did Dino have to say twice?"),
            hotspot(63, "Address", "You found it. Both forms show 12 Fern Lane. "
                                   "Dino said the same address to Bird and Rabbit Nurse."),
            hotspot(80, "Visit status", "The status changes as Dino moves between desks. "
                                        "Look for the same detail that Dino gave both staff members."),
        ],
        "hotspotNumberLabel": "Field #num",
        "closeButtonLabel": "Close field",
    })
    nodes[8]["showContentTitle"] = True
    nodes[1]["type"]["metadata"]["title"] = "Choose the nurse’s workflow"
    question = nodes[1]["type"]["params"]["branchingQuestion"]
    question["question"] = "<p>What should Rabbit Nurse do at the second desk?</p>"
    question["alternatives"] = [
        {"text": "Ask Dino for his address again.", "nextContentId": 2, "feedback": {}},
        {"text": "Open the shared record, verify Dino’s identity and check the saved address.",
         "nextContentId": 4, "feedback": {}},
        {"text": "Use a saved address from the name search without verifying Dino’s identity.",
         "nextContentId": 3, "feedback": {}},
    ]
    set_scene(nodes[2], "A second paper form", "<h3>Second form completed</h3>"
              "<p><strong>Reception</strong> · 12 Fern Lane</p>"
              "<p><strong>Nurse’s form</strong> · 12 Fern Lane, written again</p>"
              "<p>Dino repeats the address and Rabbit Nurse copies it onto another form.</p>")
    set_scene(nodes[3], "A different patient’s record", "<h3>Wrong record opened</h3>"
              "<p><strong>Dino’s reception form</strong> · MR-1042 · 12 Fern Lane</p>"
              "<p><strong>Record opened by name</strong> · MR-1047 · 5 Willow Lane</p>"
              "<p>The search returned a patient with a similar name. Without an identity check, "
              "the nurse could carry the wrong address into this visit.</p>")
    set_scene(nodes[4], "One verified shared record", "<h3>Match confirmed</h3>"
              "<p><strong>Shared record</strong> · MR-1042 · 12 Fern Lane</p>"
              "<p>You suggest a shared electronic health record (EHR). Bird enters the address once.</p>"
              "<p><strong>Nurse</strong> “I’ll find your record by MR number, confirm your identity and check your saved address.”</p>"
              "<p>Which plan sets up a trial the clinic can evaluate?</p>")
    graph["startScreen"]["startScreenSubtitle"] = (
        "<p>Watch Dino check in at both desks. Inspect the two forms, then decide what Rabbit Nurse should do. "
        "Use the button at the top right to continue. If audio is quiet, press Play.</p>"
    )
    manifest["preloadedDependencies"].extend([
        {"machineName": "H5P.ImageHotspots", "majorVersion": 1, "minorVersion": 10},
        {"machineName": "H5P.Text", "majorVersion": 1, "minorVersion": 1},
    ])
    # The hotspot now reveals the repeated field, replacing the narration that gave it away.
    del files["content/audio/scene-3.mp3"]
    files["h5p.json"] = json.dumps(manifest, indent=2).encode()
    files["content/content.json"] = json.dumps(data, ensure_ascii=False, indent=2).encode()
    with tempfile.TemporaryDirectory() as work:
        staging = Path(work)
        for name, payload in files.items():
            path = staging / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(payload)
        output.unlink(missing_ok=True)
        subprocess.run(["zip", "-q", "-9", "-X", "-D", "-r", str(output), "h5p.json", "content"],
                       cwd=work, check=True)


if __name__ == "__main__":
    import sys
    build(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "Woodland_Clinic_v5.h5p")
