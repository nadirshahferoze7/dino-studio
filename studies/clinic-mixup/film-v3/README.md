# Clinic scene v3 — mouth seams and fingertips

Director found visible mouth-overlay rectangles on all three characters and clipped Dino fingers in v2. This version replaces raw rectangular muzzle crops with a fixed, skin-matched face and mouth-cavity-only speech; repairs the original finger mattes in shots01,03,09. Existing voice, timeline, captions, quiet checks, framing and connected body performance are reused. Review status: pending director approval.

## Method

A narrow lip-contour union plus a four-pixel margin, clipped to a rounded interior, excludes nostrils and the head silhouette. The matched resting drawing is integrated once by an aligned, screened Poisson solve with native pixels as fixed boundary values and an annulus-fitted colour guide. Screening prevents a dark cavity halo. During animation only the native dark/pink cavity pixels are resampled into the lip opening; external skin pixels are not faded in a rectangle. This is a limited 2.5D facial compositor, not a full facial rig.

Hand repairs use full-resolution original artwork, nail-colour constraints and foreground landmarks. Original RGB is unchanged; corrected alpha includes all fingertips. Full-frame character layer padding prevents a newly recovered tip from reaching its crop boundary. No new generated hand or new voice.

## Rebuild

Use the tested film-v2 runtime (Python3.12, Pillow, NumPy, SciPy, OpenCV4.11, FFmpeg and DejaVu fonts). Keep ../film-v2/assets, ../storyboard-v1/frames, ../audio, ../timing and ../film-v1/scene-list.json beside this folder.

```bash
python3 repair_hands.py
python3 verify_faces.py
python3 build.py --stills
python3 build.py
python3 package.py
```

An isolated OpenCV folder may be added through PYTHONPATH. No inference, credentials or speech model download is required. v2 source/media remain immutable, including their earlier failures and exact-export bindings. Current baseline shared files are referenced rather than duplicated in Git. The portable v3 source package includes those dependencies.

## Evidence and limits

verify_faces.py checks9 mouth supports over19 apertures, exact exterior/nose pixels and unchanged alpha, plus original-RGB and fingertip-alpha landmarks on the three repaired poses. Enlarged source/matte and before/after film-frame comparisons and moving face strips accompany the actual encoded samples. A geometry-only closure was rejected because it exposed/distorted the muzzle contour; code and visual evidence retained under rejected. These checks support review; they do not assert creative acceptance. Normal-speed browser playback is untested because the available Chromium wrapper lacks its executable.

## Video backup and direct review

[Play the GitHub preview](Dino_Clinic_Scene_v3_Preview.mp4). It is a smaller1280x720 viewing copy. The full1600x900 master is stored byte-exactly in archives/clinic-film-v3-media parts. `python3 tools/restore_clinic_exports.py --output recovered` from repository root restores the original master, standalone player, captions and source ZIP; each SHA-256 is checked. The source ZIP retains the original README/player text and includes the full master.
