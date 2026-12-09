# Woodland Clinic · Reducing duplicate work

Start with the director-approved [v3 six-card PDF](Dino_EHR_Storyboard_v3.pdf) and its [contact sheet](review/v3-contact-sheet.png). The cards are designed for a LinkedIn document post and read without audio. This is a fictional training scenario with no patient data or measured trial results.

## Published release

[Play the narrated interactive lesson](https://nadirshahferoze7.github.io/dino-studio/studies/clinic-ehr-storyboard/interactive/v2/) or open the [LinkedIn release archive](release/README.md) for the final caption, exact walkthrough video and offline recovery instructions.

## Story and learning design

1. Dino checks in. Bird finds his paper file using a medical record (MR) number and records his address.
2. Nurse opens a separate paper form and asks for the address again. Dino asks why.
3. The reader takes the role of improvement lead. Show both forms and ask what they would change before revealing the proposed workflow.
4. The shared electronic health record (EHR) lets Bird enter the address once. Nurse uses the MR number to locate the record, verifies identity and checks the saved address. Ask who should run the trial and what to measure.
5. Bird organises a Tuesday morning trial at both desks. Nurse compares time per patient and address errors with the Monday paper baseline. The trial is a plan; the story contains no outcome claims.
6. The recap separates the roles of Lean (spot duplicate work), EHR (share the record) and project management (give the trial an owner, date and measures). Process improvement is the umbrella. Kaizen can support successive small improvements alongside Lean.

The narrated interactive lesson built from the approved cards lets learners commit to two choices before seeing feedback and a score. It assesses duplicate transcription separately from identity checking and tests the design of the trial. See the [narrated lesson handoff](interactive/v2/README.md) for the source and voice pipeline.

## Visual direction and review

- Use the [canonical hero and turnaround](../../characters/DINO-001/approved/) as visual authority. The [identity file](../../characters/DINO-001/identity.json) records their hashes. Keep the smooth green skin, cream muzzle and underside, amber eyes, rounded head, red neckerchief and brown satchel. Preserve the projecting muzzle and muzzle-to-jaw silhouette when changing expression.
- Keep facial acting restrained and responsive to the beat. In v3 Dino is attentive at reception, mildly puzzled at the second desk, focused while the record is checked, and gently pleased in the recap. His mouth rests closed. Dialogue supplies the words and gaze, brows, posture and hand gestures show intent. Keep hands readable and clear of panel seams.
- The satchel belongs on Dino's anatomical right as the default. The director accepted it switching sides on card 2 as Dino adjusts it while walking between desks. Treat that as a motivated choice specific to this sequence.
- Put dialogue, questions, numbering and footer into selectable PDF text. Source illustration grids are text-free. Separate the two assessable choices from the explanation and keep the labels readable on a phone.
- Card 1 opens with “Dino checks in”. The question “Why Am I Giving My Details Again?” belongs on card 2, where it occurs. Every card uses “Illustrated Scenario · Reducing Duplicate Work”.

## Version history

| File | Status | Change |
|---|---|---|
| [Early individual cards](archive/early-cards/) | Superseded draft | Initial version assumed existing digital records. Kept as production history. |
| [v1 PDF](Dino_EHR_Storyboard.pdf) | Superseded draft | Six-page paper-to-EHR sequence and two learner decisions. |
| [v2 PDF](Dino_EHR_Storyboard_v2.pdf) | Superseded draft | New opening heading, title question moved to card 2, descriptive footer, verified embedded fonts and canonical likeness pass. |
| [v3 PDF](Dino_EHR_Storyboard_v3.pdf) | Approved | Replaced repeated open-mouth smiles with four beat-specific expressions. |

The edited art keeps the original square, 2-by-3 panel grid. V2 and v3 reuse original v1 art on cards 3 and 5 and use their revised sheets on cards 1, 2, 4 and 6. Use exact committed art for rebuilds. If commissioning a new pass, supply the approved reference and the previous grid, specify exactly which panels and features to change, then compare the result at storyboard size. Generated art is scene-specific and does not replace the character references.

## Rebuild and check

Use Python 3 with ReportLab 4.4.9 and PyMuPDF 1.26.6. V2 and v3 expect Liberation Sans Regular and Bold at the Debian paths in the scripts. Run from this directory. To preserve distributed PDFs, rebuild in a scratch copy of the directory. PDF metadata and resulting hashes may differ on rebuild.

```sh
python source/build_ehr_board.py art/v1-paper-to-digital.png
python source/build_ehr_board_v2.py art/v1-paper-to-digital.png art/v2-canonical-likeness.png
python source/build_ehr_board_v3.py art/v1-paper-to-digital.png art/v3-quiet-reactions.png
pdfinfo Dino_EHR_Storyboard_v3.pdf
pdftotext Dino_EHR_Storyboard_v3.pdf -
pdftoppm -scale-to 720 -png Dino_EHR_Storyboard_v3.pdf ehr-review
```

Production review rendered all six v3 cards, checked expressions, image framing and footer legibility, and verified that extracted text matches v2. A clean rebuild of all three PDFs matched the committed reference exports in extracted text and rendered pixels on all 18 pages. V1 retains its historical unembedded fonts; use v3 for distribution. Check the reading order, dialogue and both decision/reveal transitions after future edits. Verify exact committed source and PDF bytes with `sha256sum -c SHA256SUMS`.
