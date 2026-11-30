# Voice pipeline — prerecorded production and review

## Current dialogue production

Use [Voice B v1.1](../characters/DINO-001/voice.json). Select the kindness line from [the locked recording](../studies/v0.9.7-depth/media/kindness.wav). For the new fox sentence, follow the [CPU synthesis instructions](PORTABLE_PRODUCTION.md) and save a separate take.

## Historical auditions and scene production

HeadTTS1.3.0 / timestamped Kokoro is the executed primary neural engine. No Edge TTS. Production runs on a studio CPU with FP32 model revision and file hashes pinned in studies/v0.9.4-auditions/production/model-lock.json. Direct upstream Node worker generates real speech and predicted phoneme/viseme timing. First successful sample gated the remaining14. See the version README for exact reproduction and limitations.

Review pages play saved MP3/WAV/MP4 and JSON cues only; no AI runtime or model downloads on the director’s phone. v0.9.3 browser inference experiment remains historical, not the review interface. Raw engine WAV bytes retained; repaired masters correct only a four-byte RIFF size error. Model weights are fetched from pinned upstream revision for production, never needed for existing performance playback.

Controlled shortlist: am_puck,am_fenrir,am_liam, five identical lines each at speed1. Emotion is dialogue intention, not a controllable parameter. Timing is predicted duration, not forced acoustic alignment. Preserve the source study artwork; do not promote it to canonical identity. No listening scores or permanent voice selection until actual creative listening/approval. No new GitHub Actions.


## 2026-11-28 — mentor-range continuation
Current mentor-range production is v0.9.5: original Fenrir plus75/25Fenrir/Puck and70/30Fenrir/Michael style banks, same five approved mentor lines, speed1. Blend scripts/source locks/actual derivative .bin files are preserved. Generator requests raw PCM and writes a valid RIFF container, retaining all PCM samples. Review remains prerecorded only. No emotional conditioning, pitch effects or auditory-score claims.

Mentor v0.9.5 hosted playback and360/390/430px layout checks passed. Audio quality remains for director listening; no emotional-control guarantee or permanent selection. Production remains model execution; review remains saved-asset playback only.


## 2026-11-28 — selected-voice acceptance scene
v0.9.6 kindness acceptance scene uses the frozen selected recipe, no casting sweep or engine change.3 raw-PCM chapters concatenated with explicit pauses, original samples retained; predicted mouth/word timing offset by exact PCM sample counts. Rendered video carries captions. Review remains saved video/audio only.
