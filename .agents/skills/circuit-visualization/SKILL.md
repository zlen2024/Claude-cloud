---
name: circuit-visualization
description: Create and verify editable circuit diagrams for electronics and IC-design teaching animations using Schemdraw or an appropriate alternative.
---

# Circuit visualization

Extract components, names, net connections, polarities, supplies, ground and operating conditions from the source before drawing. Check topology against the original; crossings are not automatically connected. Use Schemdraw where available and export SVG for animation plus editable source. Label MOSFET terminals and body connections when relevant, and use the source's conventions for signal and current directions.

The optional `myrlaphil/circuit-diagram-skill` reference is designed for limited DC series/parallel circuits and is not a general transistor or IC circuit solver. For unsupported circuits, write a suitable Schemdraw diagram or choose another verified method. Do not invent missing component values. Check calculations independently and mark idealizations.

Inspect the exported diagram at video resolution for correct connections, labels and readability. Preserve the source page citation and any separate netlist used for simulation.
