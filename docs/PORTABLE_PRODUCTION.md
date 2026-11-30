# Portable production — no OpenAI required

## Restore the repository
On any production computer with Git and Python 3:
```sh
git clone --branch recovery/v0.9.8-acting https://github.com/nadirshahferoze7/dino-studio.git
cd dino-studio
python tools/verify_handoff.py --snapshot
sha256sum -c studies/v0.9.8e-greeting/SHA256SUMS
python tools/recover_archives.py --verify-only
python tools/recover_archives.py --out ../dino-recovered
```
For independent backup: `git bundle create ../dino-studio.bundle --all` from a full clone; validate with `git bundle verify ../dino-studio.bundle`. Restore with `git clone dino-studio.bundle dino-studio`. A bundle preserves tracked history, not GitHub settings, untracked files, or external dependencies. Save the dependency cache separately. These are instructions, not a claim that an external backup has been created.

## Playback without model or account
```sh
python -m http.server 8000
```
Open http://localhost:8000/ and versioned relative routes, including releases/v0.8.0/ and studies/v0.9.7-depth/. A production team may serve the same files on any static host. Keep relative folder paths. Existing Pages config is branch main/root; no custom backend required. Do not use historical v0.9.3 inference page for ordinary review.

The approved greeting plays directly from [its MP4](../studies/v0.9.8e-greeting/Dino_Greeting.mp4). Its [study README](../studies/v0.9.8e-greeting/README.md) gives the greeting-specific rebuild commands. The snapshot verifier checks the recorded historical commit. The greeting checksum list checks the current files.

## Rebuild existing voice performance from stored recordings
Use a scratch clone, Python 3, NumPy, Pillow, FFmpeg with libx264/libmp3lame and DejaVu fonts. The original scene script reads the stored WAV and timing files, not a speech model. From repo root:
```sh
python studies/v0.9.7-depth/production/scene.py
```
This writes derived media and evidence in place, so use scratch copy, not master. Compare decoded PCM and pose timing; encoded media hashes may vary with dependency versions. Original media remain authoritative. Historical scene script labels may still refer to candidate status; canonical voice.json controls approval.

## Generate new speech on a production CPU
Requires Node 24, npm, Python 3, NumPy, curl, network access to pinned public npm/Hugging Face assets on first setup. In scratch clone:
```sh
cd studies/v0.9.5-mentor/production
npm ci --ignore-scripts
cd ../../..
python studies/v0.9.5-mentor/production/prepare.py /absolute/path/to/model
python studies/v0.9.7-depth/production/blend.py /absolute/path/to/model
```
Verify the derivative style bank against canonical voice.json. The existing generate.mjs is scene-specific and preserves matching existing takes. For a new scene, copy its version folder to a new version, keep exact pinned runtime/model/settings, use a fresh spec and empty audio/timing output directories, adapt relative dependencies and scene renderer as required; never overwrite approved media. Run with DINO_MODEL=/absolute/path/to/model. Existing generator can run with --first for one-line gate. Do not claim acoustic forced alignment: timings are model-predicted.
A new studio may choose a compatible CPU runtime if the current dependencies disappear, but must validate identity, timing and audible results and obtain creative approval for any voice change.

## Animation and artwork
Versioned release READMEs contain exact commands. Existing archive extraction provides historical source packages. Use Python/Pillow/NumPy/OpenCV/SciPy, FFmpeg, Node native Canvas or browser Canvas as required by each release. Source images and pose sheets are retained; new art can be authored manually in any suitable 2D tool or generated using another provider. Preserve full character, matched camera, silhouette, colors and asymmetric accessories. Do not depend on ChatGPT image generation for playback or reconstruction from existing art.

## Quality gate
Check file integrity, original artwork/voice recipe, full rendered motion, frame boundaries, actual playback and narrow viewport; document physical-device and auditory verification separately. Keep all prior approved versions. A future producer must obtain director approval before replacing any master.
