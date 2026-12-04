# Recovery, rebuild and verification

## Contents

1. Choose recovery or rendering
2. Recover the original deliveries
3. Restore a portable source workspace
4. Runtime and render commands
5. Targeted verification and evidence
6. Archive and Git persistence
7. Troubleshooting

Commands below assume a terminal at the dino-studio repository root unless a cd is shown. The original renderer resolves dependencies relative to its own file, so retain the directory layout. Use a fresh task directory for outputs; do not overwrite the accepted media or historical evidence.

## 1. Choose recovery or rendering

If the request is “give me the scene again”, “retry upload” or “restore the accepted result”, recover the original bytes. No image generation, TTS or re-encoding is necessary. If the request is to alter the scene, create a versioned working copy, preserve the accepted version and render the changed copy.

Read the current branch and latest state. This scene's branch is production/clinic-film-v2, not main. The original fully verified checkpoint before this manual is b29f4fd57df8c68cf6bee95ac4fa8819e2ea2ee6. Use its immutable tree when investigating historical bytes; use the latest production branch for this manual.

When obtaining a fresh checkout using an authorized Git service, clone the existing repository and select that production branch. An equivalent ordinary terminal command, where network/authentication permits, is:

~~~bash
git clone --branch production/clinic-film-v2 --single-branch https://github.com/nadirshahferoze7/dino-studio.git
cd dino-studio
git status --short
~~~

The clone command is a portable instruction; the historical independent proof used a fresh export of the fetched Git commit. Do not claim a fresh clone was performed merely because the command is documented.

## 2. Recover the original deliveries

Requires Python standard library only:

~~~bash
python3 tools/verify_clinic_handoff.py
python3 tools/verify_clinic_production_manual.py
python3 tools/restore_clinic_exports.py --output recovered-clinic
~~~

The recovery tool checks exact expected size/SHA-256 for each artifact and returns all35 original clinic delivery/input files. The important current outputs are:

~~~text
recovered-clinic/deliverables/Dino_Clinic_Scene_v3.mp4
recovered-clinic/deliverables/Dino_Clinic_Scene_v3.html
recovered-clinic/deliverables/Dino_Clinic_Scene_v3.srt
recovered-clinic/deliverables/Dino_Clinic_Scene_v3_Source.zip
~~~

The master is reconstructed from archives/clinic-film-v3-media/master-001.part through master-015.part. Each part and the concatenation are checked. The recovery function deliberately reads the immutable parts even if a locally rendered movie of the same name exists. A subsequent render must not change the exact export source.

Expected master:7,653,785bytes; SHA-256 3abdf1a278de31cf7f0e105f5cbc2235416397b69a5711d2de98ab0a74636764. Expected original source ZIP:64,677,060bytes; SHA-256 5ee6c2f493bd5ff8ecf4de6d3233a109715082a751951f5e1f81b381527572f4.

For watching, open the recovered standalone HTML or the MP4. The repository's directly viewable file is Dino_Clinic_Scene_v3_Preview.mp4, a separately labeled720p copy. Opening a file is not evidence that it was watched or that replay passed.

## 3. Restore a portable source workspace

The original ZIP has130 entries:128 inventoried source/media/evidence entries plus START_HERE.txt and SOURCE_INVENTORY.json. The ZIP is an independent production package, not a complete copy of all project history.

Extract into a fresh directory:

~~~bash
python3 -m zipfile -t recovered-clinic/deliverables/Dino_Clinic_Scene_v3_Source.zip
python3 -m zipfile -e recovered-clinic/deliverables/Dino_Clinic_Scene_v3_Source.zip clinic-rebuild
~~~

Use tools/verify_clinic_production_manual.py --smoke-source clinic-rebuild after preparing the runtime. It checks every source inventory entry and renders two reference RGB frames in a new process. The script does not rewrite the accepted renderer, proofs or media.

The original ZIP has the correct full-master review.html template for its package.py. **Use this extracted source for the documented original finish path.** In the latest Git working tree, review.html was later pointed at the smaller Preview MP4. The old package.py replaces only a src referring to the full MP4 name; running it against that newer review.html would not embed the master. Do not publish that result as a standalone player. Preserve historical source and fix a new version's packaging explicitly if you choose to work directly from the current Git folder.

## 4. Runtime and render commands

Recorded production runtime:

| Component | Tested version |
| --- | --- |
| Python | 3.12.16 |
| Pillow | 13.0.0 |
| NumPy | 2.3.5 |
| SciPy | 1.17.0 |
| opencv-python-headless | 4.11.0.86 |
| FFmpeg / ffprobe | 7.1.5, libx264 and AAC available |
| Fonts | DejaVu Sans regular/bold at /usr/share/fonts/truetype/dejavu/ |

These are observed pins, not a promise of permanent package availability or compatibility with every OS/CPU. requirements.txt records Python packages. The FFmpeg executable and fonts must be supplied separately. No TTS model, cloud credential, GPU or browser is needed to render saved source. A player is needed for motion review. Dependencies are documented, not fully vendored for a new offline machine.

Use an existing compatible runtime where possible. A task-local installation, if needed and available, is:

~~~bash
python3 -m pip install --target ./clinic-runtime -r docs/clinic-production/requirements.txt
~~~

To verify installed versions without relying on the ambient Python path:

~~~bash
PYTHONPATH="$PWD/clinic-runtime" python3 -c 'import PIL,numpy,scipy,cv2; print(PIL.__version__,numpy.__version__,scipy.__version__,cv2.__version__)'
ffmpeg -version
ffprobe -version
~~~

For rendering from the extracted source with that task-local runtime, establish PYTHONPATH before changing directory:

~~~bash
export PYTHONPATH="$PWD/clinic-runtime${PYTHONPATH:+:$PYTHONPATH}"
python3 tools/verify_clinic_production_manual.py --smoke-source clinic-rebuild
cd clinic-rebuild/studies/clinic-mixup/film-v3
python3 verify_faces.py
python3 build.py --stills
python3 build.py --range 27 34.5
~~~

The range render writes a test file and also constructs the full dialogue.wav/SRT. It does not replace the full movie unless the range is exactly0–55. Inspect the short correction sequence before a full render when actually changing behavior.

Full scene and original packaging, inside the same extracted film-v3 directory:

~~~bash
python3 build.py
python3 package.py
python3 export_source.py
~~~

package.py writes exports under clinic-rebuild/deliverables, not into the original repository delivery folder. export_source.py can take an explicit ZIP output path as its first argument. A newly created ZIP may differ from the original because the directory contents or runtime changed; byte-exact original restoration remains the recovery tool's job.

The extracted ZIP already includes the corrected hand PNGs. Do not rerun repair_hands.py merely to watch or rebuild the accepted film. Run it only in a disposable workspace when reproducing/testing that repair; it writes assets/layers.json, three layers and repair evidence. Its native RGB/seeds are preserved, but segmentation/encoding reproducibility across different library builds is not guaranteed. For current exact appearance, use saved accepted mattes.

The v3 renderer's FONT is a fixed Linux path; unlike some older project builders, it does not read DINO_FONT_DIR. On Windows, install/use available free DejaVu files in an authorized user folder, then adjust FONT and the font references in the copied finishing/face-review code. Record that adaptation as a new runtime; exact RGB hash matching may change. No fresh Windows rebuild is claimed here.

## 5. Targeted verification and evidence

From repository root, after runtime setup:

~~~bash
python3 tools/verify_clinic_handoff.py
python3 tools/verify_clinic_production_manual.py --smoke-source clinic-rebuild --receipt clinic-rebuild/manual-smoke-receipt.json
~~~

The second script verifies machine contract/source hashes, media-part data, storyboard/dialogue/caption invariants, preserved approvals/references and, optionally, extracted-source inventory and RGB hashes. Default operation is read-only. A receipt is written only to the requested path. A small metadata/hash check is not a replacement for the full35-file recovery proof or creative review.

Reference RGB frames, before lossy video encoding:

| Time | SHA-256 of render(t).tobytes() |
| --- | --- |
| 13.8 s | a1eb8ae19bacc14651f6db093a681b7fafd8a718b44690d4194136846bdced66 |
| 33.3 s | 362d382f6c988b7dd232818657f9929592def8d767f0d82b4dbbae22e221e046 |

For a new encode, perform the final-media checks in package.py and review the encoded contact sheet. Match checks to the change: mouth work needs enlarged rest/half/peak/end sequences on all nine controls; hand work needs source-vs-alpha comparison of all ten Dino poses and the repaired landmarks; body changes need sole/contact and deformation checks; captions/learning changes need actual on-screen readability and timing checks.

When a player is available, actually play at normal speed through the quiet comparisons, acknowledgement, relief and ending; test pause/replay/end. Record which player/runtime and exact output was watched. V3 host browser playback was not performed in the original production run. If blocked, state it; never transplant v1 or a short study's player test into v3's receipt.

## 6. Archive and Git persistence

Exact source/player recovery uses frozen text, ZIP headers/footers and raw-deflate recipes in archives/clinic-exports/artifacts.json. Generic re-zipping is not byte-exact recovery. Original version sources and bound docs stay immutable. Before changing a dependency referenced by a recipe, preserve its original bytes under the archive path and update the binding, then prove all35 restores still match. Prefer adding this new manual rather than rewriting historical artifacts.

For every completed change:

1. Inspect current branch/remote tree and worktree; preserve unrelated work.
2. Save source, exact inputs/outputs, meaningful rejected attempts, evidence, updated state/change log and checksums. Keep credentials/personal data out of this public repository.
3. Refresh docs/clinic-handoff-manifest.json for intentional mutable/new records. Never change a recorded artifact hash to disguise a damaged original.
4. Run manifest and exact recovery checks; inspect the relevant output.
5. Commit to the authorized production branch; use ordinary Git if authenticated or the connected Git service if CLI write credentials are absent.
6. Verify the stored commit tree's path, byte size and Git blob ID against the local change. A local commit, manifest pointer or attempted upload is not remote durability.
7. For a material source/media milestone, export/fetch the remote commit into a separate directory and verify/recover from those remote bytes.

The existing authorization covers this clinic backup on production/clinic-film-v2. It does not authorize a main merge, Pages publication or a new Actions workflow. Do not invent a new permission gate for saving already authorized notes.

If a binary call is interrupted, read the remote state and reuse already stored objects. The accepted master was split into512KiB-or-smaller parts after long transfer failures. That was a recovery choice, not proof of a documented hard API size limit. Another retry showed an explicit tool-catalog-change rejection; preparing file content first and invoking the freshly discovered write tool in a separate call succeeded. Keep these causes distinct.

## 7. Troubleshooting

| Symptom | Check / response |
| --- | --- |
| cv2 import missing | Use the task-local OpenCV path or install the pinned dependency; do not switch rendering frameworks |
| Font file missing | Check actual renderer's FONT constant and regular/bold files; adapt only a working copy |
| Film-v3 assets missing | Restore the adjacent v2/storyboard/audio/timing tree or use the original source ZIP |
| A new encode differs in SHA | Distinguish encoding changes from appearance; restore original bytes for exact delivery, compare RGB samples for source reproduction |
| Standalone HTML still points to Preview | Use the frozen original source template or explicitly embed the full MP4 in a new packaging implementation and verify the data URI |
| Rectangle or pale lip seam reappears | Check narrow support, same-pose registration, native guide and source-cavity coverage; do not opacity-fade the crop |
| Fingers still missing after more padding | Inspect original alpha; restore definite nail foreground first, then update padded origin/size |
| Brown/tree pixels around thumb | Inspect native pose03 allowed polygon and actual thumb coordinates; reject broad color foreground rules |
| Browser wrapper exists but cannot launch | Verify executable/runtime, use an available player; report unperformed playback accurately |
| CLI push asks for Username | Use authorized connected Git API; do not expose credentials or infer read access implies write access |
| Stale tool catalog rejection | Rediscover the relevant tool and retry only the needed operation after checking remote state |
| Binary read reports UnicodeDecodeError | It is not a binary integrity proof; use fetched tree/object checks and fresh Git export |
| Old README says pending | Consult APPROVAL.md and latest state; preserve original archive bytes |
