# Woodland clearing

First walkable 3D pass of the clearing from Make Room for Everyone. Terrain, trees, and the log use real geometry. Dino uses the first frame of the existing acting atlas. The bird sprites use the woodland art sheet. The perched pair are separate cutouts from the original woodland painting.

Serve this directory as static files and open index.html. Use W/S or up/down to walk, A/D or left/right to turn, drag the scenery to look around, or use the on-screen controls. Back to entrance resets the view. Three.js r160 is bundled so serving the scene requires no package install or CDN. See THREE-LICENSE.txt.


## Make room

Select the **Make room** tag beside Dino or press E from the entrance. Dino steps aside and plays the approved “Let's make room for everyone” recording while the blue bird crosses to join the two birds on the log. Reset returns the entire scene to its starting state. The pair use separate cutouts from the woodland painting. Rebuild the sprites and copy the approved audio with `python prepare-art.py` in the recovery checkout (requires OpenCV and NumPy).

## Reusing cutouts

All sprites pass through the same alpha-edge treatment in scene.js. Use a transparent cutout, then let the renderer blend the pale rim toward nearby interior colors. Internal gaps use the same treatment. Keep the feathered contact shadow on the terrain as a separate layer. An opaque piece of background larger than the edge band still needs a transparent opening in the source mask, as with the gap between the blue bird’s feet.
