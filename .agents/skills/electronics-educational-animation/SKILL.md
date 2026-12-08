---
name: electronics-educational-animation
description: Turn electronics, semiconductor or IC-design slides, PDFs, papers or topics into accurate, narrated educational animations with editable source. Use for PDF-to-video, circuit explainers, and simulation-driven lessons.
---

# Electronics educational animation

Coordinate a reproducible lesson from the supplied material through a rendered video. Manim, Schemdraw and Three.js are the primary visual tools; use simulation and other tools only when appropriate. Specialist instructions are sibling skills in `.agents/skills/` and are read as needed, not assumed to be installed tools.

## Workflow

1. Identify the source file, page range, learning objective, intended audience, language, duration and output format from the request. Make reasonable documented defaults when not specified. If the source is ambiguous, inspect available files and ask only what is necessary. Do not automatically process every document in the repository.
2. Inspect PDF metadata and extract text with available tools such as `pdfinfo` and `pdftotext -layout`; render and visually inspect relevant pages, especially diagrams, equations and scanned pages. Use OCR if needed and available. Preserve page numbers in `sources.md`; record unreadable material instead of inventing it.
3. Write a concise concept outline and `storyboard.md`: for each scene include objective, source filename and page, visual action, narration, equations/units, duration, data origin, and selected tools. Explain prerequisites before advanced ideas. Recreate relevant ideas as animations instead of merely showing static slides. Respect source attribution and any reuse restrictions.
4. Check technical correctness before rendering: symbol conventions, circuit topology and polarity, units, equations, transistor operating assumptions, logic timing and model applicability. Distinguish idealized illustrations, approximations and simulation results. Flag ambiguous or conflicting source claims; do not invent data or present illustrative motion as measured physics.
5. Choose specialists: `electronics-manim` for equations, waveforms and 2D animation; `circuit-visualization` for circuit drawings; `electronics-simulation` for numerical or device data; `threejs-ic-visualization` for 3D structures; `educational-video-production` for voice, subtitles and assembly. Read only the relevant `SKILL.md` files. For unsupported or missing tools, use a feasible alternative and record the limitation.
6. Create editable source, assets, simulations where used, and draft clips in `outputs/<topic>/` unless directed otherwise. Render a short representative draft; inspect frames for readability and check the relationship between narration and the visual. Correct mistakes, then render the final video if dependencies permit.
7. Deliver the video, source, storyboard, citations, narration and subtitles when requested or applicable. Describe the actual checks performed, missing dependencies, approximations and any incomplete output. Never describe a storyboard or unrendered code as a finished video.

## Tool routing

See [tool catalog](references/tool-catalog.md) for scope, limitations, and optional upstream reference repositories. These references are not prerequisites and their existence does not mean packages are installed. Follow their instructions only where relevant and consistent with the current user's request and environment.

Suggested output structure: `sources.md`, `storyboard.md`, `narration.md`, `scenes/`, `assets/`, `simulations/`, `captions.srt`, `video.mp4`, and `README.md` with reproducible commands. Include only artifacts actually produced.
