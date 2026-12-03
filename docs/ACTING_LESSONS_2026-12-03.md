# Clinic acting lessons — 3 December 2026

## Current decision

The director's response to v4 was “ok good work”; the agreed next baseline is v4 body movement, the accepted listening face and the existing recorded Voice B. This accepts this bounded 12-second exchange as the body-motion baseline. It does not approve a new canonical character master or the rejected 55-second film. The full clinic film still needs rebuilding around these lessons.

Latest study: `studies/clinic-mixup/acting-v4-body/`. Previous studies and meaningful failures remain preserved. See its `APPROVAL.md`, `README.md`, build code and evidence.

## What changed and why

| Iteration | Finding | Decision |
| --- | --- | --- |
| Clinic film v1 | Smile-heavy source poses and static listeners did not express the meaning of the dialogue. Technical playback success did not establish acting quality. | Preserve as rejected for acting; validate a short exchange before another full film. |
| Listening/answering v2 | A dedicated closed-mouth listening drawing was much better than distorting a smiling face. Direct smile compression damaged the muzzle. | Reuse the accepted listening drawing; keep the rejected deformation experiment for reference. |
| Conversation v3 | Mouth movement could be synchronized and still feel too fast. Opening/closing for every short cue looked busy. A translucent open-mouth overlay also failed. | Group nearby vowels, smooth the envelope, reduce aperture and resample opaque mouth pixels. Preserve the recorded voice. |
| Body v4, first pass | The rabbit still needed movement. A tight arm influence mask compressed the elbow; minimum sampled deformation Jacobian was 0.277. | Reject and preserve that render. Broaden the arm influence and reduce its rotation. |
| Body v4, final | The director accepted light, connected body movement after finding v3's rabbit rigid and Dino's movement detached from his body. | Keep v4 as the movement baseline. Make the pelvis, torso, shoulders, head and arms move together; keep foot and hand contacts intact. |

## Direct the thought, including the listener

| Moment | Acting direction |
| --- | --- |
| Nurse asks | Dino attends to her with a relaxed face and slight connected lean. |
| Dino understands | One small acknowledgement where the meaning warrants it. |
| Dino prepares | Eyes lead a brief thinking glance; attention returns before the reply; a small preparation breath supports speech. |
| Dino answers | Look mainly at the nurse. Use a restrained expression and a purposeful emphasis rather than constant activity. |
| Nurse listens | Her posture and attention respond to Dino. Acknowledge after understanding a point. |
| A turn ends | Mouth settles, gesture recovers, eye contact holds briefly, then allow a conversational pause. |

Eyes lead head turns and reaches. Give concern, reassurance and relief a trigger. Vary gaze sparingly and return to the partner. Avoid mechanical nod/blink/gesture loops. Preserve stillness. Dino's direction is gentle and observant, with occasional clear gestures.

## Reusable animation lessons

1. **A better neutral drawing can outperform more deformation.** Preserve the accepted listening face, nose, outer muzzle and silhouette. Secondary clinic artwork does not replace canonical hero/turnaround references.
2. **Lip sync and perceived movement speed are separate.** In v3, vowel events within 190 ms were grouped, broad pulses used a 115 ms width and the envelope was smoothed over 55 ms. Dino's envelope peaks fell from 25 to 8, nurse from 18 to 7. Those are authored-envelope statistics, not measured biological syllables or naturalness scores.
3. **Smaller opaque mouth movement is preferable to fading a large opening.** The failed translucent-mouth render remains in v3/rejected. Do not reintroduce that method.
4. **Body motion needs a connected origin.** In v4, authored pelvis shifts and torso rotation carry the upper body; chest breathing lifts shoulders and carries the neck/head. Local arm/neck motion is added to the inherited body movement.
5. **Protect contacts.** Foot displacement reaches exactly zero at the pinned sole rows. Dino's hands rest on his hips in the accepted drawing; moving a hand independently would break that contact. A future free gesture needs suitable source artwork or a demonstrated rig.
6. **Small motion still needs anatomy checks.** A narrow arm mask can compress an elbow even with modest rotations. Use broad overlapping influence, inspect the sleeves/elbows/wrists, and reject visible compression or folding.
7. **Resample the connected drawing once.** v4 inverts a smooth displacement field and samples premultiplied colour/alpha. This reduces disconnected moving patches and bright interpolation fringes. It remains bounded 2D image deformation, not a complete skeletal or facial rig.
8. **Separate creative and technical evidence.** Decode, hashes, fixed feet, component counts and deformation checks support review. They do not prove natural acting. Director feedback determines acceptance.
9. **Use short tests to settle one problem.** Establish face, then softer mouth/gaze, then connected body before extending the whole story. Keep accepted voice, script, room and timing stable during those comparisons.
10. **Do not regenerate approved assets to recover an interrupted delivery.** Inspect existing files, remote tree and hashes; recover missing bytes. A pending-transfer note or local commit alone is not a verified remote backup.

## Verified scope and limits

- v3 and v4 are each 12 seconds, 1280×720, 24 fps, 288 frames. Final MP4s fully decode.
- v3 encoded AAC is byte-identical to v2; v4 encoded AAC is byte-identical to v3. Original recordings are reused, with no recasting, pitch shift or speed change.
- v4: 97 deformation samples per actor; minimum sampled Jacobian 0.9692 for Dino and 0.7646 for nurse. In 25 actual sprite samples per actor, sole pixels and large alpha-component counts remain stable. Final encoded contact frames and enlarged rabbit joints were inspected.
- Standalone v3/v4 source archives passed CRC checks and fresh extracted-source sample renders. Font path configuration is documented; no full offline install/rebuild on a fresh Windows machine is claimed.
- Historical v3 browser play/replay evidence is preserved. Fresh v4 browser access was blocked by browser policy; do not invent a v4 browser-playback test or an auditory-quality score.
- Blink/brow acting, genuinely free hand gestures, more expressive poses and the revised complete film remain pending. No full 3D or skeletal rig is claimed.

## Production and restart

Use the existing free CPU path: Python, Pillow, NumPy, SciPy and FFmpeg. The current build does not use HyperFrames, Remotion or Blender. Prior missing Chromium/browser access is an environment constraint, not proof that those frameworks are unsuitable. Do not reopen tool selection or install extra frameworks to revise this accepted short study.

From repository root:

```bash
python3 studies/clinic-mixup/acting-v4-body/build.py
python3 studies/clinic-mixup/acting-v4-body/package.py --output /path/to/exports
python3 tools/verify_clinic_handoff.py
```

Read the version README for dependencies and font path. Play the recorded movie without synthesis or model loading. Next production task: extend the accepted speaking/listening behaviour into the remaining clinic story beats, preserving the quiet wristband/card comparison before Dino speaks. Do not label the old full film corrected before rebuilding and reviewing it.

The director explicitly requested Markdown documentation and Git backup of all this work on 3 December. That authorizes uploading these clinic production files to the existing dino-studio repository. Use the production branch; no main merge, Pages release or new Actions workflow is implied.

## Exact backup of deliveries

All 27 available clinic exports, original inputs and source boards can be restored using `python3 tools/restore_clinic_exports.py --output recovered-clinic-files`. The backup reuses existing identical bytes and preserves exact packaging metadata instead of duplicating artwork/audio across source ZIPs. All 27 original outputs were restored and SHA-256/size-verified during this session. See archives/clinic-exports/README.md and docs/clinic-handoff-manifest.json.

## Storyboard gate added by the director

Before a full film, show a sample image for each dialogue, including the listener and the important silent beats. Put the exact existing dialogue and short action notes alongside the image. Check card design/ownership, wristband side and the order of discovery, acknowledgement and relief across the whole sequence. Static approval sets direction; it does not prove animation quality. The first ten-frame storyboard lives at studies/clinic-mixup/storyboard-v1. Its new poses and expressions await director review.

## Storyboard-to-scene production

- Treat each approved card as an acting intention and composition. Animate its connected source drawing over a stable room; use a cut for a major pose or prop change. Moving the entire room with the character reads as camera drift rather than acting.
- Check a complete scene at final viewing size. Subpixel weight/breath motion can vanish at wide framing; the visible head response should inherit pelvis/torso/neck movement while feet remain planted. Keep label-reading close-ups much quieter.
- Close the mouth in silence. A neutral muzzle borrowed from another pose can leave pale seams, double lips and tongue remnants. A matching mouth-only edit of the exact source crop gives a better resting face. Preserve noses and the surrounding silhouette explicitly.
- Smooth nearby phoneme cues into syllables; warp the opaque source opening geometrically. Do not switch every token to a different pose or pulse a translucent mouth over a closed lip.
- Fit the lip as a continuous curve. Per-column dark-pixel minima can jump to a nostril/philtrum and make sharp spikes. Protect noses and inspect full aperture/rest/speech strips, particularly on a fox's dark muzzle.
- A matte can look plausible at thumbnail scale but punch holes through card text, badge or a dark eye. Inspect the final composited foreground at native size; preserve those interior regions as definite foreground.
- Listener reactions need a clear sequence: attention, comprehension, acknowledgement, then action. A short nurse close-up on “Thanks for speaking up” lets the reassurance precede the downward recheck.
- Readable identity comparisons are story beats. Preserve the full-name/date mismatch, eight seconds of quiet comparison, a separate corrected match hold, and the corrected card through the final exchange.
- A complete technical decode, body topology checks and frame-sequence inspection provide evidence, but do not equal normal-speed player inspection or director approval. Report exactly which checks were possible.

The accepted storyboard is production direction for film v2. A voiced, user-advanced panel experience remains a future **narrated interactive comic**. Film v2 is a new director review cut, not automatically an accepted master.

### Eye reconstruction gate
The first partial-lid overlay passed static thumbnails but made a horizontal bar across Dino's eye at blink apex. Inspect consecutive enlarged frames, including the maximum closure, before full encoding. For this limited 2.5D cut retain the accepted source contours and bounded gaze rather than claiming a full blink rig. The rejected first encode and sequential evidence remain available; the final cut omits that painted-lid overlay.

## Director screenshot corrections — mouth overlays and cut fingertips

Matching pose alone does not make a pasted muzzle seamless: v2 imported the generated crop's lighting across a rectangular area. The director found it visible on every speaker. The replacement first matches the resting lips to native skin using an aligned screened gradient solve, confined to a narrow lip-contour support; native boundary pixels remain exact. Only the dark/pink mouth cavity is resampled during speech. No surrounding skin rectangle is opacity-animated. Explicitly protect actual noses; a loose red/yellow threshold can misclassify cream muzzle skin and introduce a straight mask edge. Check lips in rest, half-open, peak speech and return, on every speaker/pose, at enlarged scale. Geometric closure alone was rejected because it distorted angled rabbit jaw contours.

Small brown nails must be definite foreground during matting. Coarse half-resolution segmentation cut fingers off in Dino poses01,03,09. Repair at native resolution against the original drawing, including nail-colour/foreground constraints and padded bounds. Compare all10 poses and test the actual fingertip alpha, not just whole-layer component counts. Preserve original RGB; neither smoothing the motion nor enlarging the crop can recover alpha already removed from the hand.

These are renderer/matte corrections; preserve accepted voice, captions, scene timing and connected body performance. Technical regressions support the director's review and do not establish artistic acceptance.
