# External dependency register
No OpenAI service is required by stored playback or the recorded-asset scene renderer.

| Dependency | Location / lock | Status |
|---|---|---|
| Kokoro timestamped FP32 model | studies/v0.9.5-mentor/production/model-lock.json | Public upstream revision and SHA-256 pinned; model.onnx (325,532,171 bytes) not vendored |
| Stock voice banks/tokenizer/config | same lock | Pinned upstream; approved derivative blend stored in Git |
| HeadTTS 1.3.0, JS dependencies | studies/v0.9.5-mentor/production/package.json and package-lock.json | npm lock stored; package tarballs/node_modules not vendored |
| Python libraries | release-specific README/scripts | Not all versions pinned; runtime recreation may differ |
| FFmpeg, Node, browser, DejaVu fonts | release instructions | External standard software, not bundled |
| New artwork creation | original source sheets and PROMPTS.md where available | Human or alternative image tool possible; exact original generation service not required to reuse artwork |
| GitHub Pages | static relative routes | Replaceable by any static web host |
For stronger offline resilience, fetch the pinned model and dependencies on a production computer, validate hashes, archive permitted weights, license files, runtime packages and a working environment. Large weights should use split files or independent object storage with checksums, not a single Git blob above GitHub limits. Confirm redistribution rights before mirroring. This handoff does not assert that upstream assets will remain available forever.
