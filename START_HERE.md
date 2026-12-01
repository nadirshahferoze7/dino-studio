# START HERE — Project DINO independent production handoff

## Playable concept complete · December 1, 2026

The director accepted *Make Room for Everyone* on December 1, 2026 as a successful playable concept. Visitors can walk to Dino, choose **Make room**, hear the approved line alongside his hand gesture, and see the bird join the pair. The director accepted the sprite presentation and shadows. Dino’s playback has no convincing lip sync or eye movement, and the bird follows a bounce path. These are recorded limitations for future scenes. [Scene and reusable methods](studies/woodland-clearing/README.md) · [Playable build](https://nadirshahferoze7.github.io/dino-studio/studies/woodland-clearing/?v=5)


## First complete story · November 30, 2026

The director accepted *Make Room for Everyone* as a complete short story using Dino’s approved voice, expressions and gestures. The storytelling goal is complete, with room for polish. Local production checkpoint `e406840` holds the export and rebuild sources. [Film, artwork, rebuild scripts and playback evidence](studies/v0.10-kindness-short/README.md). [Parked story draft](studies/next-story/STORYBOARD.md)

Updated 2026-12-01 for branch `recovery/v0.9.8-acting`. This repository is the primary source of truth. No OpenAI account, ChatGPT history, Library, plugin, or Work mode is required to read, play, or continue the stored production. Any competent human or AI-assisted studio may use these files. New artwork requires an artist or suitable image-generation tool; exact historical generative model outputs are not promised to be reproducible. All approvals refer to existing assets, not future generated work.

## Current approved baseline
- DINO-001 exact visual authority: characters/DINO-001/approved/hero.png and turnaround.png; identity.json contains SHA-256 and asymmetry/proportions. Character Bible describes personality and design. No redesign, no mirroring.
- Palm-forward wave and connected shoulder: releases/v0.2.1. Concerned expression correction: releases/v0.4.1. Gait: releases/v0.5.1. Lowering: releases/v0.7.4. Complete rest sequence: releases/v0.8.0, explicitly approved. Older candidate labels in immutable releases are historical.
- Voice: characters/DINO-001/voice.json is authoritative: DINO-voice-1.1, 30% am_fenrir / 70% am_michael, HeadTTS 1.3.0, timestamped Kokoro pinned revision dd4401a9add81ac692d20e240d22ec9dda82cc29, CPU FP32, US English, 24kHz mono, speed 1. Exact derivative style bank stored. Prior 70/30 superseded; no recasting.
- Accepted voice recording: studies/v0.9.7-depth/media/kindness.wav, .mp3, .mp4, performance.json and captions. Option B in its review page. Existing speaking sprites remain noncanonical study artwork; coarse predicted visemes and static body are not a complete acting system.
- Speaking reference: [approved v0.9.8e greeting](studies/v0.9.8e-greeting/README.md). World settings remain proposals.
- The director approved both v0.9.9 dialogue clips on November 30, 2026. [Published dialogue clips, rebuild files and playback evidence](studies/v0.9.9-dialogue/README.md).

## Read in this order
1. This handoff, [studio rules](AGENTS.md), [lessons and review procedure](docs/LESSONS_LEARNED.md), and [storage policy](docs/STORAGE_POLICY.md).
2. Canonical character and voice JSON, docs/CHARACTER_BIBLE.md, docs/VOICE_BIBLE.md, docs/VOICE_MILESTONE_COMPLETE.md.
3. PROJECT_STATE.md and CHANGELOG.md (chronological history, not every entry is current), docs/ROADMAP.md.
4. docs/SPRITE_RULES.md, .agents/skills/*/SKILL.md, docs/RELEASE_POLICY.md, docs/ASSET_REGISTRY.md.
5. docs/PORTABLE_PRODUCTION.md, docs/DEPENDENCY_REGISTER.md, docs/HANDOFF_GAPS.md and latest version README/evidence.
6. docs/handoff-inventory.json and tools/verify_handoff.py. Inspect current Git HEAD and compare with inventory before work.

## Resume instructions for any producer
Reuse the original approved references and exact recorded voice; do not redo approved milestones. Work in small versioned batches, preserve original bytes and failed studies, and document provenance, commands, tests, limitations and approvals. Prefer full-character sprites for rest/acting; do not revive disconnected rest puppets. New speech artwork must match canonical art; do not silently promote the study atlas. Reuse recorded audio and cue timestamps. Inspect actual motion, face, feet, joints, clothing and transitions before release. Mathematical checks do not prove quality. Director alone approves creative results. Deliver browser-ready prerecorded previews. No mandatory paid inference, mobile model loading, or new GitHub Actions. Checkpoint meaningful work immediately. Never claim a missing file exists or a test ran if it did not.

## Recovery and portability
A full clone including Git history is recommended; static site can be served on any ordinary HTTP host. A GitHub ZIP contains current tracked files but not history. See portable production instructions for clone, verification, archive extraction and voice generation. Keep a separate offline or independently hosted backup if you also want protection from GitHub loss. This handoff does not itself create that external backup.
