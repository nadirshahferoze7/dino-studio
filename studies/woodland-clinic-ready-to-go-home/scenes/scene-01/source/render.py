import argparse
from base64 import b64decode
import json
from pathlib import Path
import os
import subprocess
import tempfile
from playwright.sync_api import sync_playwright

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Render Scene 01 from the storyboard art and audio stems.")
parser.add_argument("--audio-dir", type=Path, default=base)
parser.add_argument("--output", required=True, type=Path)
args = parser.parse_args()
audio_dir = args.audio_dir.resolve()
output = args.output.resolve()
metadata = json.loads((audio_dir / "timing.json").read_text())
fps = metadata["fps"]
duration = len(metadata["frames"]) / fps
bubble_time = metadata["cues"][1]["start"] - 0.16

def caption_time(seconds):
    centiseconds = round(seconds * 100)
    return f"0:{centiseconds // 6000:02d}:{centiseconds // 100 % 60:02d}.{centiseconds % 100:02d}"

caption_style = """[Script Info]
ScriptType: v4.00+
PlayResX: 1440
PlayResY: 810
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Dialogue,DejaVu Sans,42,&H00FCFAF6,&H00FFFFFF,&H690E1914,&H690E1914,0,0,0,0,100,100,0,0,3,9,0,2,90,90,53,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass = caption_style + "".join(
    f"Dialogue: 0,{caption_time(cue['start'])},{caption_time(cue['end'] + .14)},Dialogue,,0,0,0,,{cue['text']}\n"
    for cue in metadata["cues"]
)

command = [
    "ffmpeg", "-hide_banner", "-loglevel", "warning", "-y",
    "-f", "image2pipe", "-framerate", str(fps), "-vcodec", "mjpeg", "-i", "-",
    "-i", str(audio_dir / "dialogue.wav"), "-i", str(audio_dir / "room-tone.wav"),
    "-filter_complex",
    "[0:v]ass=captions.ass,format=yuv420p[v];"
    "[1:a]highpass=f=75,acompressor=threshold=0.15:ratio=2:attack=8:release=75,volume=1.18[speech];"
    "[2:a]volume=0.42[amb];[speech][amb]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]",
    "-map", "[v]", "-map", "[a]", "-ar", "48000", "-ac", "2",
    "-c:a", "aac", "-b:a", "144k", "-c:v", "libx264", "-preset", "medium",
    "-threads", "3", "-crf", "19", "-movflags", "+faststart",
    str(output),
]
with sync_playwright() as pw:
    browser = pw.chromium.launch(
        executable_path=os.getenv("CHROMIUM_EXECUTABLE") or None,
        args=["--no-sandbox", "--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"],
    )
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto((base / "shot.html").as_uri())
    page.evaluate("window.sceneReady")
    with tempfile.TemporaryDirectory(prefix="woodland-render-") as scratch:
        work = Path(scratch)
        (work / "captions.ass").write_text(ass)
        with subprocess.Popen(command, cwd=work, stdin=subprocess.PIPE) as ffmpeg:
            for index, amplitude in enumerate(metadata["frames"]):
                time = index / fps
                prev = metadata["frames"][max(0, index - 1)]
                after = metadata["frames"][min(len(metadata["frames"])-1, index + 1)]
                amplitude = .54 * amplitude + .25 * prev + .21 * after
                transition = max(0, min(1, (time - bubble_time) / .38))
                reveal = transition * transition * (3 - 2 * transition)
                frame = b64decode(page.evaluate("window.paintScene", [time, duration, amplitude, reveal]))
                ffmpeg.stdin.write(frame)
            ffmpeg.stdin.close()
            if ffmpeg.wait() != 0:
                raise RuntimeError("FFmpeg render failed")
    browser.close()
    if errors:
        raise RuntimeError(errors)
print(f"Rendered {len(metadata['frames'])} frames at {fps} fps")
