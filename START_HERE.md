# START HERE — Project DINO independent production handoff

## Latest checkpoint — posted clinic mix-up and final collection

Director-reported LinkedIn posting is recorded for9December2026. Begin at [the final-output index](studies/clinic-mixup/FINAL_OUTPUTS.md). The footer-free sharing revision is linkedin-card-v2. The exact original39-file collection and full approved payload are now saved and verified on the production branch. See docs/CLINIC_FINAL_DELIVERY_VERIFICATION.json. tools/restore_clinic_final_outputs.py reconstructs it from Git; original35 export recipes remain intact. [Sharing lessons](docs/CLINIC_POSTING_LESSONS_2026-12-09.md) record direct-link preference, footer removal, short caption/tags and #Experimental. No new film, merge, Pages publication or Actions change is implied.

## Latest checkpoint — accepted clinic v3, 4 December 2026

Start with [the clinic production manual](docs/clinic-production/README.md), [approval](docs/clinic-production/APPROVAL.md) and [machine restart prompt](docs/clinic-production/RESTART_PROMPT.md) for this scene. The director accepted the corrected55-second film and requested these complete reproducibility notes. All35 original exports are recoverable from Git; the manual distinguishes exact-byte recovery, preserved-source rendering and new artwork generation. Run tools/verify_clinic_handoff.py and tools/verify_clinic_production_manual.py. Earlier pending/rebuild notes below are historical. Scene/media/source bytes remain immutable; no new film or polishing is requested.

Updated 2026-12-03. This repository is the primary source of truth. No OpenAI account, ChatGPT history, Library, plugin, or Work mode is required to read, play, or continue the stored production. Any competent human or AI-assisted studio may use these files. New artwork requires an artist or suitable image-generation tool; exact historical generative model outputs are not promised to be reproducible. All approvals refer to existing assets, not future generated work.

## Current approved baseline
- DINO-001 exact visual authority: characters/DINO-001/approved/hero.png and turnaround.png; identity.json contains SHA-256 and asymmetry/proportions. Character Bible describes personality and design. No redesign, no mirroring.
- Palm-forward wave and connected shoulder: releases/v0.2.1. Concerned expression correction: releases/v0.4.1. Gait: releases/v0.5.1. Lowering: releases/v0.7.4. Complete rest sequence: releases/v0.8.0, explicitly approved. Older candidate labels in immutable releases are historical.
- Voice: characters/DINO-001/voice.json is authoritative: DINO-voice-1.1, 30% am_fenrir / 70% am_michael, HeadTTS 1.3.0, timestamped Kokoro pinned revision dd4401a9add81ac692d20e240d22ec9dda82cc29, CPU FP32, US English, 24kHz mono, speed 1. Exact derivative style bank stored. Prior 70/30 superseded; no recasting.
- Accepted voice recording: studies/v0.9.7-depth/media/kindness.wav, .mp3, .mp4, performance.json and captions. Option B in its review page. Existing speaking sprites remain noncanonical study artwork; coarse predicted visemes and static body are not a complete acting system.
- Current acting baseline: studies/clinic-mixup/acting-v4-body — accepted 12-second clinic body movement, with accepted listening face and recorded Voice B. See docs/ACTING_LESSONS_2026-12-03.md. Next: extend this behaviour through the remaining clinic story; the earlier 55-second cut remains rejected for acting. The v0.9.8 kindness beat sheet remains a separate historical plan. World-setting proposals are not canon.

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


## 2026-12-03 — accepted clinic acting and portable exports

v4 body movement, the listening face and recorded Voice B are accepted for the short exchange. Read docs/ACTING_LESSONS_2026-12-03.md. Verify stored files with `python3 tools/verify_clinic_handoff.py`. Restore all 27 original export/input artifacts using `python3 tools/restore_clinic_exports.py --output recovered-clinic-files`; restoration uses Python standard library and checks exact SHA-256/size. The prior full-film acting rejection remains in effect until the rebuild is reviewed.


## Current production step - dialogue storyboard review

Before the film, review studies/clinic-mixup/storyboard-v1/STORYBOARD.md or its PDF. All eight spoken lines and both silent checks have numbered sample images. New staging/expressions are proposals awaiting director review; the accepted v4 motion/face/voice remain the baseline. Film production follows this review.

## Latest clinic film-v2 review and backup — 2026-12-03
The storyboard direction was accepted; studies/clinic-mixup/film-v2 is the completed55-second review scene. Read its README.md, QA.md and evidence/verification.json. Keep original voices and source artwork. Film approval remains pending. User explicitly authorized backup of all new files to nadirshahferoze7/dino-studio on production/clinic-film-v2; historical approval blockers inside original deliveries are superseded. See docs/CLINIC_FILM_V2_BACKUP.md for actual remote transfer status. `python3 tools/restore_clinic_exports.py --output recovered` restores all31 exact deliveries, including movie, standalone player, captions and original source ZIP. No main merge or Pages publication.

Film-v2 backup is now verified complete: payload 6b1176a56d05474a5fa8dbf1f65b9d9135e6f91d; fresh Git export verified347 scoped files and all31 exact export restorations. The prior pending-transfer wording above is historical. Read docs/CLINIC_FILM_V2_BACKUP.md and docs/CLINIC_FILM_V2_REMOTE_VERIFICATION.json for evidence. Next: director review of the new55-second scene.

Latest clinic review is film-v3, correcting the director-reported v2 mouth overlays and clipped fingers. Open studies/clinic-mixup/film-v3/review.html beside its MP4. Read README.md, QA.md and evidence/face-hand-verification.json. The voice/timeline are unchanged. All35 exact deliveries are restored with tools/restore_clinic_exports.py. Final v3 creative approval remains pending.

V3 backup is now verified complete at 9cf508259a602deeebf0e3cea948725ccd983cd7. A fresh Git export restored all35 exact deliveries. The full-quality master is recovered automatically from15 checked parts by tools/restore_clinic_exports.py; the smaller Preview MP4 is directly viewable on GitHub. Current evidence is in docs/CLINIC_FILM_V3_REMOTE_VERIFICATION.json. Prior pending-transfer notes are historical; director scene review remains next.
