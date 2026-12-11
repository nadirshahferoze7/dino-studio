# Woodland Clinic · Why Am I Giving My Details Again?

An editable H5P Branching Scenario for the H5P Awards. The learner acts as the improvement lead at a fictional clinic and decides what to change after Dino gives his address twice.

## Review and edit

- Open [the standalone lesson](index.html) in a browser. The HTML contains the H5P player, lesson, art and audio and also works offline.
- Import [Woodland_Clinic.h5p](Woodland_Clinic.h5p) into an H5P editor to change the activity. This content-only package uses the standard Branching Scenario 1.8 libraries, including Course Presentation 1.25, Branching Question 1.0 and Audio 1.5. On an empty host, install Branching Scenario from the H5P Hub first.
- In Moodle 4.5, go to **Course → More → Content bank → Upload**, choose the package, save and open it. Use **Edit** to change a slide, branch or ending.

## Learner paths

| Decision | Result |
| --- | --- |
| Change how Bird finds the file | Examine the two paper forms and return to the first decision. |
| Remove the identity check | Explore what the check does, then return to the first decision. |
| Reuse the recorded address | Continue to the shared record. Rabbit Nurse still verifies identity. |
| Compare both days without naming a lead | End with Bird and Rabbit Nurse each expecting the other to lead. |
| Assign Bird but measure Tuesday only | End with a missing Monday baseline. |
| Assign Bird and compare both measures on both days | Hear the team plan the trial and reach **Ready to compare**. |

The two-desk opening uses the original artwork, speaker-labelled dialogue and voices. Listen buttons let the learner play each of four scene tracks. The opening unlocks the first decision after the second slide. Each ending offers a restart. This version uses consequence-based feedback without points. Time and address errors are proposed measures for the fictional trial.

## Production and verification

The source is the narrated clinic lesson on `production/clinic-ehr-storyboard-v1` at `32b9b8bc706fb0ca3e8e2645c19cf1c0e58036cc`. The builder reads the six versioned illustrations and four MP3s used in this adaptation from the existing study directories. It preserves the original images in the source tree, converts them to JPEG inside the H5P for importer compatibility, and copies the selected audio byte for byte.

To rebuild the H5P from this directory, run `python build.py` with Python 3 and Pillow (tested with 13.0.0). The tested package SHA-256 is `546e8a66ed4d30eea3c7dd72caaffc6b6dddcea83e06450b399070588770bf4c`.

To reproduce the standalone preview, install Node.js, npm, Git, curl and unzip. Run the following commands from this directory in a checkout. The temporary working directory holds all downloaded dependencies and the local content store.

```sh
work=$(mktemp -d)
npm install --prefix "$work" @lumieducation/h5p-server@11.0.10 @lumieducation/h5p-html-exporter@11.0.10
curl -fL https://api.h5p.org/v1/content-types/H5P.BranchingScenario -o "$work/branching.h5p"
unzip -q "$work/branching.h5p" -d "$work/unpacked"
git clone https://github.com/h5p/h5p-php-library.git "$work/core"
git -C "$work/core" checkout 8cafe4ddb3c586014152b672908027a61197a6fc
NODE_PATH="$work/node_modules" node export.cjs Woodland_Clinic.h5p index.html "$work"
```

The tested H5P Hub library pack was SHA-256 `b83c7656f9892e949ef9129039d6cc47d811274a03a03bc0ddd15bbf3aeffc6a` and contained Branching Scenario 1.8.14. The Hub can update the download. The stored preview includes the runtime used for review. A fresh HTML export can have a different content ID.

Verification on 11 December 2026 included importing the package into the local Lumi H5P server, saving it, exporting it, and playing it in Chromium at 1000 px and 390 px. Both retry loops, the two-slide decision gate, all three endings, restart, and play/pause for the four scene tracks passed. The phone preview stacks the illustration and text. Moodle host themes control the native package layout. [Phone review](two-desks-390.webp) · [Example ending](ending-1000.webp).

The award entry still needs the director’s review and a stable public player URL before submission. Suggested categories are Impressive Use of Multimedia and Outstanding Visual Design.
