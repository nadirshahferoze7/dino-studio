# Artwork provenance and reusable edit briefs

## Contents

1. Preserved source and provenance boundary
2. Reference roles for a new storyboard
3. Reconstructed room-plate brief
4. Reconstructed mouth-edit briefs
5. Acceptance and retention

## 1. Preserved source and provenance boundary

The exact selected ten storyboard PNGs, closed-muzzle atlas, auxiliary nurse opening, room plate, original WAVs and corrected mattes are saved. Those bytes are sufficient to reproduce the accepted scene without generating artwork again.

storyboard-v1/image_prompts.json preserves the actual storyboard prompt strings and reference-path roles, including later frame09/10 card corrections. This is the primary prompt record. Its historical candidate-status string predates storyboard acceptance. Read storyboard-v1/APPROVAL.md for later status.

Verbatim tool prompts for the clean-room plate and auxiliary muzzle/acknowledgement edits were not found in the saved version source. The briefs below are **reconstructed reusable recipes inferred from retained inputs, outputs and compositor code**, not quotations of an original tool call and not deterministic image-generation scripts. A future agent must not fabricate missing historical generation parameters, seeds or model versions. Exact image generation is not claimed, even for preserved prompts.

## 2. Reference roles for a new storyboard

Use explicit roles instead of an unordered pile of images:

- Approved hero/turnaround and accepted listening face: identity authority, rounded muzzle, eye shape, accessories and anatomy.
- Established arrival frame: room layout, window/light, screen positions, scale, fox chair and visual style.
- Fox seated reference: same animal/outfit/chair; remains seated.
- Exact wrong/correct cards and wristband: readable identity data and ownership/handedness.
- Previous accepted panel: continuity and the action's before-state.

In the actual storyboard record, reference_paths points to acting-v4-body/evidence/encoded-0.jpg, acting-v2-test/listening-source.png, art/fox/seated.png, art/card-mismatch.png, art/card-confirmed.png and art/wristband-dino.png. Frame01 became the continuity reference for later panels; frame08 edited frame05. Corrected09/10 variants preserve card continuity. The actual prompt string for each panel remains the authority for historical wording.

For a new panel, specify: output format/aspect ratio; target image; identity/continuity references; exact speaker line as context only; speaker action; listener action; expression trigger; gaze target; contact/prop state; what may change; and what must stay fixed. Ask for a small speaking mouth and closed listener mouths. Keep speech text out of the illustration itself; readable prop labels are intentional exceptions.

## 3. Reconstructed room-plate brief

Use only if a new scene needs a comparable plate. Do not replace the accepted clinic-clean-plate.png merely to rebuild this film.

> Edit the established woodland-clinic frame into an empty room plate. Preserve the exact architecture, round window, warm sunlight, shelves, examination furniture, wall/floor perspective and material style. Remove Dino, the rabbit nurse, the seated fox and his foreground chair, plus their contact shadows and any held cards. Reconstruct only the background/floor they occluded. Do not change the camera, crop, lighting, room geometry or add props, text or people. Return a full-frame image suitable for placing the saved whole-character foreground layers over it.

Removing the fox chair from the room matters because his connected layer includes its original pixels. Keep reconstructed background behind a cutout unobtrusive. Check at the actual composition scale for duplicate chair legs, shadows, edge ghosts and mismatched floor. Exact source is film-v2/assets/clinic-clean-plate.png,1918498bytes, SHA-256 e029948d2b923b6a0570cc48805be22e63a2919e73bac1acc374b8918f679b9a. The renderer normalizes it to1672×941 and adds its own soft contact shadows.

## 4. Reconstructed mouth-edit briefs

### Closed-mouth neutral

Use the exact pose's source crop, never an unrelated character/pose. For atlas work keep a separate machine map of source_box and atlas_box; do not rely on visual guessing after generation.

> Edit only the lip/open-cavity region of this exact character crop to a relaxed, softly closed listening mouth. Preserve the same camera angle, muzzle volume, nose/nostrils, cheek color, shading, texture, eyes, outer jaw contour and expression identity. No grin redesign, teeth, new anatomy or head rotation. Keep the lips small and calm. Return the same framing; leave everything outside the mouth region unchanged as closely as possible.

An image-edit request to preserve everything does not prove pixel preservation. The final gradient integration and compact support explicitly enforce native surroundings. A plausible generated crop is only an input, not a ready-to-fade facial overlay.

The saved closed atlas and muzzle-atlas-map.json contain eight actual pose-specific edits/registrations. film-v3/face_controls.py reads these exact bytes. The older open atlas remains in v2 as source history; the final primary cavity comes from native source drawings, with the nurse acknowledgement exception below.

### Nurse acknowledgement opening

> Use the exact neutral nurse acknowledgement crop as edit target. Open only the small mouth gently for “Thanks for speaking up.” Keep a compassionate, restrained expression. Preserve the pink nose, cream muzzle, cheek lighting, outer jaw contour, gaze and all surrounding pixels; do not create a broad smile, change head angle or add new teeth/tongue detail that alters the identity. Keep the same crop registration.

Saved files are nurse-ack-rest-reference.png and nurse-ack-open.png. The latter is normalized to140×107 at native box (1180,340,1320,447) in the final code. The narrow native-boundary solve integrates it; cavity-only speech avoids its surrounding skin lighting.

## 5. Acceptance and retention

Inspect the entire character and enlarged relevant detail. Check nose/outline, final mouth closure/opening, wrists/fingers/nails, exact card text, satchel side, scarf and chair. A thumbnail can hide amputated alpha or lighting seams. Preserve meaningful rejected variants and the reason for rejection.

For every future generation/edit save: actual prompt, reference roles/paths/hashes, target role, output bytes/hash, selected/rejected status and later approval scope. If a tool supplies a model/version/seed, record it as observed; do not invent one. Preserve original bytes before matting, resizing or color adjustment. Future exact reconstruction should depend on saved assets, not on a provider continuing to offer the same generator.
