# Exact clinic exports and original inputs

This folder retains the exact bytes needed to recover every clinic deliverable and original input available during the 3 December backup. Identical artwork, voice and videos already in the repository are referenced by their existing paths. Unique payloads are stored in data/. ZIP metadata and entry order, and standalone HTML base64 assembly, are retained in artifacts.json.

Run from the repository root with Python 3 only:

```bash
python3 tools/restore_clinic_exports.py --output recovered-clinic-files
```

The command restores the original filenames and verifies every output against its recorded SHA-256 and byte count. All ZIP recipes were rebuilt byte-for-byte against the delivered archives during backup. This is an exact recoverable representation; source ZIPs are reconstructed rather than stored a second time as large duplicate files. Existing raw project sources and prerecorded v3/v4 videos remain directly accessible in studies/clinic-mixup/.

Scope: all files in this session's deliverables/ and inputs/, the original accepted listening image, and the source asset review boards. Temporary cache files, transfer requests and unrelated workspace data are excluded. No ChatGPT account or service is needed to restore.

Validation on 3 December 2026: restored and SHA-256/size-verified all 27 artifacts (76,282,437 original bytes) into a fresh output folder. PCM payloads use standard-library zlib decompression. Original ZIP headers are preserved where needed; the recipes record compressor settings/version and final hashes. A future compressor change can be detected by the output checks; all uncompressed source contents remain available from the referenced repository files.
