# Reproduce the accepted clinic scene

Production manual · 4 December 2026 · Project DINO / World

**Result:** a 55-second, storyboard-directed, limited 2.5D scene, **Dino Spots the Clinic Mix-Up**, using preserved artwork, original recorded voices, small connected body movement and a face compositor that keeps speech inside the original face. The director's latest response, “this is amazing”, accepts this delivered scene. The request following that acceptance is this reproducible handoff.

This manual is written for a new production agent with no conversation history. Read it before changing the scene. Git is the persistent source; the chat is not a dependency.

## Contents and reading routes

| File | Use it for |
| --- | --- |
| [DIRECTION.md](DIRECTION.md) | Story, learning intention, exact dialogue, listening, acting beats, continuity and storyboard gates |
| [IMPLEMENTATION.md](IMPLEMENTATION.md) | Actual image pipeline, mouth integration, speech envelope, connected motion, hands, sound, captions and output settings |
| [ARTWORK_RECIPES.md](ARTWORK_RECIPES.md) | Preserved prompt provenance, reference roles and reusable artwork/edit briefs |
| [REBUILD.md](REBUILD.md) | Exact-byte recovery, isolated source rebuild, commands, environment, proof and troubleshooting |
| [FAILURES_AND_RULES.md](FAILURES_AND_RULES.md) | Rejected approaches, why they failed and the regression each lesson requires |
| [AGENT_PROCEDURE.md](AGENT_PROCEDURE.md) | Reusable execution procedure for rebuilding this scene or directing the next one |
| [RESTART_PROMPT.md](RESTART_PROMPT.md) | A provider-neutral prompt to resume with another agent |
| [scene-contract.json](scene-contract.json) | Machine-readable timings, invariants, evidence and source bindings |
| [APPROVAL.md](APPROVAL.md) | Current creative acceptance and its exact scope |
| [verification.json](verification.json) | Local source reproduction, defect regressions and negative contract checks |
| [remote-verification.json](remote-verification.json) | Saved-commit path/hash verification and independent Git-only delivery recovery |

For watching or restoring the accepted result, read REBUILD first. For a new scene, read DIRECTION and AGENT_PROCEDURE first, then the relevant implementation sections. For a mouth or hand regression, read IMPLEMENTATION and the failure ledger before experimenting.

## What “reproduce” means

Three operations have different guarantees:

1. **Recover original delivery bytes.** Restore the saved MP4, HTML, SRT and source ZIP from Git. This is SHA-256/size checked, including all 35 historical clinic exports. The full-quality MP4 is held as 15 raw binary parts; it is not a missing external download.
2. **Render again from preserved source.** Use the recovered portable source ZIP and the recorded runtime. Two fresh-source RGB frames have exact recorded reference hashes. A full re-encode may have different bytes if encoders, libraries, fonts or runtime change. Matching the original MP4 checksum is not the acceptance criterion for a new encode.
3. **Create a similar new scene.** Reuse the directing and engineering method, then author new assets, coordinates, timings and checks. Generative prompts do not deterministically reproduce approved images. Saved PNG and WAV bytes are the exact continuation source.

Do not substitute operation 3 for operation 1 after an interrupted upload.

## Authority and approval

Read repository AGENTS.md, PROJECT_STATE.md, characters/DINO-001/identity.json and the relevant version source. The approved hero/turnaround remain the character identity authority. Storyboard approval establishes staging and intentions; short-exchange approval establishes an acting baseline; this latest acceptance covers the corrected v3 clinic scene. It does not approve every historical film or create a new universal character rig.

The accepted baseline is film-v3, not the older v1/v2 scene or the short study also named conversation-v3. These similarly named folders represent different milestones. The branch remains **production/clinic-film-v2**, even though its latest scene is **film-v3**.

The pre-manual checkpoint is commit **b29f4fd57df8c68cf6bee95ac4fa8819e2ea2ee6**. Its payload checkpoint is **9cf508259a602deeebf0e3cea948725ccd983cd7**. This manual is a later documentation layer. Its machine specification binds the accepted renderer and evidence by hash. Historical “approval pending” strings inside immutable archives describe their creation time; APPROVAL.md records the later director response.

## What produced the improvement

The scene improved through a small number of concrete decisions:

- Approve one picture for each spoken line and each important silent check before building the film.
- Animate an intention and a listener response, rather than adding movement to every character continuously.
- Keep the accepted listening face and Voice B; group/smooth speech cues and reduce mouth aperture.
- Move a connected drawing from pelvis through torso, shoulders, neck and head. Preserve planted feet and hand contacts.
- Keep the room stable. Cut between major authored poses rather than morphing unrelated whole-body paintings.
- Prepare a native-skin resting face once in a narrow lip region. During speech resample only the dark/pink cavity. Do not animate a rectangular cheek/muzzle texture.
- Restore clipped nails from native-resolution source artwork, with definite foreground landmarks and padded cutout bounds.
- Inspect enlarged moving lips and actual final encoded frames, preserve failed attempts, and prove recovery from Git separately from creative quality.

These are production choices supported by this scene. They are not a claim that all expression, hand or camera problems are solved for arbitrary drawings.

## Deliverables and immutable identities

| Item | Size | SHA-256 / location |
| --- | ---: | --- |
| Original 1600×900 MP4, 24 fps, 55 s | 7,653,785 bytes | 3abdf1a278de31cf7f0e105f5cbc2235416397b69a5711d2de98ab0a74636764 |
| 1280×720 viewing copy, same duration/frame count | 2,669,873 bytes | 2e814572816ed9f144d059edbd8785ccb964f09c229a342d1e98f11bcbfb5da5 |
| Original portable source ZIP | 64,677,060 bytes | 5ee6c2f493bd5ff8ecf4de6d3233a109715082a751951f5e1f81b381527572f4 |
| Exact player and SRT | See recovery manifest | archives/clinic-exports/artifacts.json |

The viewing copy lives at studies/clinic-mixup/film-v3/Dino_Clinic_Scene_v3_Preview.mp4. Original master parts and hashes live at archives/clinic-film-v3-media/manifest.json. The source ZIP carries all adjacent assets needed by the accepted renderer; no speech inference service is needed.

## Evidence and honest limits

The accepted scene has full decode, 1320-frame/duration/resolution checks, original-PCM/reference-AAC checks, silent holds, nine mouth supports at nineteen apertures, repaired-hand landmarks, enlarged sequential face inspection, final encoded samples and fresh-source restoration evidence. The body geometry report is inherited from v2's unchanged motion field; it is not an exhaustive new topology test of every repaired v3 alpha pixel.

Normal-speed browser playback of v3 was **not performed in the production host**: the Chromium wrapper lacked its executable. Do not copy older v1 or short-study playback evidence into a claim about v3. The director's acceptance is creative feedback, not a substitute for a fabricated browser test. No fresh Windows/offline installation or full rebuilt-encode byte identity is claimed.

This is a bounded image animation, not a full 3D character, skeletal rig, complete viseme system or independently animated fingers. Large pose/prop changes are cuts. The painted blink prototype was rejected and is not in the accepted cut.

## Completion standard for future agents

Return a playable scene or a precise requested artifact, its editable source, relevant evidence, updated state, and verified durable storage. Distinguish “made locally”, “stored remotely”, “technically checked” and “creatively accepted”. Preserve the accepted scene while testing a new version. Ask the director only for a genuine missing creative decision or an action beyond the authorized scope.
