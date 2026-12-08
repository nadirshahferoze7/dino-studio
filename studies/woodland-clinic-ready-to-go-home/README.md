# Woodland Clinic — Ready to Go Home?

**Status** · Mission 1 is playable. Scenes 01–04 have storyboard artwork, including the 01A corridor bridge. Scene 01 also has a voiced, captioned animation.

A father is about to go home after surgery for a broken thigh bone. His daughter knows he needs physiotherapy and has two practical questions: who can book it, and how can she get him there? Dino and Rabbit use a real survey to decide what the fictional Woodland Clinic should measure. The discharge nurse tests those ideas locally.

[Read the storyboard](STORYBOARD.md) · [Watch Scene 01](scenes/scene-01/Woodland_Clinic_Scene_01.mp4) · [Open the production handoff](PRODUCTION.md)

## Play Mission 1

[Open the standalone mission HTML](Woodland_Clinic_Mission_1.html) in a browser. It runs offline as one file, with the artwork and Q43 table embedded. It starts with the daughter’s question and ends when Dino delivers the learner’s report to the nurse.

Rabbit supplies the exact next action for all 15 steps. The current target is the sole enabled control. The learner copies the relevant counts, published shares and respondent totals from Q43, moves the workbook note alongside the working table, formats percentages, calculates the change, builds a chart and adds the finding to the report. The chart uses CQC’s published weighted shares. The one percentage point change is calculated from the two published rounded percentages.

The Q43 values were extracted from the official national tables (original ODS SHA-256 `07fa86c59138a5f52fcce738bd8a66a96319ac344ae0eb677055f6404e9097e2`). The embedded artwork is a compressed preview of the existing hero and lineup assets. The illustrated mission uses text dialogue.

The 15-step flow, action lock, final figures, replay and error-free offline playback were verified in Chromium at 320×650, 390×844 and 1366×850. The mobile-width runs used touch and the desktop run used keyboard navigation.

## Survey evidence

Both figures come from the Care Quality Commission’s **2025 Adult Inpatient Survey** for England, published in August 2026. The questionnaire asks for the account from the patient’s perspective. It also records who physically completed the form, which may include someone helping the patient.

| Question | What it asks | Published finding |
| --- | --- | --- |
| Q38 | Whether family or carers received the information they needed to provide care at home | **26%** of respondents who considered the information necessary answered no. |
| Q43 | Whether the patient received enough health or social care support after leaving hospital | **24%** reported insufficient support. Check the response categories when explaining who is included in this result. |

Compare **what each question measures**. Q38 is about information for family or carers before discharge. Q43 is about the support patients received afterwards. The two percentages answer separate questions. The story uses them to frame a local pilot, where staff can measure the practical barriers directly. The national figures do not measure transport problems or Woodland Clinic’s performance.

- [CQC national findings and national tables](https://www.cqc.org.uk/publications/surveys/adult-inpatient-survey)
- [Original questionnaire, pages 5–6](https://nhssurveys.org/wp-content/surveys/02-adults-inpatients/02-survey-materials/2025/Final%20Questionnaire.pdf#page=5)

## Creative decisions

- The daughter’s two questions drive the story. Dino uses AI to locate relevant findings. Rabbit verifies the wording, respondent perspective, response categories and published figures. The nurse owns the pilot and makes the final decision.
- Rabbit’s playable tutorial supplies the evidence-checking actions. The nurse makes the pilot decision in the story.
- Follow the approved [Dino hero](../../characters/DINO-001/approved/hero.png), [turnaround](../../characters/DINO-001/approved/turnaround.png), and [character identity](../../characters/DINO-001/identity.json). Use restrained expressions that fit the dialogue.
- Dino uses approved [Voice B / DINO-voice-1.1](../../characters/DINO-001/voice.json).

## Character lineup and narration

[Open the v1 supporting-character lineup](character-lineup-v1.png)

| Character | Visual direction | Voice direction |
| --- | --- | --- |
| Dino | Use the approved hero art and turnaround linked above. | Approved DINO-voice-1.1 (Voice B). |
| Rabbit | Sandy tan rabbit with round glasses, an ochre vest and a tablet. | Clear and curious. Casting pending. |
| Discharge nurse | Badger with charcoal-and-cream markings, teal scrubs and a small badge. | Calm and practical. Casting pending. |
| Daughter | Adult cinnamon-brown doe in a plum cardigan, holding the discharge papers. | Heart (`af_heart`), used in the Scene 01 cut. |
| Father | Older deer with a lighter muzzle, small antlers and a navy cardigan, seated in a wooden chair. | No dialogue in this draft. |

**Narrator** · Bella (`af_bella` in Kokoro) is the selection for this story. Keep the delivery conversational and unhurried, with room to breathe. Use Bella for short transitions such as “One week later.” Dino and Rabbit speak the survey analysis in character. Story-specific audio takes are pending. [Kokoro voice samples](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX#voicessamples)

The lineup is a visual review candidate for the four supporting characters. It was generated using the approved Dino hero as a rendering-style reference. The original PNG is stored directly in this study. Its SHA-256 is `31d27eaa60fb5fd74732bfd52652337577889d6f847ce346e9fbc86ee4a41ad6`. Use the existing [Dino hero](../../characters/DINO-001/approved/hero.png) alongside the lineup when reviewing all five characters.

## Handoff

Review the playable mission, storyboard artwork and Scene 01 cut together. The prototype ends at the handoff to the nurse. Scene 01 is delivered as a separate MP4. Scenes 02–04 have artwork, and Scenes 05–07 are scripted. The next animation in sequence is Scene 02.
