# Dino Spots the Clinic Mix-Up — film v1

55-second director review cut, 1280 × 720, 24 fps, H.264/AAC. Original eight prerecorded lines, clear speaker captions, existing clinic artwork and whole-character poses. Dino uses the locked Voice B 30% Fenrir / 70% Michael recipe, original voice recordings. Supporting voices and secondary poses retain their prior candidate status. This is limited image-based animation, not full 3D or a newly approved character master.

The quiet comparison lasts **19–27 seconds**; Dino’s recorded concern begins at 27.2 seconds (first predicted phoneme 27.607). The correction remains visible from 38.4–42.3 seconds. No answer highlighting precedes the viewer’s opportunity to compare.

## Play and edit

Open `index.html` in a browser. The video and replay controls use local saved media; no synthesis/model download is required. `../index.html` retains the existing self-contained interactive lesson. `illustrated-story.html` uses the same scene list and rendered moments for a reading version.

Edit `scene-list.json` to change scene timing, captions and dialogue placement. The `scenes` objects carry stable IDs, story text, pose names and time bounds. `comparison` carries the lesson prompt/choices. `dialogue` carries recorded filenames, speakers and full text. The renderer and illustrated story consume this shared file. `make_timeline.py` reconstructs the initial timeline; it overwrites manual JSON edits, so run it only when intentionally resetting the timing.

## Rebuild the movie

Free open-source dependencies: Python 3, Pillow, NumPy, SciPy, FFmpeg with libx264; DejaVu Sans fonts. Production ran on Linux CPU. No Windows computer, Blender, paid inference, GSAP or HyperFrames needed.

From a clone or extracted source archive:

```sh
python3 -m pip install Pillow numpy scipy
python3 studies/clinic-mixup/film-v1/build.py
```

The script uses `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf`; adjust `FONT` in `build.py` for other operating systems. `--stills` makes only inspection images. Source assets remain in the sibling `art`, `audio`, `timing` and `animation-test` folders. The existing interactive HTML supplies its previously cleaned WebP proxy images. The concern shot ports the existing acting-test local pixel deformation to SciPy, using the original cleaned PNG and predicted visemes. Characters remain complete sprites with anchored feet and subtle breathing. Other dialogue uses authored whole-body pose changes; detailed mouth animation is concentrated on the concern shot.

`captions.srt`, `captions.vtt` and the visible film captions share the same JSON cues. Sentence boundaries use the source predicted word timings; these are not forced acoustic alignment. Source WAV samples are placed without overlap and attenuated uniformly by 1 dB in `dialogue-master.wav` for encoding headroom. No pitch or speed changes. One full-scale sample already exists in the original nurse greeting; source WAV files remain unchanged. No music masks the dialogue.

## Provenance and quality

Clinic assets recovered from `TestingClinicSimulationv0.1` commit `1ce763a` and compared with the supplied asset pack. Acting-test source recovered from the supplied ZIP (prior source commit `d11fdf7`). Original character reference hashes checked against `identity.json`; originals untouched. Source asset checksums and output checks are in `evidence/verification.json` and `SHA256SUMS`.

Local Chromium verification failed: `/usr/bin/chromium` exists but `/usr/lib/chromium/chromium` is absent. Consequently this cut does not rely on a browser renderer. Actual browser playback verification is recorded separately after publication; do not confuse FFmpeg decode with live browser playback or artistic approval.

## Final browser QA — 2 December 2026
Managed Chrome played the final MP4 from 0 to ended at 55 seconds, playbackRate 1, unmuted, no media error. Actual frames inspected across the sequence; eight-second comparison and corrected card readable. Replay restarted at 0.159s and advanced; Pause confirmed paused at 8.352s. Fox remains seated after a continuity jump was removed. No physical-device test or subjective listening-quality score claimed.
