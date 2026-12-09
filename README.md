# DINO Studio

## Latest sharing checkpoint — 9 December 2026

The director reports posting the clinic mix-up work. [All final outputs](studies/clinic-mixup/FINAL_OUTPUTS.md) now points to the footer-free card, latest prepared caption/tags, final movie, earlier interactive prototype, storyboard, source and production handoff. The director explicitly approved the full prepared backup and named destination on9December2026. The complete payload is saved and verified; see [verification](docs/CLINIC_FINAL_DELIVERY_VERIFICATION.json). Restore the complete original collection with `python3 tools/restore_clinic_final_outputs.py --output recovered-clinic-final`. Individual review links remain the preferred delivery; prior source and versions are preserved.

## Latest accepted clinic scene — 4 December 2026

The director accepted the corrected55-second film-v3. [Watch the GitHub preview](studies/clinic-mixup/film-v3/Dino_Clinic_Scene_v3_Preview.mp4) · [Reproducible production manual](docs/clinic-production/README.md) · [Acceptance record](docs/clinic-production/APPROVAL.md) · [Restart prompt](docs/clinic-production/RESTART_PROMPT.md). The manual covers directing, eLearning intention, exact source, mouths, connected motion, repaired hands, failures, runtime, recovery and machine checks. Older dated statuses below are history; PROJECT_STATE's top checkpoint is current.

## Locked voice — milestone complete (2026-11-28)
Director approved **B: 30% am_fenrir / 70% am_michael**, now **DINO-voice-1.1**, speed 1. Use `characters/DINO-001/voice.json` as the authoritative voice configuration. Exact style bank SHA-256: `7140b7553f9115b7d8e5d55f8d2ebe571e3c549b568ba0fa9a191f3286f06ec4`. This supersedes the 70/30 v1.0 baseline; all previous audio and versioned comparison pages remain preserved as historical review records.

The bounded neural voice-selection milestone is complete: real auditions, director selection, reproducible locked recipe, saved WAV/MP3/timing, animated kindness preview and verified prerecorded playback. Review: https://nadirshahferoze7.github.io/dino-studio/studies/v0.9.7-depth/ (B is the approved recording). No more casting or regeneration is required. Begin only the director's next requested milestone. Existing coarse mouth timing/static-body limitations and physical-device test limits remain; approval is the director's assessment, not fabricated agent auditory scoring. See `docs/VOICE_MILESTONE_COMPLETE.md`.


A persistent, code-controlled creative studio for an original dinosaur character and a shared universe spanning animated films, interactive worlds, AR and VR.

## Resume here
1. Read [AGENTS.md](AGENTS.md) for mandatory studio rules.
2. Read [PROJECT_STATE.md](PROJECT_STATE.md) for the current milestone and blockers.
3. Read [docs/CHARACTER_BIBLE.md](docs/CHARACTER_BIBLE.md) and [characters/DINO-001/identity.json](characters/DINO-001/identity.json).
4. Review [CHANGELOG.md](CHANGELOG.md), [docs/ASSET_REGISTRY.md](docs/ASSET_REGISTRY.md), and [docs/ROADMAP.md](docs/ROADMAP.md).
5. Use the reusable skills in [.agents/skills/](.agents/skills/).

The owner approves the creative direction. AI agents perform as much of the technical and creative production as available tools allow. The repository is the durable source of project memory; conversations are not the source of truth.

## Current status
Approved hero and turnaround remain the visual authority. Waving, v0.5.1 gait and v0.8.0 complete rest are accepted. **Dino voice1.0** uses the director-selected70%Fenrir/30%Michael recipe. Current acceptance scene: [Make room for everyone](https://nadirshahferoze7.github.io/dino-studio/studies/v0.9.6-kindness/), a31-second message about teasing, repair and belonging. Actual prerecorded speech, captioned talking video and reusable timing; no model execution on mobile. Director approved this acceptance scene on 28 November 2026; the voice milestone is complete. [Mentor auditions](https://nadirshahferoze7.github.io/dino-studio/studies/v0.9.5-mentor/) and all prior versions retained. See PROJECT_STATE for current QA.

Repository is public. Do not commit personal information, secrets, credentials, or unrelated conversation history.

**Asset recovery:** Fourteen historical ZIPs are retained as binary concatenation parts, verified by `python tools/recover_archives.py --verify-only`. Source artwork and the recovered v0.7.2 study are also stored directly. See the [inventory](docs/archive_manifest.json). Older dated notes below describe earlier states.


## 2026-11-26 — GitHub Pages activation
GitHub repository metadata confirms `has_pages=true` and the [Pages build and deployment workflow](https://github.com/nadirshahferoze7/dino-studio/actions/runs/45763082839) completed successfully for commit `fa809908d251579d6f95c689cf15182ca99c311b`. Studio URL supplied by owner: https://nadirshahferoze7.github.io/dino-studio/ . Version routes: `releases/v0.1/` and `releases/v0.2/`. The assistant's web fetch could not retrieve the hosted pages, so live browser playback is still unverified. Next: owner visual review of corrected palm-forward wave; check both version routes and playback controls. Do not treat deployment success as artistic approval.

Current approved waving baseline: [v0.2.1 connected shoulder wave](https://nadirshahferoze7.github.io/dino-studio/releases/v0.2.1/). Previous versions remain accessible. See PROJECT_STATE for current validation and limitations.

Next milestone: v0.3 natural blinking and independent gaze. Approval covers the wave only.

Current eye animation candidate: [v0.3](https://nadirshahferoze7.github.io/dino-studio/releases/v0.3/). Accepted wave remains v0.2.1.

Current expression candidate: [v0.4](https://nadirshahferoze7.github.io/dino-studio/releases/v0.4/). v0.3 and v0.4 still await explicit visual approval.

Current accepted concern correction: [v0.4.1](https://nadirshahferoze7.github.io/dino-studio/releases/v0.4.1/).

Next milestone: v0.5 natural walking and running.

Current gait candidate: [v0.5](https://nadirshahferoze7.github.io/dino-studio/releases/v0.5/).

Latest gait refinement candidate: [v0.5.1](https://nadirshahferoze7.github.io/dino-studio/releases/v0.5.1/).

Accepted gait: [v0.5.1](https://nadirshahferoze7.github.io/dino-studio/releases/v0.5.1/). Current rest-animation candidate: [v0.6](https://nadirshahferoze7.github.io/dino-studio/releases/v0.6/).

Latest accepted baseline: [v0.5.1](https://nadirshahferoze7.github.io/dino-studio/releases/v0.5.1/). Owner rejected v0.6; the 2026-11-26 rest revision did not pass visual QA and was not released as v0.6.1. See [rest study report](docs/REST_STUDY_2026-11-26.md) and PROJECT_STATE for the archived source, validation evidence and next task.

Current rest review candidate: [v0.6.1 continuous rest sequence](https://nadirshahferoze7.github.io/dino-studio/releases/v0.6.1/). v0.5.1 remains the latest approved version; v0.6 and failed studies retained. See [release notes](releases/v0.6.1/README.md) for exact test evidence and limitations.

Latest rest candidate: [v0.6.2 full-cycle continuity rebuild](https://nadirshahferoze7.github.io/dino-studio/releases/v0.6.2/). v0.6.1 was rejected for disconnected sit/sleep/wake continuity. v0.5.1 remains approved. See [release notes](releases/v0.6.2/README.md).

Latest rest review candidate: [v0.6.3 natural rest polish](https://nadirshahferoze7.github.io/dino-studio/releases/v0.6.3/). Owner found v0.6.2 improved but requested further refinement. v0.5.1 remains approved. See [release notes](releases/v0.6.3/README.md).

Latest rest review candidate: [v0.6.4 connected structural body](https://nadirshahferoze7.github.io/dino-studio/releases/v0.6.4/). Owner found v0.6.3 improved but body connections still unsatisfactory. v0.5.1 remains approved. See [release notes](releases/v0.6.4/README.md).

Latest review candidate: [v0.7 whole-body sprite engine](https://nadirshahferoze7.github.io/dino-studio/releases/v0.7/). Owner rejected v0.6.4 and authorized whole-character sprite production. Separate seated and curled-floor rest cycles, optional interpolation and experimental expression gallery. v0.5.1 remains approved. See [release notes](releases/v0.7/README.md).


Repository consolidation has begun: [archives](archives/), [inventory](docs/archive_manifest.json), and `python tools/recover_archives.py --verify-only`. Some historical ZIPs are still Library-only; the canonical reference pack, original turnaround, v0.7 source sheets and videos are now in Git.

Latest review candidate: [v0.7.1 identity-lock sprite pack](https://nadirshahferoze7.github.io/dino-studio/releases/v0.7.1/). Five candidate anchors, 12 unique gold poses and full 28-pose curated floor-rest cycle. Actual source, atlas, render evidence and code in Git. [Storage policy](docs/STORAGE_POLICY.md) · [Sprite production rules](docs/SPRITE_RULES.md) · [Legacy migration audit](docs/ARCHIVE_MIGRATION.md). v0.5.1 remains approved; no speech milestone yet.

Recovered study: [v0.7.2](https://nadirshahferoze7.github.io/dino-studio/releases/v0.7.2/) · [original rendered video](https://nadirshahferoze7.github.io/dino-studio/releases/v0.7.2/evidence/rest-preview.mp4). Not creatively approved. Next: authored, closely spaced whole-body poses; no dialogue before resting performance acceptance.

Latest experiment: [v0.7.3 authored-pose staging study](https://nadirshahferoze7.github.io/dino-studio/releases/v0.7.3/). Crisp source poses replace texture morphing, but movement remains stepped and cross-sheet consistency unresolved. Not accepted; v0.5.1 remains approved.

Latest focused experiment: [v0.7.4 lowering transition](https://nadirshahferoze7.github.io/dino-studio/releases/v0.7.4/). Eight closely spaced complete drawings; remaining tail and volume drift. Not accepted; v0.5.1 remains approved.


## 2026-11-28 — director approval; neural voice milestone complete
Owner responded “agreed” to the delivered v0.9.6 Make room for everyone performance and its final creative-review invitation. Record director acceptance of that kindness scene and DINO-voice-1.0: 70% am_fenrir / 30% am_michael, speed1, exact pinned style/model/runtime already stored. The bounded conversation goal is complete: actual neural auditions, selected/frozen voice recipe, saved recordings/timing, verified prerecorded mobile review and an accepted final guidance scene.

Approval applies to the selected voice baseline and this delivered scene. Retain documented coarse mouth/static-body limitations, lack of model emotion controls, physical-device testing limits and absence of agent auditory scoring. This does not replace canonical visual references or approve all future emotional acting. No new synthesis, media edits, casting trials or Actions. Preserve original assets and previous versions. Next work belongs to the director's next requested Project DINO milestone; no further work is required for this voice milestone.


Current controlled refinement: [v0.9.7 voice-depth comparison](https://nadirshahferoze7.github.io/dino-studio/studies/v0.9.7-depth/),30%Fenrir/70%Michael candidate against the approved70/30. Original voice1.0 and accepted scene remain unchanged until director preference. Saved audio/video only.


## 2026-11-28 — independent studio handoff
Owner explicitly requires continuation even if OpenAI ceases operating. See START_HERE.md, docs/PORTABLE_PRODUCTION.md, docs/DEPENDENCY_REGISTER.md, docs/HANDOFF_GAPS.md, docs/UNIVERSAL_RESTART_PROMPT.md and docs/handoff-inventory.json. Canonical voice 1.1 is approved, v0.9.8 acting remains planning only. Recovered v0.9.1a refinement builder/manifest text; exact original source and final atlas already stored. All 14 archive entries have Git storage. Handoff inventory records all 561 pre-handoff blobs at e16e2a53b8aa86d6b20ca2caabf9bdfe65a7c55c. External model/runtime dependencies remain pinned but not fully vendored; no fresh full-clone or offline rebuild performed. Preserve prior versions and keep documentation provider-neutral. No new Actions.


## Current clinic acting baseline — 3 December 2026

Accepted: [v4 connected body movement](studies/clinic-mixup/acting-v4-body/), accepted listening face and existing recorded Voice B. [Acting lessons and restart instructions](docs/ACTING_LESSONS_2026-12-03.md). The earlier 55-second clinic film still needs rebuilding; older dated statuses are historical.


## Latest clinic review — 2026-12-03

[Film-v2](studies/clinic-mixup/film-v2/) is the completed55-second storyboard-directed review, with original voice/captions and connected body acting. [Backup receipt](docs/CLINIC_FILM_V2_BACKUP.md) records actual Git verification; film creative approval remains pending. All31 original deliveries are restored exactly with tools/restore_clinic_exports.py.


## Latest clinic scene — corrected v3

[Watch the smaller GitHub preview](studies/clinic-mixup/film-v3/Dino_Clinic_Scene_v3_Preview.mp4) · [Source and correction notes](studies/clinic-mixup/film-v3/) · [Verified backup receipt](docs/CLINIC_FILM_V3_BACKUP.md). The original full-quality master, player and source ZIP are restored byte-exactly with `python3 tools/restore_clinic_exports.py --output recovered`. Master data is retained in verified parts; all35 deliveries passed fresh Git-only recovery. Director accepted this corrected scene on4December2026; see the production manual above.
