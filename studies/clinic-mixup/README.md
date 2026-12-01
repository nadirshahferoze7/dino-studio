# Dino Spots the Clinic Mix-Up

Asset checkpoint for a fictional interactive scene. Dino Alder is the protagonist. The player observes and compares close-ups of the wristband and care card. Dino voices the concern, and the rabbit nurse verifies the card. Dino Ash is the waiting fox patient. Only fictional names and dates are used.

## Assets
- Three character designs and 24 baseline-aligned transparent poses at 400 × 400. See poses.json for filenames, native foot line and pose order. The two original sheets are in art/source.
- An empty 1536 × 1024 clinic plate for camera pans, close-ups and layering sprites.
- Wristband, mismatched card and confirmed card as separate high-resolution PNGs in art.
- Eight prerecorded 24 kHz mono PCM WAVs and matching predicted phoneme and viseme timings. Dino uses locked Voice B v1.1. The nurse and fox voices are casting candidates.

## Assembly order
1. Show the full clinic. Place Dino at left and the nurse at right. Keep the fox in the waiting area.
2. Dino introduces himself. The nurse presents the wrong card. Show its close-up alongside Dino's wristband.
3. Pause for the observer to notice the differing names and birth dates. Dino speaks when prompted. The nurse listens, checks, and brings the matching card. Finish on Dino's relieved pose.

The pack contains key poses for staging, gaze changes, and dialogue. Add the on-screen card interaction, timed transitions and lip sync during scene assembly. Check the candidate Dino poses against the approved hero before final animation. His clinic band in the pose sheet is a visual prop. The evidence close-up is the separately rendered wristband PNG.

## Rebuild
Run the scripts in production with Pillow, NumPy and SciPy for artwork. Run generate.mjs from the repository with DINO_MODEL pointing to the verified v0.9.5-mentor model lock directory. Use the pinned npm runtime under v0.9.5-mentor/production. Add the approved dino_fenrir_michael_30_70.bin from v0.9.7-depth and af_heart.bin from the same pinned Kokoro revision. Keep the model outside the playback package. Audio and hash verification are recorded in SHA256SUMS and voice-banks.sha256.

## Playable prototype

Open index.html directly in a browser. The build embeds its media and supports captions, mute, restart, a retry choice, and the corrected identity card. Full-body poses provide illustrative mouth and gesture motion. This pass swaps key poses on a timer and does not claim phoneme-synchronized animation.

Rebuild with `python production/build-experience.py` (Pillow, NumPy, SciPy and FFmpeg). Run the browser flow at desktop and mobile widths, including both choices, retry, completion and replay.

## TestingClinicSimulationv0.1 checkpoint

Baseline for the clinic animation test. The scenario, recorded voices, evidence props, clue comparison, retry and replay are established here. The current animation swaps full-body poses on a timer. The next experiment tests a single six-second speaking beat using a stationary base pose, separate eye and mouth motion, and the existing voice timing. HyperFrames is planned for review and export.
