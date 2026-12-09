# Woodland Clinic · Narrated interactive lesson v2

Open [index.html](index.html) from a cloned repository or static server. Start audio with **Play scene audio**. Playback highlights each spoken line, including the two decision prompts, and places a named marker near the speaker in the illustration. The Narrator tag sits in the corner. Pause and resume keep the current position. Moving between scenes stops playback. The answer options and individualized feedback are read on screen.

This lesson is [live on GitHub Pages](https://nadirshahferoze7.github.io/dino-studio/studies/clinic-ehr-storyboard/interactive/v2/). The release includes Emma’s corrected pronunciation of “improvement lead” in Scene 1. The [release archive](../../release/README.md) restores the exact delivered offline HTML and final walkthrough.

## Voice cast

| Role | Voice | Status |
| --- | --- | --- |
| Dino | 30% Fenrir · 70% Michael | Approved DINO-voice-1.1, Voice B |
| Rabbit Nurse | Heart | Working voice from the accepted Clinic Mix-Up film |
| Bird | Liam | New character voice candidate for review |
| Narrator | Emma | Separate narration voice for this lesson |

[Rabbit Nurse's film casting source](https://github.com/nadirshahferoze7/dino-studio/blob/27d592dbe3de8491836eb7be608240a868338953/studies/clinic-mixup/spec.json) documents the voice used there. [voice-lock.json](voice-lock.json) records the precise identifiers and checksums used here. This preview does not confer voice approval.

## Source and verification

- [spoken.js](spoken.js) holds the visible lines, spoken overrides for numbers/initials, and the artwork-relative speaker positions. The six panels are the exact v1 artwork derivatives.
- [audio](audio/) holds six 24 kHz mono MP3 tracks. [audio-cues.js](audio-cues.js) records the PCM-based line intervals. Gaps clear the marker between lines.
- Rebuild with Node and FFmpeg. Install the existing pinned npm dependencies from the `studies/v0.9.5-mentor/production` package and lock at the recorded film commit into a scratch runtime directory. Set `DINO_TTS_RUNTIME` to that directory and `DINO_MODEL` to the pinned model directory populated with the files in the voice lock. The approved custom voice bank lives at `studies/v0.9.7-depth/production/voices/dino_fenrir_michael_30_70.bin` at the same commit. Run `node synthesize.mjs` in a scratch copy of this version. The script verifies source hashes before producing audio.
- Run `python export-preview.py /path/to/Woodland_Clinic_Interactive_v2_Narrated.html` to generate the one-file offline preview from the committed playback assets. Playback requires no model runtime.
- Chromium at 1440 px and 375 px verified real playback, line and label matching, pause, resume, scene changes, both voiced prompts, replay and restart. FFmpeg decoded all six tracks. The scored lesson regression passed at 0/2, 1/2 and 2/2. See the [speaker and line cue on a phone-width layout](review.webp). Voice delivery awaits creative listening review.
