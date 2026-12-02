# TestingClinicSimulationv0.1 · Six-second acting test

Dino glances at the card, raises his hand and speaks to the nurse. The shot uses the approved Voice B WAV and its existing predicted viseme timings. One Dino drawing stays registered to the floor. The code continuously deforms small regions around the pupils, mouth and raised hand.

## Render

Use Node, npm, Chromium and FFmpeg. Install HyperFrames 0.10.4 and GSAP 3.15.1 in a tools directory. Copy GSAP's dist/gsap.min.js next to index.html. From this folder run:

```sh
hyperframes render . --fps 30 --workers 1 --no-best-effort --output Dino_Clinic_Acting_Test.mp4
```

The HTML references the sibling clinic art and audio folders from the TestingClinicSimulationv0.1 checkpoint. The cleaned Dino cutout is included. The cue file comes from timing/dino-question.json.

This is a fixed-camera performance test. Eye and hand motion use local image deformation. Mouth motion follows estimated viseme times and changes aperture on the base drawing. The nurse is a static reaction pose. The playable clinic has not been updated with this test.
