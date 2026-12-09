# Exact final clinic collection

The director explicitly approved the full prepared payload and named destination on9December2026, resolving the earlier review blocker. The authorization record is docs/CLINIC_BACKUP_APPROVAL_PENDING.json; its status supersedes its historical filename.

manifest.json preserves the original39-entry ZIP layout, headers, compression hashes and central directory/footer. It references existing immutable Git files or original export recipes rather than duplicating the full108MB archive. The original delivered storyboard PDF has its own11 SHA-256-checked binary parts because its bytes differ from the repository PDF. The footer-free card and latest post live in studies/clinic-mixup/linkedin-card-v2.

~~~bash
python3 tools/restore_clinic_final_outputs.py --output recovered-clinic-final
python3 tools/restore_clinic_final_outputs.py --verify-only
~~~

Expected ZIP:108,125,758bytes; SHA-256 ee65e333f40f6927e6fe6a3e56f6d6a47f349435bd4e45efafb217cf13ba4659. The first command restores the exact ZIP and its browsing folder. Open the restored00_START_HERE.html after recovery. The second verifies the complete reconstruction without writing output files.

The original collection was assembled8December2026. This backup was requested9December2026 after the director reported posting. Its internal README/index remain original snapshots, including their original dates. Current status and direct source links are in studies/clinic-mixup/FINAL_OUTPUTS.md. The earlier interactive prototype is stored separately at studies/clinic-mixup/index.html; it was not inside this original ZIP and has not been silently added to it.

No browser/playback or live LinkedIn-post verification is implied by exact-byte recovery. This recipe does not alter the earlier35 delivered-artifact recipes.
