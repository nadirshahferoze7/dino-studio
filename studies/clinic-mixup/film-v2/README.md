# Dino Spots the Clinic Mix-Up — scene v2

55-second limited 2.5D animated director review, built from the accepted dialogue storyboard. This remains a review cut; official-master approval is pending.

## Build

Free runtime: Python 3.12, Pillow, NumPy, SciPy, OpenCV 4.11.0.86 (`opencv-python-headless`), FFmpeg with libx264/AAC and DejaVu fonts. From this folder:

```bash
python3 build.py --stills
python3 build.py
```

An isolated OpenCV install can be added with `PYTHONPATH=/path/to/runtime_deps`. No voice model download, service credentials or inference is required. The original eight recorded WAVs are in `../audio`, phoneme timings in `../timing`, and accepted storyboard sources in `../storyboard-v1/frames`. Preserve these adjacent folders when transferring this source. `prepare_layers.py` regenerates the 22 alpha mattes using a seeded GrabCut workflow. Production PNG layers are already included, so matting is not required for rendering.

`build.py` controls cuts, pauses, captions, original PCM mixing, planted body motion, neck response, small phrase gestures, bounded gaze with original eye contours. `face_controls.py` uses matching resting-muzzle patches and opaque resampled speech openings. These are limited image-based performances, not a fully articulated 3D rig. The quiet comparison is 19–27s; corrected details hold at 38.4–42.3s. All eight voices retain their original recording, rate, pitch and speed; mix headroom is -1dB. No score or synthetic ambience obscures the dialogue.

Painted eyelid reconstruction was rejected after sequential close-up inspection showed a horizontal eye bar. This review retains clean source-eye contours with bounded gaze; it does not claim full eyelid blinks.

The review HTML plays the MP4 with its burned-in captions. The SRT is separately editable. Source ZIP includes this folder and the exact adjacent storyboard, WAV and timing dependencies.

## Artwork and provenance

The original ten storyboard PNGs remain unmodified. `assets/layers` preserves their RGB pixels with derived alpha. `assets/clinic-clean-plate.png` is a generated clean-room production plate, edited from the storyboard to remove all three characters and their foreground chair/shadows while retaining the room. `assets/muzzle-atlas-open.png` assembles original cropped muzzles; `muzzle-atlas-closed.png` is a matching mouth-only generated edit with the original cell layout. The map records each source rectangle. `nurse-ack-rest-reference.png` is the source crop (1180,340,1320,447) from shot 06 enlarged to840x642; `nurse-ack-open.png` is its mouth-only speaking edit. Only a small lower-mouth patch from this edit is used. Generated full images are production derivatives, not new canonical character masters. Meaningful failed mouth patch work is retained under `rejected`.

Human direction: storyboard accepted for this production on 2026-12-03; existing v4 connected-body baseline and selected Voice B accepted earlier. No final-film approval is inferred. The Chromium wrapper on the production host lacks its underlying executable; full real-time playback must not be claimed from FFmpeg decode or contact sheets alone. See QA.md for checks actually completed.
