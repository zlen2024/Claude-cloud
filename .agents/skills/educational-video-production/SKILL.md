---
name: educational-video-production
description: Assemble educational animation clips into a narrated video with optional TTS, accessible captions, consistent timing and reproducible FFmpeg commands.
---

# Educational video production

Use the storyboard to prepare a natural narration script and timed scenes in the requested language. Preserve pronunciation, units and numerical accuracy. Use a locally available voice or an authorized TTS service if narration is requested; avoid sending private slides to an external service without authorization. If voice generation is unavailable, deliver a script and clearly report the missing audio.

Render and inspect draft clips. Align narration, diagrams and subtitles, with enough time to read equations. Assemble compatible clips and audio with FFmpeg, and create an SRT file when captions are requested or useful. Normalize resolution, frame rate and audio properties before concatenation. Save all source, clip and assembly commands so the result can be edited.

Use `ffprobe` to check the delivered file's streams, duration, dimensions and frame rate. Watch representative beginning, middle and end frames, listen to narration where present, and check captions, technical terms and spoken values against the script. Report limitations honestly; do not claim audio, captions or a final video if they were not generated.
