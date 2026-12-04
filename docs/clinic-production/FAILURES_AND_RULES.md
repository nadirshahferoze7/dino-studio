# Failure ledger and rules to carry forward

Read the actual rejected artifacts before reopening a solved failure. Paths below are under studies/clinic-mixup unless stated otherwise. These observations concern this production, not universal judgments about a tool.

| Observed failure | Why the result failed | Retained evidence / working rule |
| --- | --- | --- |
| First full film technically played but acting felt wrong | Smile-heavy pose selection and static listeners did not express line meaning | film-v1/ACTING_REBUILD.md; validate a short speaker/listener exchange before another full render |
| Compressing a smile to make neutral | Distorted muzzle/chin | acting-v2-test rejected material; preserve the accepted closed-mouth drawing |
| Precise mouth timing still looked too fast | Too many short open/close events | acting-v3-conversation; group nearby vowels, broaden/smooth envelope, reduce aperture; retain audio |
| Transparent large mouth pulse | Open mouth looked ghosted/translucent | acting-v3-conversation/rejected; resample opaque cavity texture within bounded coverage |
| Rabbit remained rigid; Dino's movement felt detached | Local features moved without shared body ownership | acting-v4-body; pelvis/torso/breath carry head and arms; preserve contacts |
| Rabbit elbow compressed | Narrow arm influence with too much rotation | acting-v4-body/rejected; first sampled Jacobian0.277, broaden/reduce influence and inspect actual joints |
| Whole-room movement read as drift | Actor and backdrop moved as one painting | film-v2 production; stable clean plate plus connected character layers |
| Wide motion became imperceptible | Small source shifts disappeared at viewing size | film-v2/rejected/first-pass-subtle-body.mp4; modest connected motion gain, quiet closeups, judge final size |
| Borrowed neutral mouth from another pose | Pale seam, doubled lip or residual tongue | film-v2/rejected/cross-pose-mouth-seams.jpg; use exact-pose registration and fixed native face integration |
| Same-pose rectangular mouth crop still visible | Generated skin carried different lighting/color | Director feedback in film-v3/feedback; integrate only a narrow lip-contour domain, then move cavity alone |
| Native geometry-only jaw closure | Dotted lip/tongue remnants and angled rabbit contour/background distortion | film-v3/rejected/native-collapse.py and boards; preserve silhouette, use screened native-boundary rest face |
| Broad nose color protection | Cream muzzle mistaken for nose, producing a straight cutoff | film-v3/rejected/broad-nose-mask.py; actor-specific threshold, authored nose protection, sequential review |
| Dark-pixel center jumped upward | Nostril/philtrum selected instead of lip | Saved face-controls implementation; seed-local search and continuous robustly filtered lip curve |
| A thin cream strip entered the speaking opening | Resampling brought adjacent skin with cavity | film-v3 face compositor; multiply by remapped source-cavity coverage |
| Small nails disappeared in segmentation | Half-resolution matte removed actual foreground | film-v3/repair_hands.py; native-resolution local repair, nail seeds and original RGB |
| Brown foreground heuristic leaked room | Similar background/tree colors selected | Repair code leaves heuristic unused; use local allowed silhouette and definite source landmarks |
| Pose03 thumb repair included tree | Guessed thumb y429 rather than actual tip near450 | Saved allowed polygon/seed824,457; inspect native drawing before mask edits |
| Restored tip reached cutout edge | Foreground and deformation bounds not updated together | Pad12px and update origin/size; padding alone cannot recover missing alpha |
| Partial eyelid looked acceptable in a still | At apex it made a horizontal bar across Dino's eye | film-v2/rejected/painted-lid-sequence.jpg; inspect consecutive enlarged extremes, omit failed blink |
| Corrected card lost/style changed late | Generated continuity drift across frames09/10 | storyboard-v1 superseded variants; exact card identity/style/ownership tracked across every card |
| All numeric checks passed but acting still needed work | Geometry/decode/hash correctness does not measure meaning or naturalness | Separate technical receipts and creative acceptance; no synthetic naturalness scores |
| CLI Git reads worked, writes failed | No CLI write credentials | Use existing authorized Git connector; preserve destination and branch |
| Long/interrupted binary transfers | Transfer completion uncertain, sometimes tool catalog changed | Reconcile remote paths/objects, bounded parts, immediate per-file receipts; retry missing bytes only |
| ZIP rebuilt from same files had different bytes | Metadata/compression/header order matters | archives/clinic-exports recipes preserve frozen text, headers and deflate settings; verify whole checksum |
| Historical “pending” confused latest state | Immutable evidence and current approval have different dates | New APPROVAL.md/current checkpoint supersede status without rewriting old source |

## Stop conditions for a new attempt

Stop a candidate and fix it before extending the scene if a muzzle/nose/silhouette changes unintentionally; a joint folds; a nail/prop/text region disappears; an expression precedes its story trigger; an identity detail changes; a caption covers the comparison; the recorded voice changes unexpectedly; a silent check is shortened; or the saved result cannot be recovered from the declared storage.

Stop repeating a method when its failure is structural. More smoothing cannot repair removed finger alpha. Better timing cannot hide a mismatched skin rectangle. More idle motion cannot replace a readable reaction. New frameworks cannot recover missing original bytes. Use the artifact and evidence to identify which layer actually owns the defect.

## What was deliberately left bounded

The accepted scene does not solve arbitrary body turns, continuous object transfers, finger joints, phoneme-specific visemes, fully reconstructed blinks, real-time3D or free camera moves. Use existing source/cuts within their visual limits. Expand one capability with a short concrete test only when the next story requires it.
