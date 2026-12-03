# Clinic film-v3 correction

Director screenshots identified visible muzzle overlays on all speakers and missing Dino fingertips. Latest review: studies/clinic-mixup/film-v3. New lip-contour compositor, repaired original mattes, code, screenshots, rejected experiments and QA retained; voice, captions and timing preserved. v2 remains immutable.

Final movie SHA-256:3abdf1a278de31cf7f0e105f5cbc2235416397b69a5711d2de98ab0a74636764. Complete decode/reference-AAC and face/hand/source-restoration checks passed. Normal-speed playback is untested; this is a director review, not an accepted master.

All35 deliveries can be recovered exactly with tools/restore_clinic_exports.py. Transfer status: **complete and verified**, payload 9cf508259a602deeebf0e3cea948725ccd983cd7. No main merge or Pages publication.

## 2026-12-04 retry: bounded master storage
The interrupted transfer was reconciled before retry. The original full-quality MP4 is now retained in15 verified parts under archives/clinic-film-v3-media; the recovery tool always reads those immutable parts for byte-exact exports. A separately labelled1280x720 Preview MP4 (2,669,873 bytes) is directly viewable on GitHub; its AAC is identical to the original master and its complete55-second/1320-frame decode passed. Frozen bound text preserves the exact original source ZIP and player. All35 original delivered artifacts restore with their recorded SHA-256/size. All transfers are now complete.103 changed paths and443 inventoried clinic paths match remote Git blob IDs/sizes. A fresh export of the fetched payload passed the SHA-256 manifest and unchanged canonical-reference checks, then restored all35 delivered files exactly. The full-quality MP4 and source ZIP match their original recorded checksums. See CLINIC_FILM_V3_REMOTE_VERIFICATION.json. This supersedes earlier interrupted/pending statuses.
