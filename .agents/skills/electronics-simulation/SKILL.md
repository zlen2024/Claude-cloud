---
name: electronics-simulation
description: Produce and validate simulation data for educational circuit, semiconductor, signal-processing and IC design animations using suitable tools such as ngspice or DEVSIM.
---

# Simulation for educational animation

Use a simulator only when it contributes to the explanation. Check availability and choose ngspice for suitable analog circuit analyses, CircuitJS for interactive demonstrations, NumPy for explicit numerical models, and DEVSIM for semiconductor device physics when available. ParaView can visualize supported datasets. Digital, mixed-signal, stochastic, probabilistic and thermodynamic examples require a suitable validated model or simulator; do not assume ngspice alone covers them.

Record circuit or model equations, topology, component values, units, model/PDK source and version, bias, analysis type, sweep/time step and solver settings. Use a real model appropriate to the question; do not invent PDK parameters or imply an ideal device is a foundry result. Retain the netlist or script and exported data alongside run commands. Respect third-party model licensing.

Check simulator exit status, convergence, units, plotted axes and a simple analytic or independent sanity check where feasible. Drive rendered plots from the actual data, distinguish simulated from measured behavior, and report failed or unavailable simulations instead of fabricating results. The cloned gmoverid reference contains ngspice examples that can be consulted when relevant.
