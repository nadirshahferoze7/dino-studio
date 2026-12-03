# v3 defect checks

Director feedback: a visible skin rectangle around the speaking mouth on all characters, and amputated Dino fingertips in multiple shots. Original screenshots are under feedback. v2 is preserved and superseded for this review.

Nine mouth/pose controls were checked at19 apertures: original support-border, nose and exterior pixels stay unchanged; face alpha is unchanged. Full hand/source comparison covered all10 Dino poses. Poses01,03,09 required repair; their new masks preserve source RGB and complete fingertip landmark alpha, with padded bounds. Enlarged lip sequences, rest/open face strips and before/after frames were inspected. See evidence/face-hand-verification.json. These numeric checks support the actual visual review and do not independently prove naturalness.

A broad skin transplant is not used. A native-boundary, screened gradient solve prepares a fixed rest face only within the lip-contour union plus4px. The surrounding skin is native. During speech only the source dark/pink cavity is resampled. Nose classification is actor-specific so cream skin cannot become an accidental straight clipping mask. Pure geometric jaw closure was rejected after contour distortion was observed.

Final encode checks are recorded in evidence/verification.json: full decode, duration55s,1320frames, reference AAC/PCM, quiet checks and exact original voice hashes. Final movie samples, not only renderer stills, are inspected. Normal-speed browser playback is not claimed: the host's Chromium wrapper lacks its executable. Scene creative acceptance remains pending.
