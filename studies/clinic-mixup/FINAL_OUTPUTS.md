# Dino Spots the Clinic Mix-Up — final outputs

Director reported posting this work on LinkedIn on9December2026. This is the single current index for this scenario; the separate EHR/duplicate-details story has its own branch and deliverables.

| Output | Stored source / viewing copy |
| --- | --- |
| Final accepted55-second movie, film-v3 | [GitHub viewing copy](film-v3/Dino_Clinic_Scene_v3_Preview.mp4); original1600×900 master is retained losslessly in verified parts and restored by the tools below |
| Final footer-free story card | [PNG](linkedin-card-v2/Dino_Clinic_Mixup_Story_Card_No_Footer.png) |
| Latest prepared LinkedIn text and tags | [Post text](linkedin-card-v2/LinkedIn_Post.txt) |
| Earlier interactive activity | [Self-contained HTML source](index.html): voices, wristband/card comparison, two choices, retry feedback and replay; earlier artwork, not an interactive conversion of film-v3 |
| Storyboard and ten selected images | [Repository PDF](storyboard-v1/Dino_Clinic_Dialogue_Storyboard_v1.pdf) · [Images](storyboard-v1/frames) · [Direction](storyboard-v1/STORYBOARD.md). Exact original delivered PDF bytes are also retained in the final-collection recipe |
| Movie player and editable captions | [Player source](film-v3/review.html) · [SRT](film-v3/Dino_Clinic_Scene_v3.srt). The original standalone embedded player is restored exactly with the original exports |
| Source and production handoff | [Film source](film-v3) · [Complete manual](../../../docs/clinic-production/README.md) · [Restart prompt](../../../docs/clinic-production/RESTART_PROMPT.md) |
| Original39-file final collection | [Archive recipe](../../../archives/clinic-final-delivery-v1/manifest.json) · [Restoration tool](../../../tools/restore_clinic_final_outputs.py) |

## Restore the exact final collection

The full prepared backup was explicitly approved, saved and verified on9December2026. See [verification](../../../docs/CLINIC_FINAL_DELIVERY_VERIFICATION.json). From a complete checkout of this production branch:

~~~bash
python3 tools/restore_clinic_final_outputs.py --output recovered-clinic-final
~~~

The tool restores the original108,125,758-byte Dino_Clinic_Mixup_Final_Outputs.zip and its39 files, then checks the exact SHA-256 and ZIP CRC. Open recovered-clinic-final/Dino_Clinic_Mixup_Final_Outputs/00_START_HERE.html to browse the collection. No ChatGPT account, service, inference or external model is required. A browser/player is needed to view the restored HTML/video normally.

Read-only recovery verification:

~~~bash
python3 tools/restore_clinic_final_outputs.py --verify-only
~~~

The earlier35 exact clinic exports retain their existing tool:

~~~bash
python3 tools/restore_clinic_exports.py --output recovered-clinic-history
~~~

The original combined ZIP predates discovery of the separately stored interactive prototype; that activity remains independently available at index.html above. The archive is preserved exactly rather than silently changed.

## Current status and boundaries

The corrected film was creatively accepted on4December2026. The footer-free card and shorter post are later sharing revisions. Older pending/candidate wording inside immutable source/player/PDF files is historical; consult the later approval record. The director's report establishes that they posted the work, not an independently verified post URL or upload configuration.

All backups stay on production/clinic-film-v2. This checkpoint does not merge main, publish another Pages route or create an Actions workflow. Historical normal-speed v3 host playback remains unperformed. Storing the activity is not a new playback, scoring or SCORM certification.
