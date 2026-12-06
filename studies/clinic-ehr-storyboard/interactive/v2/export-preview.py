"""Package the narrated lesson as an offline HTML file for creative review."""
from base64 import b64encode
from json import dumps
from pathlib import Path
from sys import argv

here = Path(__file__).resolve().parent
previous = here.parent / "v1"
html = (here / "index.html").read_text()

for label, stylesheet in [("../v1/lesson.css", previous / "lesson.css"),
                          ("narration.css", here / "narration.css")]:
    html = html.replace(f'<link rel="stylesheet" href="{label}">',
                        f"<style>\n{stylesheet.read_text()}</style>")

media = {}
for folder, extension, mime in [(previous / "panels", "webp", "image/webp"),
                                (here / "audio", "mp3", "audio/mpeg")]:
    files = [folder / f"scene-{number}.{extension}" for number in range(1, 7)]
    media[extension] = ["data:" + mime + ";base64," + b64encode(file.read_bytes()).decode()
                        for file in files]

scripts = ["const embeddedMedia = " + dumps(media) + ";"]
for source in ("spoken.js", "audio-cues.js", "lesson.js"):
    html = html.replace(f'<script defer src="{source}"></script>', "")
    script = (here / source).read_text()
    scripts.append(script.replace('`../v1/panels/scene-${index + 1}.webp`', "embeddedMedia.webp[index]")
                         .replace('`audio/scene-${index + 1}.mp3`', "embeddedMedia.mp3[index]"))

storyboard = "https://github.com/nadirshahferoze7/dino-studio/blob/dcdf95025bf6ab7e2d1f4e749afb657b5a80ba0e/studies/clinic-ehr-storyboard/Dino_EHR_Storyboard_v3.pdf"
html = html.replace("../../Dino_EHR_Storyboard_v3.pdf", storyboard)
html = html.replace("</body>", "<script>\n" + "\n".join(scripts) + "\n</script>\n</body>")
Path(argv[1]).write_text(html)
