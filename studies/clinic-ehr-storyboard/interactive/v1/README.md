# Woodland Clinic · Reducing duplicate work

Interactive v1 candidate based on the director-approved [six-card storyboard](../../Dino_EHR_Storyboard_v3.pdf). The original storyboard [handoff](../../README.md) records the source artwork and visual approvals.

Open [index.html](index.html) in a browser from this directory. The page uses vanilla HTML, CSS and JavaScript and works from a local clone or a static web server. No network or build step is needed for normal use. The attempt lasts while the page is open.

## Learning design

- Scene 3 asks the learner to identify the duplicate entry. The fixed feedback distinguishes rewriting an address from using the MR number and confirming identity.
- Scene 4 asks the learner to plan a manageable trial. The strongest option names an owner, tests both desks and compares the same two measures with the paper baseline. Monday and Tuesday are part of the fictional trial plan. The lesson gives no measured results.
- A checked answer is fixed for the current run. Each correct answer earns one point. Back retains the checked choices. The recap shows the score out of two and Start over clears the run.

## Rebuild and review

Run `python build-panels.py` in this directory with PyMuPDF 1.26.6 and Pillow 13.0.0. The script verifies the exact v3 PDF SHA-256 before exporting six 856 × 540 WebP crops. The duplicate address overlays come from the approved PDF.

Chromium at 1440 × 950 and 375 × 812 ran complete attempts yielding 2/2, 1/2 and 0/2. Checks covered image decoding on all scenes, horizontal overflow, keyboard radio selection and submission, focus on feedback, gating advancement, preserving locked decisions on Back, restarting and browser errors. Production review compared all six artwork regions with the v3 sequence and inspected the [desktop feedback](review/desktop.webp) and [mobile trial decision](review/mobile.webp). The preview awaits director review.
