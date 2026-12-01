# Woodland clearing

Approved playable 3D concept of the clearing from Make Room for Everyone. Terrain, trees, and the log use real geometry. Dino uses the first frame of the existing acting atlas. The bird sprites use the woodland art sheet. The perched pair are separate cutouts from the original woodland painting.

Serve this directory as static files and open index.html. Use W/S or up/down to walk, A/D or left/right to turn, drag the scenery to look around, or use the on-screen controls. Back to entrance resets the view. Three.js r160 is bundled so serving the scene requires no package install or CDN. See THREE-LICENSE.txt.


## Make room

Select the **Make room** tag beside Dino or press E from the entrance. Dino steps aside and plays the approved “Let's make room for everyone” recording while the blue bird crosses to join the two birds on the log. Reset returns the entire scene to its starting state. The pair use separate cutouts from the woodland painting. Rebuild the sprites and copy the approved audio with `python prepare-art.py` in the recovery checkout (requires OpenCV and NumPy).

## Reusing cutouts

All sprites pass through the same alpha-edge treatment in scene.js. Use a transparent cutout, then let the renderer blend the pale rim toward nearby interior colors. Internal gaps use the same treatment. Keep the feathered contact shadow on the terrain as a separate layer. An opaque piece of background larger than the edge band still needs a transparent opening in the source mask, as with the gap between the blue bird’s feet.

## Concept approval · December 1, 2026

The director accepted *Make Room for Everyone* on December 1, 2026 as a successful playable concept. Visitors can walk to Dino, choose **Make room**, hear the approved line alongside his hand gesture, and see the bird join the pair. The director accepted the sprite presentation and shadows. Dino’s playback has no convincing lip sync or eye movement, and the bird follows a bounce path. These are recorded limitations for future scenes.

## Reusable methods from the woodland clearing

1. Start from an approved story with one observable action and outcome. Keep the browser scene small. Use real geometry for the walkable space and camera-facing transparent sprites to reuse established character art.
2. Sequence the interaction from one user action. Play the approved recorded line, use existing poses for the gesture and step aside, then move the bird to a visible destination. Show the result and provide a complete reset. A posed gesture with audio is the concept baseline. Treat lip sync, gaze and convincing locomotion as separate animation work when a later scene needs them.
3. Prepare clean transparent cutouts, including interior gaps such as the space between feet. Use the shared alpha-edge pass in `scene.js` to blend pale fringe pixels with nearby interior colors. Mask larger patches in the source matte. Add feathered contact shadows on the scenery as a separate layer. Check at scene scale and in close-up, on both light and dark backgrounds.
4. Test the complete loop in a browser. Check keyboard and on-screen controls, action range, arrival at the destination, and reset/replay. Review the running scene visually and verify the deployed files.

