---
name: electronics-manim
description: Create editable Manim scenes explaining electronics, circuits, IC design, equations or waveforms as part of an educational video.
---

# Manim for electronics

Read the coordinating `electronics-educational-animation` skill when building a full video. Check `manim --version`, Python, FFmpeg and a LaTeX installation when equations need MathTex. Inspect the installed Manim API and any optional extension before use; Manimtronics and Manim Circuit are optional, not assumed present.

Build short, focused scenes with labelled quantities, consistent units and legible contrast. Reveal equations step by step and explain their assumptions. Draw signals from equations or simulation data with clearly labelled axes, scales and timing. Use SVG schematics from the circuit skill or native Manim objects; keep electrical connectivity intact. Label stylized current flow or field effects as conceptual where needed.

Save source and exact render commands with the project. Render a low-quality draft, inspect representative frames and timing, then render the final quality requested. If Manim or LaTeX is unavailable, report the limitation and produce editable source or a suitable fallback rather than claiming a completed render.
