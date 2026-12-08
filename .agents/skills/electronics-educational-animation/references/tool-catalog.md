# Tools and references

Select by purpose and check availability first; none is automatically installed by this skill.

| Purpose | Tools and intended use |
| --- | --- |
| 2D mathematics and electronics animation | Manim; Manimtronics and Manim Circuit are optional community extensions, subject to compatibility checks. Motion Canvas is an alternative TypeScript animation engine. |
| Circuit drawings | Schemdraw for editable Python schematics; HighSNR Circuit Builder may be used if available and its export supports the circuit. Verify transistor diagrams manually. |
| Circuit simulation | ngspice for analog/mixed-signal models and plots; Falstad/CircuitJS for interactive demonstrations. Export data when the chosen tool supports it. |
| Semiconductor and IC visualization | DEVSIM for device-physics simulation; ParaView for simulation datasets; Three.js for 3D illustrations and animation. 3D shapes are explanatory unless based on specified geometry and data. |
| Supporting computation and video | NumPy for numerical data; FFmpeg for encoding and assembly; TTS and subtitles when requested or appropriate. |

Blender and BlenderGDS were considered but are not the default 3D workflow. If a GDSII layout is required, use a suitable verified parser or conversion workflow; Three.js alone does not read GDSII.

## Additional tool sources

- [Manimtronics](https://github.com/mfranzon/manimtronics) is a Manim plugin for circuit diagrams and animations.
- [manim-circuit](https://github.com/Mr-FuzzyPenguin/manim-circuit) is a separate circuit plugin; [manim-eng](https://github.com/overegneered/manim-eng) is another option for Manim Community circuit drawings. Check compatibility before choosing one.
- [HighSNR Circuit Builder](https://github.com/DrBorisKuznetsov/HighSNR-Circuit-Builder) is a browser-based visual circuit editor that exports Manim code. Its README says generated code depends on `circuit_lib.py`; preserve that dependency when using its output.
- [CircuitJS](https://github.com/pfalstad/circuitjs1) runs circuit simulations in a browser. [DEVSIM](https://github.com/devsim/devsim) is a semiconductor device simulator. These solve different problems and neither is required for every lesson.
- [BlenderGDS](https://github.com/aesc-silicon/BlenderGDS) imports GDSII into Blender using layer-stack and PDK information. It is a possible reference for actual layout visualization, but does not integrate directly into the default Three.js workflow.

Repository descriptions and READMEs were inspected; the above packages and integrations have not been tested by this project. Check each project's documentation, licensing, dependencies and suitability before use.

## Optional upstream repositories

The six suggested repositories were cloned alongside this project in `/workspace/animation-skill-references/` for reference in the current environment. They are independent Git repositories, not dependencies of this project; the absolute workspace location may differ elsewhere. Read their license and relevant instructions before reuse. No upstream code has been copied into these local skills.

| Reference | URL | Useful scope |
| --- | --- | --- |
| manim-skill | https://github.com/vumichien/manim-skill | Manim storyboard and rendering workflow |
| animation-skills | https://github.com/Hmzbo/animation-skills | Manim, Three.js, Motion Canvas and video workflows |
| circuit-diagram-skill | https://github.com/myrlaphil/circuit-diagram-skill | Schemdraw workflow for basic DC circuits, not general IC schematic coverage |
| gmoverid-skill | https://github.com/Arcadia-1/gmoverid-skill | ngspice, transistor characterization and PDK examples |
| blender-animation-skill | https://github.com/aminghaseminia/blender-animation-skill | Reference for broader production methods; Blender is not the default |
| simulation-explainer-video | https://github.com/LiangGou/simulation-explainer-video | Simulation-driven story and rendering patterns |


### Commits from the original reference checkouts

| Repository | Commit |
| --- | --- |
| vumichien/manim-skill | 70ccd68cf4dea135973f899b25fb408ddf5946c5 |
| Hmzbo/animation-skills | 42dd41ec0b700999d2d013f19affa3c72333f265 |
| myrlaphil/circuit-diagram-skill | c8cfab9d349170d2c6e8756000a0de58beb84017 |
| Arcadia-1/gmoverid-skill | 30ab431485ed9045d9df8a12bda545e163b6b1d8 |
| aminghaseminia/blender-animation-skill | a49faba42745e4ea89f1496f8156f4b82c266f32 |
| LiangGou/simulation-explainer-video | c7ce04b3bc1fbd527b5f091cb592bf136a30d190 |
