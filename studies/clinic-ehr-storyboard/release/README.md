# Woodland Clinic · LinkedIn release archive

The director confirmed posting the Woodland Clinic EHR scenario. [Woodland_Clinic_LinkedIn_Post.txt](Woodland_Clinic_LinkedIn_Post.txt) preserves the supplied caption and five hashtags byte for byte. [LinkedIn_Post.txt](LinkedIn_Post.txt) is the posting draft that includes the lesson URL.

| Deliverable | Location |
| --- | --- |
| Public narrated lesson | [Play on GitHub Pages](https://nadirshahferoze7.github.io/dino-studio/studies/clinic-ehr-storyboard/interactive/v2/) |
| Approved six-card storyboard | [Dino_EHR_Storyboard_v3.pdf](../Dino_EHR_Storyboard_v3.pdf) |
| Editable interactive source and voice cues | [Narrated lesson handoff](../interactive/v2/README.md) |
| Final 1:34 narrated walkthrough | [Exact MP4 bytes as ordered parts](video-parts/) |
| Offline narrated HTML | Rebuild from the committed lesson files using the restore command below |

## Restore and verify from a clone

From the repository root on the production branch, run with Python 3.11 or later:

```sh
python3 studies/clinic-ehr-storyboard/release/restore-release.py /path/to/empty-output-directory
```

The script checks each MP4 part, assembles the original 3,967,876-byte video, rebuilds the standalone HTML, and copies the PDF and both caption files. It checks all five outputs against [DELIVERABLES.sha256](DELIVERABLES.sha256). It uses the Git checkout and Python standard library. The video is 1920 × 1080 at 30 fps with H.264 video and AAC audio. The walkthrough preserves the six narrated scenes, both correct choices, their feedback, and the final 2/2 recap.

## Publication evidence

- The GitHub Pages release is [`c404ce8`](https://github.com/nadirshahferoze7/dino-studio/commit/c404ce8e70eeef1a2833df5b1e76463e7fba1f34). Desktop and phone-width Chromium checks covered all six images and recordings, the corrected Scene 1 cue, pause and resume, both choices, final scoring, and restart.
- [`d6af8de`](https://github.com/nadirshahferoze7/dino-studio/commit/d6af8de3094d666e0ed5179e2f3275f37cac8d8e) contains the final editable source and corrected pronunciation. The standalone HTML rebuild was byte-for-byte identical to the delivered offline file.
- The approved storyboard, original artwork, earlier iterations and checksums are indexed in the [scene handoff](../README.md).
