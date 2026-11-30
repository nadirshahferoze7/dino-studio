# Greeting revision v0.9.8e

Rebuilt the greeting with complete head drawings and a voice-driven jaw opening. Reviewed encoded frames during the raised-hand gesture. Chromium played each export to the end twice with zero reported dropped frames. Director approved the raised-hand greeting and speaking smile on 2026-11-29 as the performance reference for the first full kindness dialogue line.

To verify the six recorded hashes, run `sha256sum -c studies/v0.9.8e-greeting/SHA256SUMS` from the repository root. For a rebuild, work in a scratch checkout to preserve the approved encodes. From the repository root run `python studies/v0.9.8e-greeting/build.py` with Python, NumPy, OpenCV, Pillow and FFmpeg installed. The source atlas and voice recording are included.

To reproduce the alternate encode, run the following in the greeting folder.

```sh
ffmpeg -i Dino_Greeting.mp4 -c:v libvpx-vp9 -crf 25 -b:v 0 -c:a libopus Dino_Greeting.webm
```
