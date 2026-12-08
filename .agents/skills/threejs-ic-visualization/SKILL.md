---
name: threejs-ic-visualization
description: Build editable Three.js 3D animations of semiconductor structures, transistor cross-sections, IC layers and chip architecture for educational videos.
---

# Three.js for IC visualization

Use Three.js for 3D scenes when depth clarifies a concept. Check Node.js, npm, browser/WebGL, a deterministic frame capture method and FFmpeg before promising a render. Document dependencies and exact commands in the video project; do not assume they are installed.

Use a scene with named geometry, materials, labels, camera and lighting. Make layer order, terminals, relevant dimensions and cutaways traceable to the source. Mark geometry as schematic or not to scale unless dimensions are supported. Animate fields, carrier motion or manufacturing steps as conceptual illustrations unless driven by validated data; explain simplifications.

For repeatable video, expose a function that renders a specified time `t`, derive all animation state from `t`, and capture frames at `t = frame / fps` with a browser such as Playwright. Encode the numbered frames with FFmpeg at matching frame rate. Inspect first, middle and final frames for readable labels, clipping and occlusion. Preserve scene source, assets and reproduction commands. The optional Hmzbo Three.js skill includes a capture workflow; verify its prerequisites before use.
