# Woodland Clinic · Guided narration

Open [the standalone player](index.html) and select **Start with sound**. Each of the six illustrated scenes starts its narration on entry. Character tags point to the current speaker and captions carry the original dialogue. The closing prompt on each illustration names the matching navigation button. Learners control when to advance and which option to choose.

[Editable H5P package](Woodland_Clinic.h5p) · [Previous version and branch map](../v1/README.md)

The H5P package uses standard Branching Scenario, Video and Course Presentation libraries. It includes the clips, on-image cues, WebVTT tracks, decision paths and endings. Standalone CSS gives the navigation buttons their high-contrast styling and displays their labels on phones. In Moodle, its installed H5P theme controls button styling. If a host blocks sound, the scene’s video controls provide manual playback.

## Reproduction

Run `python build.py` in this folder with Python, Pillow, Node.js, FFmpeg with VP9 and Opus support, ffprobe and the DejaVu Sans fonts installed. The builder reads the v1 H5P graph, the six source illustrations and the original clinic narration, speaker positions and cue timings. Each narrated scene ends with two seconds of on-image guidance. Use the export procedure in the v1 README from this directory to import, save and export the updated package to standalone HTML.
