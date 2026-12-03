# Dino — calmer conversation v3

12-second revision of the accepted listening/answering direction. Original voice recordings, script, caption times, room and accepted resting artwork reused. No new image generation, voice generation, speed change or pitch change.

## Changes

- Neighbouring vowel cues form broader syllabic openings; consonants do not repeatedly close and reopen the mouth. Nearby vowel events are grouped within 190ms, shaped with broad pulses and smoothed over 55ms. Mouth aperture has lower amplitude. Small opaque mouth pixels are resampled into the aperture, rather than fading a large open mouth over a closed one.
- Dino looks briefly away/down to prepare his answer, returns attention to the nurse before speech, and makes a small recall glance near the birthday phrase. Eyes lead the head adjustment.
- Head acknowledgement, attentive upper-body lean, preparation breath and one restrained hand emphasis use continuous bounded source-pixel warps. Feet remain fixed. The nurse has question emphasis, attentive listening, and small acknowledgements after the name and after the completed answer.
- Gestures have authored onset, peak and recovery. There is no repeating idle motion loop.

This remains limited image-based animation and a review study, not a full facial/skeletal rig. Blink and eyebrow acting are not added in this version. Hands make small connected movements from existing art; no new anatomical hand pose is claimed. Full film v1 remains rejected; this study has not yet been extended to its remaining scenes.

## Run

From repository root: `python3 studies/clinic-mixup/acting-v3-conversation/build.py`. Requires Python 3, Pillow, NumPy, SciPy, FFmpeg and DejaVu Sans at the path set in the script. Assets resolve from sibling clinic folders, including `acting-v2-test/listening-source.png`. Open index.html for saved MP4 playback/replay. `--faces` produces a face check without encoding a film. Existing v2 remains untouched and linked for comparison.

## Review evidence

See evidence/qa.json and motion-checks.json. Counts of mouth-opening peaks quantify the authored envelope, not biological syllable counts or perceptual naturalness scores. Visual approval remains the director's decision. No physical-device or subjective auditory-quality score is claimed.
