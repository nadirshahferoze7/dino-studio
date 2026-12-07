import argparse
import json
from pathlib import Path
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

source = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Regenerate the Scene 01 voice and ambience stems.")
parser.add_argument("--models", type=Path, default=source / "models")
parser.add_argument("--output-dir", type=Path, required=True)
args = parser.parse_args()
base = args.output_dir.resolve()
base.mkdir(parents=True, exist_ok=True)
voice = Kokoro(str(args.models / "kokoro-v1.0.onnx"), str(args.models / "voices-v1.0.bin"))
lines = [
    ("I know Dad needs physio.", 0.90, 0.40),
    ("Who do I call to book it?", 0.89, 0.53),
    ("And how will I get him there?", 0.88, 1.15),
]
start = 1.02
cues = []
segments = []
for text, rate, pause in lines:
    samples, sr = voice.create(text=text, voice="af_heart", speed=rate, lang="en-us")
    samples = np.asarray(samples, dtype=np.float32)
    active = np.flatnonzero(np.abs(samples) > 0.004)
    if not active.size:
        raise RuntimeError("TTS produced no audible speech")
    samples = samples[max(0, active[0] - 450): active[-1] + 750]
    edge = int(0.008 * sr)
    samples[:edge] *= np.linspace(0, 1, edge)
    samples[-edge:] *= np.linspace(1, 0, edge)
    samples *= 0.69 / max(np.max(np.abs(samples)), 0.01)
    stop = start + len(samples) / sr
    cues.append({"text": text, "start": start, "end": stop})
    segments.append((start, samples))
    start = stop + pause

duration = round(start + .18, 3)
dialogue = np.zeros(round(duration * sr), dtype=np.float32)
for ts, samples in segments:
    i = round(ts * sr)
    dialogue[i:i + len(samples)] = samples
sf.write(base / "dialogue.wav", dialogue, sr, subtype="PCM_16")

# Smoothed speech amplitude guides the small motion of the mouth.
fps = 24
rng = np.random.default_rng(121)
p = np.arange(len(dialogue)) / sr
bed = rng.standard_normal(len(dialogue))
low = np.convolve(bed, np.ones(55) / 55, mode="same")
room = 0.012 * low + 0.00035 * np.sin(2 * np.pi * 96 * p)
for place, strength in [(0.42, 0.018), (1.97, 0.005)]:
    texture = bed - np.convolve(bed, np.ones(8) / 8, mode="same")
    room += strength * texture * np.exp(-((p - place)/0.055)**2)
room *= np.minimum(1, p / 0.25) * np.clip((duration - p)/0.43, 0, 1)
sf.write(base / "room-tone.wav", room, sr, subtype="PCM_16")

frames = []
for n in range(int(np.ceil(duration * fps))):
    j = round(n / fps * sr)
    chunk = dialogue[max(0, j - 430):j + 430]
    rms = float(np.sqrt(np.mean(chunk**2))) if chunk.size else 0
    frames.append(round(min(max(0, rms - 0.011) / 0.19, 1), 4))
result = {"cues": cues, "duration": duration, "fps": fps, "frames": frames, "voice": "af_heart"}
(base / "timing.json").write_text(json.dumps(result, indent=2))
print(json.dumps({k:v for k,v in result.items() if k != "frames"}, indent=2))
