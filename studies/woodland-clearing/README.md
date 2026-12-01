# Woodland clearing

First walkable 3D pass of the clearing from Make Room for Everyone. Terrain, trees, and the log use real geometry. Dino uses the first frame of the existing acting atlas. The bird sprites use the woodland art sheet. The perched pair are separate cutouts from the original woodland painting.

Serve this directory as static files and open index.html. Use W/S or up/down to walk, A/D or left/right to turn, drag the scenery to look around, or use the on-screen controls. Back to entrance resets the view. Three.js r160 is bundled so serving the scene requires no package install or CDN. See THREE-LICENSE.txt.


## Make room

Approach Dino and select **Make room** or press E. Dino steps aside and plays the approved “Let's make room for everyone” recording while the blue bird crosses to join the two birds on the log. Reset returns the entire scene to its starting state. The pair use separate cutouts from the woodland painting. Rebuild the sprites and copy the approved audio with `python prepare-art.py` in the recovery checkout (requires OpenCV and NumPy).
