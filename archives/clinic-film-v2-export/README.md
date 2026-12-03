# Exact film-v2 delivered files

The MP4 and SRT are stored under studies/clinic-mixup/film-v2. The standalone HTML and exact original source ZIP are reconstructed with byte-preserving recipes in ../clinic-exports/artifacts.json, reusing those exact Git-stored assets. The two archive-only text entries are retained here. This avoids another copy of the same large artwork/movie. Run `python3 tools/restore_clinic_exports.py --output recovered`; it validates every output SHA-256 and size. The original delivered archive retains the historical approval-block wording; current authorization/backup status is in docs/CLINIC_FILM_V2_BACKUP.md.

Shared character/voice/acting notes are frozen under frozen-docs to preserve this original delivery when current project notes evolve. Other exact source bindings point at the immutable film-v2 version; before changing one, retain its original bytes and update the recovery binding.
