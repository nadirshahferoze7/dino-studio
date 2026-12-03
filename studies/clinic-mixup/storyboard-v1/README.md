# Dialogue storyboard v1 - review before animation

The director requested a sample image for each dialogue to confirm direction and basic actions before the complete film. This package contains ten selected original PNGs: all eight spoken lines and the quiet comparison and corrected-card checks. Exact dialogue, intended speaker/listener actions, timing and prop continuity are in storyboard.json. Open STORYBOARD.md or Dino_Clinic_Dialogue_Storyboard_v1.pdf for the visual sequence.

Status: direction candidates; director approval pending. The accepted v4 body movement, original listening artwork, character canon and recorded Voice B are unchanged. These new generated stills propose staging/expressions; they do not establish a new character master or demonstrate completed animation. Do not start the full-film rebuild before this review.

## Rebuild the review PDF

Run `python3 studies/clinic-mixup/storyboard-v1/build_pdf.py` from the repository root. Requires Python 3, Pillow, ReportLab and DejaVu Sans TTF fonts. Set DINO_FONT_DIR to a user-profile font folder when the default Linux font folder is unavailable. The selected PNG files are not modified by the PDF export. No fresh generation, voice synthesis or browser is required to assemble the document.

## Source and QA

image_prompts.json records the built-in image generation prompts and references. Exact generative re-creation is not promised: the preserved PNGs are the continuation source. Superseded initial 09/10 images are retained with their card-continuity corrections explained. qa.json records content/layout checks and selected-file hashes. All ten PDF pages were rendered and inspected, and all eight dialogue strings match the existing recording specification.

## Next decision

The director reviews the numbered frames for expressions, gaze, pose, listener response and prop actions. Apply requested corrections to the storyboard before animating the complete clinic story. Frame 07 captures the verification moment of a multi-part line; its notes retain acknowledgement before checking and retrieval afterward. After the fox's line, the same composition can settle into a quiet comfortable ending.
