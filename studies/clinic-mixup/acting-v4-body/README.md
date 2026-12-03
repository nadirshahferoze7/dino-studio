# Clinic conversation v4 — connected body movement

12-second review candidate responding to the director's feedback that the rabbit is rigid and Dino's movement feels separate from his body. Preserves the v3 listening artwork, facial/mouth logic, dialogue, caption timing and original locked voice recordings.

Both characters now have authored small weight shifts, chest/shoulder breathing and linked torso/neck movement. The rabbit's forearms respond during her question and lower slightly as she listens, with a restrained acknowledgement after Dino's reply. Dino's drawn hands stay connected to his hips; no free hand gesture is fabricated from this contact pose. Motion is non-looping and asynchronous. Feet are fixed at the original contact rows. The continuous source-pixel deformation is inverted before one premultiplied-alpha image resample, preventing separate sliding body patches and bright interpolation fringes.

This is bounded 2D animation from existing artwork, not a fully articulated skeletal rig. Blink/brow acting and full-film rebuild remain pending. Director approval is required before treating this candidate as accepted. Prior versions are preserved.

## Rebuild

From this folder run `python3 build.py`. Requires Python 3, NumPy, SciPy, Pillow and FFmpeg. Set F near the top of build.py to a local DejaVu Sans TTF path if needed; the default is the installed Linux system font. Assets resolve relative to the adjacent clinic art/audio/timing folders included in the source ZIP. No voice synthesis, external service, image generation, model download or browser is needed to render. Open index.html for prerecorded playback.

## Validation

See evidence/verification.json and each actor's deformation-check.json. The rejected first arm-compression render is preserved with a reason. Structure checks support review; they do not establish naturalness or creative approval. Browser playback was blocked by the current browser policy; no fresh browser-playback claim is made.

## Director acceptance — 3 December 2026

The director accepted this body-movement direction (“ok good work”). v4 is the body-motion baseline, alongside the accepted listening face and recorded Voice B. See APPROVAL.md. Earlier candidate/QA labels above describe the pre-review state; full-film rebuild remains pending.
