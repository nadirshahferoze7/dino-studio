# Direction, story and learning design

## Contents

1. Learning intention and emotional stance
2. Exact scene score
3. Acting grammar
4. Visual continuity and composition
5. Storyboard approval and adaptation

## 1. Learning intention and emotional stance

The viewer sees Dino notice a discrepancy, ask a respectful question, and participate in checking the corrected details. The intended observable behavior is **compare the displayed identity details and ask the staff member to check when they differ**. The scene models that behavior; it does not establish clinical competency, measure learning transfer, or present a complete institutional identity-checking policy.

The story makes asking socially safe. Dino is observant rather than accusatory; the nurse thanks him and checks rather than becoming defensive; the fox's similar name explains the mix-up without shaming anyone. Concern needs evidence. Relief needs confirmation. The viewer should be able to follow that cause and effect even with sound muted.

The quiet comparison is part of the learning task. Allow the viewer to inspect both the full name and birth date before the answer is spoken. Do not fill that time with unnecessary dialogue, gesturing or a moving camera. The corrected match is a second distinct beat: the viewer sees the resolution rather than merely hearing that it happened.

Use the intended learning sequence **notice → compare → ask → acknowledge → recheck → confirm → relief** as a direction check. The exact accepted film remains the source when a general rule and a saved drawing differ. Do not silently improve the script while repairing a visual defect.

## 2. Exact scene score

Times are seconds on the 55-second absolute scene timeline. Spoken windows include the original clip's scheduled extent; captions start at their saved phrase timings, which can be later than the clip's leading silence. All dialogue wording is already recorded.

| Interval | Image / speech | Dino's thought and action | Listener / nurse / fox |
| --- | --- | --- | --- |
| 0–3 | Establish room; title fades | Calm waiting and attention | Nurse screen-right; fox seated far left |
| 3.15–5.325 | Dino: “I'm here for my checkup.” | Simple intention; one modest open-hand emphasis; settle after the point | Nurse watches and listens |
| 6.2–9.775 | Nurse: “Hello, Dino. Can you tell me your name and birthday?” | Accepted closed-mouth listening face; slight connected lean | Warm question; restrained open palm |
| 10.7–15.075 | Dino: “My name is Dino Alder. My birthday is June twelfth.” | Brief recall glance, returns attention; raised left wrist supports the birthday detail | Nurse follows the meaning and acknowledges after the answer |
| 15.85–18.2 | Nurse: “Thanks. Let me check your card.” | Eyes follow the card; begins reading | Present card between them, then wait |
| 19–27 | Silent comparison, drawing 05 | Compare wrong card and wristband; small eye changes, closed mouth | Hold information steady; no early reassurance |
| 27.2–31.925 | Dino: “Wait. That card says June twenty-first. Mine says June twelfth.” | Mild questioning concern; indicate discrepancy respectfully | Nurse stops and gives him attention |
| 32.55–34.4, within next line | Nurse: “Thanks for speaking up.” | Remains attentive | Dedicated acknowledgement close-up; compassion before downward checking |
| 34.4–37.975, continuation | Nurse: “This card belongs to another patient. Let me get yours.” | Watches the check; not yet fully relieved | Cut to verifying/retrieving intention; correction occurs across authored shots |
| 38.4–42.3 | Silent corrected match, drawing 08 | Check matching full name/date; one small acknowledgement | Hold corrected card steady |
| 42.55–44.625 | Dino: “I'm glad I asked.” | Shoulders ease; restrained relieved smile | Warm quiet response; retain corrected card |
| 45.25–48.875 | Fox: “Hi. I'm Dino Ash. I'm waiting for my checkup too.” | Attention turns toward seated fox | Fox introduces himself with a small gesture; same chair and outfit |
| 49.2–55 | Calm silent ending | Mouth settled; comfortable attention | End message appears from 49.5 s; no new plot event |

The final message is “A little question helped.” followed by “Dino noticed. He asked. They checked.” This reinforces the demonstrated behavior without another spoken lecture.

The exact source is studies/clinic-mixup/film-v1/scene-list.json. Its version/size/status fields are historical v1 metadata. Film-v3/build.py overrides output to 1600×900 and supplies the actual v3 shot boundaries, including arrival cut at 6.05 s and acknowledgement close-up from 32.3–34.4 s. Do not copy the old metadata as the latest output specification.

### Readable props

| Prop | Required visible information | Continuity |
| --- | --- | --- |
| Dino's left wristband | Dino Alder / 12 June 2016 | Wrist nearest nurse; same anatomical side throughout |
| Wrong card | Dino Ash / 21 June 2016 | Purple header; wrong identity remains wrong until recheck |
| Corrected card | Dino Alder / 12 June 2016 | Teal styling; remains with nurse after correction through ending |

Dates must remain legible as text, not vaguely date-like marks. Names and dates both carry the contrast. Replacing them with a color-only cue loses the essential comparison. These are fictional scene details, not real patient data.

## 3. Acting grammar

### Direct the thought behind each line

Before animating a beat, write five short entries: what the speaker wants; what they just learned; what the listener is doing; the visible trigger for an expression; where both settle. This prevents unrelated smiling or generalized idle motion.

| Turn phase | Eyes and face | Connected body and hands |
| --- | --- | --- |
| Attend | Relaxed attention toward partner | Quiet stance, modest lean, resting hands |
| Understand | Small acknowledgement only after meaning is clear | One motivated nod where useful |
| Prepare | Brief glance away for recall, then return | Small breath or preparation; no mechanical windup |
| Speak | Mainly attend to partner, small restrained mouth | One phrase emphasis, carried by shoulder/arm/torso |
| Listen | Follow the speaker's meaning, not just their mouth | Quiet posture; acknowledgement after their point |
| Finish | Mouth closes; attention continues briefly | Gesture recovers, allow a conversational pause |

This table is the reusable direction. The accepted implementation uses saved pose expressions and bounded gaze/body controls; it does not contain a general facial system that synthesizes every brow or emotion described here.

### Timing and intensity

Use eyes before a head turn or reach where the source supports that action. Make preparation visible before a response without adding long pauses to every turn. The accepted recall pulse is around 12.2–13.25 s; preparation breaths are authored separately. These are purposeful cue windows, not universal biological timings.

Avoid regular sinusoidal bobbing. Use sparse, nonperiodic weight changes and asynchronous breath pulses. Scale motion to framing: what is readable in a wide shot can be distracting in a label close-up. Stillness is an authored state; keep it when the viewer needs to read.

A listener is active without competing for attention. The nurse acknowledges understanding before checking down; Dino does not appear relieved until the corrected card is visible. Dino's gentle, observant manner permits an occasional clear gesture. Do not distribute the same blink, nod or gesture loop across all characters.

### Body ownership

Motion must look like it belongs to the character. Carry head and arms with torso movement; preserve the scarf, satchel and wristband as part of the drawing. Keep soles planted. When a hand rests on the hip or holds a card, preserve that contact. A separate hand sprite translating over a still arm is not a valid gesture.

Major gesture and prop changes are authored poses connected by cuts in this limited-animation method. Do not promise continuous card retrieval or free finger articulation. For a future continuous reach, create suitable whole-character key poses or demonstrate a coherent rig before extending the film.

## 4. Visual continuity and composition

Dino is screen-left, nurse screen-right, fox seated far left. Keep the conversational axis stable so eyelines remain understandable. Turning toward the fox at the end is motivated by his line. Do not mirror a pose to solve staging: Dino's right-hip bag and left wristband are asymmetric continuity anchors.

Dino is smooth green with cream muzzle/belly, large amber eyes, red scarf and brown satchel. No hair, scales, spikes or crests. The nurse is the same cream rabbit in teal scrubs. Fox wears navy cardigan and brown trousers and stays seated in the same chair.

Use the clean room as a stable plate. Small body movement happens within it. Moving the entire source painting can feel like camera drift while leaving the actor rigid. Keep subtle ground shadows and contact cues. If source artwork contains floor/background residue inside a matte, inspect the actual composite before assuming a technically connected alpha is clean.

The accepted comparison and match use wider native framing to preserve label readability. The nurse acknowledgement uses an intentional close-up, not a continuous zoom. Caption panels sit low, with speaker labels, and must not cover the reading task. Check hands and props after camera crops and captions, not just in isolated layers.

## 5. Storyboard approval and adaptation

The director added a required midstep: a picture for each dialogue. The accepted storyboard has eight spoken-line cards plus the quiet mismatch and corrected match. Each has exact text, speaker action, listener action, timing, prop continuity and a saved PNG. Frame 07 shows the checking moment of a multi-part line; the film adds an earlier acknowledgement close-up to preserve emotional order.

The approval sequence is: script/learning intention → exact dialogue and timings → numbered storyboard including silent beats → short face/mouth/listening exchange → connected body test → full scene → final correction review. Existing accepted gates do not need repeated approval when simply recovering the same bytes.

For a new scene, show a compact concrete artifact at the next genuine creative gate. Avoid delivering a full film from unreviewed staging. Retain approved source bytes and prompt/reference provenance; generated variations remain candidates until accepted. Never let a generated study sheet supersede the canonical references.

### Reuse as a narrated interactive comic

The future format discussed with the director is a **narrated interactive comic**: one illustrated panel per beat, a short top-left summary, recorded voice and a Next control. Reuse the scene's dialogue keys, image IDs, speaker/listener notes and silent comparison beats. Film production has not implemented that interface.

For that future adaptation, keep narration/subtitles available, preserve a visible pause/Next control, and do not auto-advance a reading task before the learner is ready. A branching lesson can use the saved question “Which details do not match?” and the choices in scene-list.json. Any scoring, SCORM/xAPI tracking, keyboard/screen-reader testing or learning outcome measurement would be new implementation and verification, not an existing capability of this MP4.
