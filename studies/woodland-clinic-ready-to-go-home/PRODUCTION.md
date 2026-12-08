# Woodland Clinic production handoff

## Checkpoint

Scene 01 is a 7.54-second, 1440×810 clip at 24 fps with the daughter’s three scripted lines, captions, room ambience, a slight camera move and restrained facial motion. The small question cloud appears as the dialogue turns to whom she should call. The director responded positively to this cut. The daughter uses Kokoro Heart (`af_heart`), with no dialogue for the father in this scene. Bella remains the selected narrator for the later transition. Dino’s existing voice and character references are linked in the [study index](README.md).

| Scene | Progress |
| --- | --- |
| 01 · Two questions at the bedside | [Original still](scenes/scene-01/bedside-original.png), [question-cloud still](scenes/scene-01/bedside-question.png) and [voiced MP4](scenes/scene-01/Woodland_Clinic_Scene_01.mp4) |
| 01A · Dino pauses to think | [Approved still](scenes/scene-01a-dino-pauses-to-think.png) and [inner monologue](STORYBOARD.md#01a-dino-pauses-to-think) |
| 02 · Dino looks for evidence | [Storyboard still](scenes/scene-02-dino-looks-for-evidence.png) |
| 03 · Rabbit checks the source | [Storyboard still](scenes/scene-03-rabbit-checks-the-source.png) and [guided Mission 1](Woodland_Clinic_Mission_1.html) |
| 04 · The nurse plans the pilot | [Storyboard still](scenes/scene-04-nurse-plans-the-pilot.png) |
| 05–07 · Pilot, follow-up and process change | [Scripted beats](STORYBOARD.md#5-the-first-family-tries-the-check) |

The first cut played through in Chromium with zero dropped frames and a decoded audio track. FFmpeg independently decoded the full file and confirmed H.264 video and stereo AAC audio. The [review contact sheet](scenes/scene-01/review/qa-contact-sheet.jpg) records the bedside introduction, bubble reveal and spoken captions.

Scene 01A is the approved bridge between the bedside question and Dino’s search. It gives his reason for seeking outside evidence. The artwork and inner monologue are ready for production.

## Rebuild Scene 01

Use Python with Playwright 1.62.0, Chromium, FFmpeg with libass and the DejaVu Sans font. The reviewed cut used Chrome Headless Shell 131.0.6778.33. Set `CHROMIUM_EXECUTABLE` to a compatible browser binary when using a separately installed browser. Run from this study directory.

```sh
python scenes/scene-01/source/render.py --output Scene_01_rebuilt.mp4
```

[Dialogue](scenes/scene-01/source/dialogue.wav), [room tone](scenes/scene-01/source/room-tone.wav), [motion and cue timing](scenes/scene-01/source/timing.json), [editable captions](scenes/scene-01/source/captions.ass) and the [shot renderer](scenes/scene-01/source/shot.html) are in Git. The renderer derives its subtitle cues from `timing.json`. These stems let the scene render without TTS or a model download. Use [voice.py](scenes/scene-01/source/voice.py) to regenerate them with Kokoro ONNX 0.5.0, SoundFile and the English v1.0 model. Point `--models` to a directory containing both model files and set `--output-dir` to a fresh directory. Pass that directory to the render script with `--audio-dir`.

- [Kokoro English model](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx) · SHA-256 `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5`
- [Voice bank](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1/voices-v1.0.bin) · SHA-256 `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d`

## Rebuild Mission 1

Use [the mission template, extractor and browser check](mission-source/). Extract the original Q43 workbook with Pillow 13.0.0 installed. The [CQC national tables](https://www.cqc.org.uk/system/files/2026-08/20260826_aip25_National.ods) used for the checked-in HTML have SHA-256 `07fa86c59138a5f52fcce738bd8a66a96319ac344ae0eb677055f6404e9097e2`.

```sh
python mission-source/build.py --workbook /path/to/national-tables.ods --output Mission_1_rebuilt.html
python mission-source/check.py
```

The extractor uses the original artwork already tracked in the studio and builds standalone HTML. The mission has a separate text-dialogue opening. Its browser check covers offline completion and replay at mobile and desktop widths.

## Media provenance

These are the exact originals and reviewed render, with no additional re-encoding for Git.

| Path | Bytes | SHA-256 |
| --- | ---: | --- |
| [scenes/scene-01/bedside-original.png](scenes/scene-01/bedside-original.png) | 2247575 | `ed9a812b6bfe9abc8a445dff6f3af3c6c3a353ae09f7a68bafdf6021d44a4c12` |
| [scenes/scene-01/bedside-question.png](scenes/scene-01/bedside-question.png) | 2109690 | `e6611583db7b9d09c8ee029b2d3dd3f09a94a20f23c57d02dfd5d0ecfcb26baa` |
| [scenes/scene-01/Woodland_Clinic_Scene_01.mp4](scenes/scene-01/Woodland_Clinic_Scene_01.mp4) | 2237576 | `5ca2dd1a4d28f5c4e20a9de661a46be4690aea8fadff870b470fa120b57c0279` |
| [scenes/scene-02-dino-looks-for-evidence.png](scenes/scene-02-dino-looks-for-evidence.png) | 2107568 | `8f30f7b796bc1d1a4931bef576feeb81db51b043f4e661e7d16dae5640142cf1` |
| [scenes/scene-03-rabbit-checks-the-source.png](scenes/scene-03-rabbit-checks-the-source.png) | 2234359 | `fa47b1354489ebe0193d4a6c0ed088df7e2f62b212325e5b019c897bfd1dfc6b` |
| [scenes/scene-04-nurse-plans-the-pilot.png](scenes/scene-04-nurse-plans-the-pilot.png) | 2231567 | `a50912bfdff6a12265b543182d85b5d274ef0433a2341318d2865ed54179aeea` |
| [scenes/scene-01/source/dialogue.wav](scenes/scene-01/source/dialogue.wav) | 361100 | `169469dd1d31b7711e0d2596393e9fee3c931fce8a56750b23852734553b34e1` |
| [scenes/scene-01/source/room-tone.wav](scenes/scene-01/source/room-tone.wav) | 361100 | `ec6b568138dd9770c856dced31a1728940ebe50e66027d6ed64a3634c15f3af1` |
| [scenes/scene-01/review/qa-contact-sheet.jpg](scenes/scene-01/review/qa-contact-sheet.jpg) | 65434 | `af7faa601c600c377f38e0be1590fcdfa5116c291b379dab33503741c2ec357c` |
| [scenes/scene-01a-dino-pauses-to-think.png](scenes/scene-01a-dino-pauses-to-think.png) | 1926088 | `07562d7bb2aa765eef0e6f4ce61a00a74aec851a63c686201676d7d486ebdd4f` |
