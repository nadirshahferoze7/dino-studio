# Dino studio lessons learned

## Reusable methods from the woodland clearing

1. Start from an approved story with one observable action and outcome. Keep the browser scene small. Use real geometry for the walkable space and camera-facing transparent sprites to reuse established character art.
2. Sequence the interaction from one user action. Play the approved recorded line, use existing poses for the gesture and step aside, then move the bird to a visible destination. Show the result and provide a complete reset. A posed gesture with audio is the concept baseline. Treat lip sync, gaze and convincing locomotion as separate animation work when a later scene needs them.
3. Prepare clean transparent cutouts, including interior gaps such as the space between feet. Use the shared alpha-edge pass in `scene.js` to blend pale fringe pixels with nearby interior colors. Mask larger patches in the source matte. Add feathered contact shadows on the scenery as a separate layer. Check at scene scale and in close-up, on both light and dark backgrounds.
4. Test the complete loop in a browser. Check keyboard and on-screen controls, action range, arrival at the destination, and reset/replay. Review the running scene visually and verify the deployed files.

The director accepted *Make Room for Everyone* on December 1, 2026 as a successful playable concept. Visitors can walk to Dino, choose **Make room**, hear the approved line alongside his hand gesture, and see the bird join the pair. The director accepted the sprite presentation and shadows. Dino’s playback has no convincing lip sync or eye movement, and the bird follows a bounce path. These are recorded limitations for future scenes. [Scene and reusable methods](../studies/woodland-clearing/README.md) · [Playable build](https://nadirshahferoze7.github.io/dino-studio/studies/woodland-clearing/?v=5)

## First complete story · November 30, 2026

Showing Dino step aside and the bird cross the gap gives the invitation a visible outcome. Check limb gaps against the actual scenery and inspect reverse shots for stray pieces of an offscreen character. The director accepted *Make Room for Everyone* as a complete short story using Dino’s approved voice, expressions and gestures. The storytelling goal is complete, with room for polish. Local production checkpoint `e406840` holds the export and rebuild sources. [Film, artwork, rebuild scripts and playback evidence](../studies/v0.10-kindness-short/README.md). [Next story draft](../studies/next-story/STORYBOARD.md)


Read this before starting a new shot. When a review changes how we work, add the observed defect, the correction, the director’s decision, and a link to the evidence. Keep open experiments marked as candidates until reviewed.

## Review and correct a speaking gesture

1. Watch each finished clip at normal speed with its audio. Check when the gesture lands, how the smile follows the voice, and how Dino settles during a pause.
2. Step through the exported frames from the first arm lift through the peak and return. Inspect the muzzle and chin for a second outline, the shoulder for a gap, and the fingers for doubling. Compare the peak pose with the approved greeting.
3. Play each delivered export to the end, then replay it from the beginning. Record the player, completion, any freeze, and dropped frames where available.
4. If a defect appears, record the affected time or frame, correct it, export again, and repeat the visual and playback checks on the revised file. Record the director’s approval separately.

The greeting record documents inspection of the raised-hand frames and two completed plays per export in Chromium. The sequence above is the procedure for future reviews. [Approved greeting and test evidence](../studies/v0.9.8e-greeting/README.md)

## Lessons to carry into the next shot

| What happened | Correction and decision | Evidence |
| --- | --- | --- |
| The smile acquired a second contour under the muzzle when the greeting hand was raised. | Use the complete head drawings and vary the native mouth opening with the recording. The director approved v0.9.8e as the reference for the raised-hand gesture and speaking smile. | [Approved clip](../studies/v0.9.8e-greeting/Dino_Greeting.mp4) · [Rebuild script](../studies/v0.9.8e-greeting/build.py) |
| The first wave showed the edge of the hand. A later review caught a break at the shoulder. | Turn the palm toward the viewer and inspect the arm all the way back to the torso during the lift. The connected-shoulder wave received director approval. | [Wave revision history](../CHANGELOG.md) |
| The segmented rest puppet looked disconnected and narrowed the tail root even after several revisions. | Build resting poses from whole-character drawings. Check anatomy and foot contact through transitions. The director accepted the v0.8.0 rest cycle. | [Sprite rules](SPRITE_RULES.md) · [Rest cycle](../releases/v0.8.0/README.md) |
| The earlier voice blend sounded too youthful for Dino’s guidance lines. | Voice B is locked at 30% Fenrir and 70% Michael, speed 1. Reuse the recorded line where available and the locked recipe for new dialogue. | [Voice decision](VOICE_BIBLE.md) · [Voice configuration](../characters/DINO-001/voice.json) |
| A source transfer stopped after individual files had been uploaded. | Verify the destination branch, commit tree, and file hashes before declaring a Git backup complete. The approved greeting is recoverable from its published commit. | [Storage policy](STORAGE_POLICY.md) · [Greeting checkpoint](https://github.com/nadirshahferoze7/dino-studio/commit/e129815b4ce5fc80ba4c54dc8ebcc27376d5e782) |

## v0.9.9 · Two approved uses of the speaking smile

The same restrained mouth motion worked with two different speech rhythms. In “Let’s make room for everyone,” the hand opens fully on “everyone.” In “The quick brown fox jumps over the lazy dog,” a smaller lift on “jumps” is enough. For a new line, choose the emphasis word and gesture size before rendering, then inspect how the character settles after the last word.

The director approved these two exports on November 30. Individual Chromium runs reached the end twice for each clip with zero reported dropped frames. Local study files and QA are under `studies/v0.9.9-dialogue/` at local approval commit `5d6fc5d`. [Published dialogue clips, rebuild files and playback evidence](../studies/v0.9.9-dialogue/README.md).
