# Clinic acting rebuild — 12-second exchange

Director rejected film v1 because expressions do not follow dialogue. This study isolates listening, answering and recovery before another full render. Voice B and the nurse recording remain unchanged. Same body drawings and scene across the exchange; mouths are active only in their speaker's recorded turn. Closed-mouth listening and restrained acknowledgement replace the previous frozen open-mouth smile.

Status: candidate, not director-approved or claimed professional acting. New neutral mouth artwork is a derived expression candidate; approved identity originals remain untouched. Existing room, speech/voice assets and original secondary drawings remain source references.

Run `python3 studies/clinic-mixup/acting-v2-test/build.py` with Python, Pillow, NumPy, SciPy and FFmpeg. `performance.json` records the timings. The first attempt to compress the original smile numerically distorted the muzzle and was rejected before film rendering; it is retained in `deformation-rejected.py` and rejection evidence. Do not use that method as the accepted face.

The listening-source.png expression was edited with the built-in image tool from the existing waiting pose, then registered and rendered with Python/FFmpeg. It is a new derived artwork candidate, not pixel-identical approved master artwork. Runtime/rendering use free open-source libraries; the asset edit used the built-in image service. The mouth model is a coarse two-drawing blend, not full facial acting or precise lip sync. Gesture/brow/blink performance remains limited; do not present this as a professional finished scene.

QA: Full 12-second unmuted managed Chrome playback at rate 1 reached ended; replay restarted at 0.155s. Actual listening and settled frames and source mouth states inspected. No subjective auditory-quality or physical-device test claimed.
