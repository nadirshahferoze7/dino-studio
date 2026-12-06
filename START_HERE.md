# START HERE — Project DINO independent production handoff
Updated 2026-11-28. This repository is the primary source of truth. No OpenAI account, ChatGPT history, Library, plugin, or Work mode is required to read, play, or continue the stored production. Any competent human or AI-assisted studio may use these files. New artwork requires an artist or suitable image-generation tool; exact historical generative model outputs are not promised to be reproducible. All approvals refer to existing assets, not future generated work.

## Woodland Clinic EHR continuation
For this separate story, start at [studies/clinic-ehr-storyboard](studies/clinic-ehr-storyboard/README.md). The six-card PDF v3 is approved. Use its learner decisions when building the interactive webpage with scoring and explanations.

## Current approved baseline
- DINO-001 exact visual authority: characters/DINO-001/approved/hero.png and turnaround.png; identity.json contains SHA-256 and asymmetry/proportions. Character Bible describes personality and design. No redesign, no mirroring.
- Palm-forward wave and connected shoulder: releases/v0.2.1. Concerned expression correction: releases/v0.4.1. Gait: releases/v0.5.1. Lowering: releases/v0.7.4. Complete rest sequence: releases/v0.8.0, explicitly approved. Older candidate labels in immutable releases are historical.
- Voice: characters/DINO-001/voice.json is authoritative: DINO-voice-1.1, 30% am_fenrir / 70% am_michael, HeadTTS 1.3.0, timestamped Kokoro pinned revision dd4401a9add81ac692d20e240d22ec9dda82cc29, CPU FP32, US English, 24kHz mono, speed 1. Exact derivative style bank stored. Prior 70/30 superseded; no recasting.
- Accepted voice recording: studies/v0.9.7-depth/media/kindness.wav, .mp3, .mp4, performance.json and captions. Option B in its review page. Existing speaking sprites remain noncanonical study artwork; coarse predicted visemes and static body are not a complete acting system.
- Next: studies/v0.9.8-acting. Opening 11.05s of the existing kindness recording, greeting → thoughtful emphasis → empathy. Only the beat sheet exists. No new acting art or video has been rendered. World setting proposals are not canon.

## Read in this order
1. This handoff, AGENTS.md, docs/STORAGE_POLICY.md.
2. Canonical character and voice JSON, docs/CHARACTER_BIBLE.md, docs/VOICE_BIBLE.md, docs/VOICE_MILESTONE_COMPLETE.md.
3. PROJECT_STATE.md and CHANGELOG.md (chronological history, not every entry is current), docs/ROADMAP.md.
4. docs/SPRITE_RULES.md, .agents/skills/*/SKILL.md, docs/RELEASE_POLICY.md, docs/ASSET_REGISTRY.md.
5. docs/PORTABLE_PRODUCTION.md, docs/DEPENDENCY_REGISTER.md, docs/HANDOFF_GAPS.md and latest version README/evidence.
6. docs/handoff-inventory.json and tools/verify_handoff.py. Inspect current Git HEAD and compare with inventory before work.

## Resume instructions for any producer
Reuse the original approved references and exact recorded voice; do not redo approved milestones. Work in small versioned batches, preserve original bytes and failed studies, and document provenance, commands, tests, limitations and approvals. Prefer full-character sprites for rest/acting; do not revive disconnected rest puppets. New speech artwork must match canonical art; do not silently promote the study atlas. Reuse recorded audio and cue timestamps. Inspect actual motion, face, feet, joints, clothing and transitions before release. Mathematical checks do not prove quality. Director alone approves creative results. Deliver browser-ready prerecorded previews. No mandatory paid inference, mobile model loading, or new GitHub Actions. Checkpoint meaningful work immediately. Never claim a missing file exists or a test ran if it did not.

## Recovery and portability
A full clone including Git history is recommended; static site can be served on any ordinary HTTP host. A GitHub ZIP contains current tracked files but not history. See portable production instructions for clone, verification, archive extraction and voice generation. Keep a separate offline or independently hosted backup if you also want protection from GitHub loss. This handoff does not itself create that external backup.
