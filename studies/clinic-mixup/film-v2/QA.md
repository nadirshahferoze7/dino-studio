# Film v2 review status

This is a 55-second, 1600×900, 24fps limited 2.5D director review scene. Final creative approval is pending.

## Completed production checks

- Source storyboard compositions, prop ownership, anatomical left wristband, waiting fox, speaker/listener intention and corrected card through the ending were inspected.
- Ten connected-layer composites, native face strips, consecutive speech/rest drawings and both name/date close-ups inspected. Badges, eye interiors, wristband and card text alpha holes were corrected.
- The first cross-pose closed-mouth approach made visible seams; retained under `rejected`. Replaced with exact-pose matched closed-muzzle edits and source-pixel opaque openings.
- A painted partial-lid prototype made a horizontal bar through Dino's eye. Retained as rejected sequence evidence and first-pass movie. The delivered cut keeps original eye contours and bounded gaze, without full reconstructed blinks.
- The fox's near mouth corner was bounded with a smooth aperture-height cap so the philtrum cannot create an exaggerated lower spike.
- 306 connected-body deformation samples: minimum Jacobian 0.9308276, maximum source displacement 7.78089px, no folding. Wide-shot feet (and the seated fox's foot/chair base) remain unchanged within one 8-bit level; large alpha-component counts stay stable. Waist-up drawings contain no visible soles and are excluded from ground-contact assertions.
- Eight-second comparison hold (19–27s), corrected-card hold (38.4–42.3s), exact dialogue/captions and relaxed closing silence preserved.

Final encode validation is recorded in `evidence/verification.json`: full decode, 1320 frames, exact duration, original source recording hashes, bit-for-bit AAC match to the unchanged original-PCM reference mix at -1dB headroom, and silent intervals. `package.py` refuses a failed check. Encoded contact-sheet samples are evidence from the actual movie rather than only renderer stills.

## Review limitations

The production host's Chromium wrapper points to a missing executable. Normal-speed browser/player playback was **not performed**. Sequential enlarged frames, encoded samples and full media decode were checked; these are not claimed as a substitute for human motion review. The final director review remains necessary. No music/ambience was added. This is source-image animation with intentional cuts, not a full 3D rig.

## Git durability

Earlier storyboard and accepted v4 baseline are remotely backed up. This new film-v2 payload is locally committed, but its remote Git transfer was blocked by automatic approval review, which requires explicit user confirmation naming `https://github.com/nadirshahferoze7/dino-studio` as the destination for the new source, artwork, video and Markdown notes. That confirmation was asked; no bypass or alternate Git write route was attempted. The remote film-v2 branch was created at the storyboard base only. Do not call the new film remotely backed up until the transfer and hash verification succeed.

## Portable source restoration

The source ZIP passed CRC and every inventoried file's SHA-256/size check. A fresh extraction, in a separate directory and Python process, regenerated the nurse acknowledgement frame at33.3s and the corrected fox speech frame at46.1s. Both RGB frames match the original source renderer exactly. See evidence/source-restoration.json. The source package contains the reviewed MP4, editable Python/JSON/SRT, all required selected storyboard PNGs, original WAVs/timings, connected layers, generated production patches, relevant character/voice/acting notes and retained failed-study evidence.
