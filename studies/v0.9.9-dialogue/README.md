# Dialogue review v0.9.9

The director approved both final exports on November 30, 2026 (“perfect looks good”). These performances complete the two-line dialogue milestone and extend the approved v0.9.8e greeting. Kindness.wav is the unaltered 24 kHz mono PCM excerpt from sample 690000 through 755999 of studies/v0.9.7-depth/media/kindness.wav. The voice says “Let’s make room for everyone.” The fox take uses the original locked CPU model, v1.1 style bank and speed 1. Fox_spec.json and Fox_timing.json preserve the synthesis inputs and predicted word timings. For fresh synthesis use the v0.9.7-depth production generator with Fox_spec.json as its spec in a separate writable study, using the v0.9.5-mentor npm runtime.

Run python render.py Kindness and python render.py Fox with FFmpeg, Python, OpenCV, NumPy and Pillow. The sibling v0.9.8-acting body atlas supplies the poses. The gesture peaks on “everyone” or “jumps.” The reduced fox gesture uses the first three poses. Both final MP4s passed full audio/video decoding. The face, chin, shoulder and hand were inspected across encoded frames. Chromium playback evidence is saved in playback.json.

[Play the kindness line](Dino_Kindness.mp4) · [Play the fox sentence](Dino_Fox.mp4)

From this directory, run `sha256sum -c SHA256SUMS` to check the recorded media, renderer, timing and evidence.
