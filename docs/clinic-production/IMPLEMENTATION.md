# Implementation of the accepted scene

## Contents

1. Source graph and coordinate systems
2. Artwork, mattes and room
3. Fixed native-skin face integration
4. Cavity-only speech
5. Syllabic speech envelope
6. Connected body and gaze
7. Fingertip repair
8. Camera, captions, sound and encode
9. Evidence boundaries

All numerical values below describe saved film-v3 source, not general defaults for other characters. Source code is authoritative for exact formulas and per-pose coordinates. scene-contract.json binds the code hashes and records the central constants.

## 1. Source graph and coordinate systems

| Source | Role |
| --- | --- |
| storyboard-v1/frames/01–10 PNGs | Accepted whole-scene drawings; original RGB for face and hand work |
| storyboard-v1/storyboard.json and image_prompts.json | Direction and generative provenance; prompts are not a deterministic image generator |
| film-v2/assets/clinic-clean-plate.png | Stable room with foreground characters/chair removed |
| film-v2/assets/layers/*.png and layers.json | Original 22 whole-character/prop RGBA layers with global origins |
| film-v2/assets/muzzle-atlas-closed.png and muzzle-atlas-map.json | Matching closed-mouth crops registered to eight speaking poses |
| film-v2/assets/nurse-ack-open.png | Speaking texture for the additional nurse acknowledgement close-up |
| film-v3/assets/layers.json and three replacement Dino PNGs | Native-resolution fingertip corrections for poses 01, 03, 09; other layers resolve to v2 |
| audio/*.wav, timing/*.json | Eight original recorded lines and predicted phoneme/word timing |
| film-v1/scene-list.json | Shared exact dialogue, captions, scene intent and future interaction metadata |
| film-v3/{face_controls,build,repair_hands,verify_faces}.py | Accepted compositor, renderer, repair and targeted regression checks |
| film-v3/{package,export_source}.py | Original finish/verification and portable archive assembly |

Paths in this table are relative to studies/clinic-mixup. The original portable ZIP contains the adjacent dependencies. Copying film-v3 alone is insufficient.

Use three coordinate spaces deliberately:

- **Native canvas:** 1672×941, origin top-left, x right, y down, pixels. Landmarks, mask search boxes, eye centers and body pivots use this space. The clean room is resized to this size by the renderer.
- **Layer coordinates:** local RGBA pixel coordinates. A layers.json origin [ox,oy] maps local [x,y] to global [x+ox,y+oy]. After changing cutout bounds, update origin and size together.
- **Output:** 1600×900 after crop/resize. Never feed output-space measurements into native face/hand controls without converting.

Box coordinates use [x0,y0,x1,y1], with right/bottom excluded by NumPy/Pillow slicing. Angles in control tracks are degrees; deformation uses radians. Time is seconds except original predicted timing JSON values in milliseconds. Audio placement uses 24,000 samples/second. Frame time is frame_index/24.

## 2. Artwork, mattes and room

The storyboard supplied useful complete poses, including clothing, props and facial intention. The film reused those drawings, rather than attempting a new 3D likeness or a disconnected puppet. A clean room plate was generated as a separate edit and retained. Verbatim storyboard prompts/references remain in storyboard-v1/image_prompts.json. Verbatim clean-plate and auxiliary face-edit prompts were not found in the saved production files; ARTWORK_RECIPES.md provides clearly labeled reconstructed briefs. The stored images are the exact reproduction source.

Original extraction is film-v2/prepare_layers.py. It selects per-character native bounding regions and definite-foreground ellipses, lines, rectangles and polygons; runs five GrabCut iterations at half size; keeps large components; upsamples alpha; and preserves the original RGB pixels. That speed optimization caused the later nail loss. It should not be blindly rerun over accepted v3 assets.

There are ten Dino poses, ten nurse poses and two fox poses. The fox's first pose remains in the background until the final composition. Props attached to a character remain within the whole connected layer. Card text, badge, dark eyes and nails need explicit foreground constraints; color similarity alone can create holes.

The room is stationary. Two soft ground ellipses are composited once: Dino (441,880,735,920), nurse (1215,885,1402,924), blur radius 10 native pixels. These are visual contact cues, not physically simulated lighting. Major pose changes are cuts, not optical-flow transitions between unrelated paintings.

## 3. Fixed native-skin face integration

### Problem being solved

The former mouth crop carried a different illumination pattern. Even when it matched the pose, its rectangular skin support became visible during speech. Reducing opacity, smoothing the envelope or changing mouth size could not remove the imported lighting rectangle.

The final compositor prepares a fixed resting face in a narrow lip support, then animates only cavity texture. It never fades a broad generated cheek/muzzle rectangle over the drawing. The final mouth painter does not change the character's alpha/silhouette.

### Registration and controls

face_controls.py defines eight primary pose/actor SPECS plus nurse pose 06 acknowledgement: nine controls total. Dino speaks in poses 01/03/06/09; nurse in 02/04/06/07; fox in 10. Each control has a mouth seed, tight search box, atlas/source registration and full native source. Several legacy corner values remain in SPECS; the final closed-mouth placement is read from muzzle-atlas-map.json, not a fresh corner warp.

The atlas is normalized to 1672×941, each atlas_box is cropped and resized exactly into its source_box. Nurse pose 06 reverses the usual use: the accepted drawing is the neutral face, and nurse-ack-open.png supplies the local speaking texture. Retain its saved 140×107 registration. Do not substitute a closed face from another pose.

### Domain construction

For each original/edit pair:

1. Identify dark native or edited lip pixels, G<155, within the authored tight search box.
2. Protect the actual nose before building support. Rabbit uses R>150, R−G>50, B>0.70G, R−B>30, above seedY−7; dilate protected pixels with 7×7. Dino explicitly clears this pink-nose mask because his nostrils are outside the authored mouth support. Fox additionally protects ellipse center (266,403), radii (17,13).
3. Take the convex hull of the union of native-open and edited-closed dark lip pixels. Dilate with a 9×9 kernel, equivalent to a four-pixel local margin.
4. Intersect that support with a rounded ellipse derived from the search box and with the original foreground interior. The interior requires alpha>220 and distance to its boundary>4 pixels.
5. Exclude protected nose pixels and the outside edge of the solve crop. All pixels outside the resulting irregular domain remain native.

The protection is actor- and pose-dependent. A broad “pink” or “red” threshold can include cream/yellow skin and create a straight clipping edge. The rejected broad-nose-mask.py is evidence of that failure.

### Aligned screened gradient solve

The source edit is blended once in registered native coordinates by a sparse four-neighbor Poisson system. For a domain pixel p, the equation implemented is:

    (4 + λ) u[p] − sum(u[q] for inside neighbors q)
      = 4 s[p] − sum(s[q] for all four neighbors q)
        + sum(native[q] for outside neighbors q) + λ guide[p]

Here s is the registered edited image and **λ=0.45**. Original native pixels are fixed Dirichlet boundary values. A local affine color guide is fitted by least squares on an inner skin rim where distance is 1–6 pixels and native G>155, provided it has more than 12 pixels. Its basis is constant plus normalized x/y, fitted independently across RGB. If insufficient pixels exist, guide=s. This is an ordinary least-squares fit, not a claimed robust statistical estimator.

Build a sparse COO matrix, convert to CSC, add the screened diagonal, solve RGB with scipy.sparse.linalg.splu, clip/round into uint8. Outside-domain pixels are copied unchanged. The screening anchors the edited lip colors and suppresses the old dark cavity halo. Direct registered solution avoids the placement ambiguity encountered with seamlessClone's center/bounding interpretation.

Do this during initialization, not separately for every speech frame. It is a fixed, native-boundary resting expression. A gradient-domain name alone does not guarantee a good result: the narrow support, guide, protection, correct registration and visual inspection are necessary.

## 4. Cavity-only speech

The dark/pink original opening is selected as a connected component inside the authored search, using the native seed. If the seed is background, the code chooses a nearby component with area>15. Its coverage mask is softened only with a 3×3 Gaussian, sigma 0.45. No cheek skin is treated as mouth interior.

Per column, record the cavity top/bottom and find a neutral dark lip center in the narrow seedY−6 through seedY+8 neighborhood. This avoids accidental nostril/philtrum minima. Smooth top/bottom with sigma 1.8 columns. Fit a continuous center curve: linear initial fit, reject large residuals with the saved threshold, then a quadratic when enough points remain. This prevents a column from jumping upward and producing a spike.

For each frame:

1. Clamp opening amount into [0,0.9]; values below 0.015 return the fixed rest pixels.
2. Derive opening height from native cavity height×amount. Nurse is capped at 10×amount+0.1 native pixels. Fox also uses its bounded elliptical horizontal arc, centered around native x255 with radius20, and its explicit lip line near y424. These caps are specific to these source poses.
3. Place the target top at center−0.28×height and bottom at center+0.72×height. Resample the original opaque cavity vertically into that opening.
4. Apply compact horizontal/edge coverage and, critically, resampled source-cavity coverage. This prevents a strip of cream skin adjoining the original cavity from being imported into the opening.
5. Set protected nose coverage to zero. Composite the cavity onto the fixed resting pixels; preserve face alpha and exterior.

This uses localized coverage blending for antialiasing, not an opacity pulse of an entire open-mouth rectangle. It is a small continuous mouth opening, not a phoneme-specific tongue/teeth model or a jaw mesh.

Verify rest, intermediate aperture, peak and return for every control. The existing numeric check tests nineteen opening values from 0–0.9. Exact crop borders/nose pixels, exterior and alpha must remain unchanged. Inspect sequential enlarged crops too: a pixel invariant alone cannot prove natural acting.

## 5. Syllabic speech envelope

Original WAVs are retained. The timing JSON contains predicted cue/word times, not acoustic forced alignment. The envelope makes the mouth less busy while retaining the recorded performance.

From each line's cues, keep aa/E/I/O/U/RR. Strengths are 0.82/0.62/0.44/0.70/0.43/0.35. Cue center is (start + 0.45×duration)/1000 seconds. If the new center is within 0.19 seconds of the preceding accumulated event, replace that event with their average center and maximum strength. This is sequential grouping, not a fresh global syllabification algorithm.

At 240 Hz, each grouped event contributes:

    (0.46 + 0.38×strength) × exp(−0.5×((t−center)/0.115)^2)

Take the maximum across events, smooth with Gaussian sigma 0.055 seconds, then apply smooth onset/offset gates based on the saved first word time and last cue end. The function smooth(z) clamps z to [0,1] then evaluates z²(3−2z). Mouth amount is zero for non-speakers and outside their line windows.

Grouping, lower aperture and broad smoothing solve different aspects of perceptual speed. Do not return to per-token hard switches simply because their timing is precise. The earlier 12-second comparison reduced authored-envelope peaks from 25→8 for Dino and 18→7 for nurse; these were envelope statistics, not biological syllable counts or proof of naturalness.

## 6. Connected body and gaze

### Authored tracks

build.py stores nonperiodic PCHIP weight tracks separately for Dino, nurse and fox. Contextual smooth pulses add preparation breaths, small acknowledgements, phrase emphasis and recall/reading gaze. Reuse the exact code for this scene; do not reconstruct long key arrays from prose. The machine contract records their extracted values as a review copy.

Global shift is multiplied by 1.55. Tilt is the original shift×0.45 degrees. Breathing is multiplied by 1.55. For compare/match poses 05/08, shift×0.25, tilt×0.2, breath×0.4 and gestures=0. No persistent sine-wave idle loop is used. Asynchronous quiet breath offsets are Dino0/Nurse1.7/Fox3.2 seconds.

Native hip pivots: Dino (570,760), nurse (1300,734), fox (220,545). Neck pivots: Dino (620,470), nurse (1290,450), fox (250,439). Waist-up closeups use the separate saved pivots in code. The torso/head influence weights overlap smoothly. Planted influence falls from y780 through895 for standing characters and y510 through605 for fox. Waist-up poses have no visible soles.

The displacement contains inherited translation/torso rotation, a smooth chest breath field, neck nod and broad local shoulder/arm emphasis. It is then multiplied by the planted weight. The local arm Gaussian spreads motion across a connected shoulder/arm area, rather than translating an isolated hand. Tight influences previously compressed the rabbit elbow and were rejected.

### Sampling and edge handling

The renderer evaluates an inverse sampling map approximated as source coordinates minus the displacement field. It does not solve a general exact nonlinear inverse deformation. Keep deformations small; the positive sampled Jacobian supports this bounded use.

Premultiply RGB by alpha, append alpha, remap once with OpenCV cubic and constant transparent border, then unpremultiply using a small denominator floor. This reduces bright edge fringes and detached patch artifacts. Face and eye operations precede this connected body sample. “One resample” refers to the whole-body deformation pass, not a claim that no facial sampling occurs earlier.

### Eyes and expression scope

Per-pose eye ellipses are in build.py/EYES in native coordinates. Gaze remaps original RGB within a smooth compact interior weight, keeping the accepted contours. Brows and gross expression are principally in the saved artwork. The BLINKS array is legacy data; the accepted renderer does not draw the rejected partial-lid blink. Do not describe this cut as a complete blinking/brow rig.

## 7. Fingertip repair

The defect was missing alpha, not a camera crop alone. The original drawings retained the brown nails; coarse matting had removed them in poses01,03,09. Enlarging a crop or adding movement cannot recover pixels whose alpha has already been set to zero.

repair_hands.py reconstructs native full-frame alpha from the v2 layer registration and repairs only a local hand region. RGB is always the original native drawing. Local masks use old alpha as probable foreground, eroded alpha>220 as definite foreground, a definite-background border, and explicit palm/nail foreground disks. GrabCut uses five iterations and RNG seed equal to the pose number.

| Pose | Repair box | Foreground (x,y,radius) |
| --- | --- | --- |
| 01 | (745,508,876,625) | (837,566,6), (830,578,6), (813,584,6), (807,532,7) |
| 03 | (739,415,895,570) | (861,490,8), (854,502,7), (839,513,7), (824,457,5) |
| 09 | (760,511,891,627) | (858,566,7), (851,580,7), (831,587,7), (825,534,7) |

Pose03 additionally uses the exact allowed-hand polygon saved in repair_hands.py, dilated 3×3, to reject similarly colored room pixels. Its actual thumb tip is near (824,450); an earlier y429 assumption included tree/background. Pose09 has an extra definite nail ellipse centered (860,569), radii (10,9), angle−18°. Do not replace these coordinates with guessed anatomy from a thumbnail.

A broad brown-pixel heuristic is calculated in the historical repair source but intentionally **not applied** as a foreground rule: it also selected room pixels. Definite landmarks and the local silhouette constraints do the actual repair.

From the final binary mask, alpha is clip(0.5 + 0.65×(inside_distance−outside_distance),0,1)×255. The layer's full visible bounding box is padded by 12 pixels and origin/size updated. Alpha landmark values must exceed250 and the complete local RGB must equal the original source. Inspect all ten Dino hand poses, including originals that did not need replacement; also check deformed extremes and final camera crops.

## 8. Camera, captions, sound and encode

Render order is fox → Dino → nurse. The acknowledgement shot draws only nurse before cropping. General wides crop native (45,15,1632,908); acknowledgement crops (900,185,1672,619). Compare/match use the full native canvas. All are resized to1600×900 with Lanczos. Actual cut boundaries and pose selection are in build.py/shot; scene-contract.json mirrors them for machines.

The caption renderer uses DejaVu Sans regular/bold. Saved thirteen phrase cues include speaker labels; lower panel y794–883, dialogue29px bold, speaker15px. Title and end summary are separate top-left overlays. The SRT is produced from the same caption list. Burned captions are immediately visible; SRT remains editable. This is not a completed accessible lesson interface or translated caption workflow.

Audio input contracts are mono signed16-bit little-endian PCM, 24kHz. Place each original at round(start×24000). Apply uniform amplitude factor 10^(−1/20), then round to int16. No pitch, rate, casting or wording changes. Mix has55×24000 samples, peak29205 in the original receipt. Unoccupied samples are zero, including 19–27,38.4–42.3 and49.2–55. No background music/effects track was added by this renderer.

The locked Dino voice is B / DINO-voice-1.1, 30% am_fenrir +70% am_michael, speed1. That configuration documents provenance. Rebuild uses WAV bytes, not fresh synthesis. The original nurse/fox recordings are also reused. Model credentials/downloads are unnecessary for this scene rebuild.

The full encode pipes RGB24 frames at24fps to FFmpeg: libx264, preset fast, CRF18, yuv420p; AAC160k; movflags +faststart; duration55. FFmpeg7.1.5 was used. The viewing proxy was scaled to1280×720 with libx264 preset fast CRF24, yuv420p and copied AAC. Proxy and master are different video bytes; proxy AAC was checked byte-identical to master.

## 9. Evidence boundaries

package.py verifies complete decode, dimensions/fps/frame count/duration, sample-exact scheduled WAV mix, zero unoccupied samples, nonoverlapping captions and identical encoded AAC against a separately encoded reference mix. It extracts17 samples from the final encode, not just from render(t). Source restoration additionally checks the portable ZIP CRC/inventory and compares fresh rendered RGB at13.8 and33.3 seconds.

Nine mouth controls×nineteen apertures verify rectangle border, protected nose, outside pixels and alpha. Three repaired-hand landmark sets verify exact RGB and restored alpha. The saved body report has306 deformation samples and minimum sampled Jacobian0.9308276; it belongs to v2's shared motion field. Face/hand corrections do not establish an exhaustive fresh full-body topology proof.

The host could not execute normal-speed v3 browser playback. No acoustic forced-alignment accuracy, auditory naturalness score, every-frame visual certification, new Windows install, fully offline dependency supply, universal generative reproducibility, 3D rig or SCORM tracking is claimed. The later director acceptance is recorded separately from these technical facts.
