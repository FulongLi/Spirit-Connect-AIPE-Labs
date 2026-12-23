---
layout: default
title: DAB Converter Engineering Workflow
permalink: /resources/prototypes/dab/
description: Simulation-driven 10 kW dual-active-bridge engineering workflow executed with AIPE-Workflows — analytical design, ngspice switching simulation, control baseline, waveform-informed magnetics, device screening, cooling design, Gmsh/Elmer FEM checks, FreeCAD geometry and a reproducible review package. The PCB boards are generated but none is clean; nothing is measured or built.
---
{%- assign wf = site.data.registry_start.start | where: "capability", "aipe.workflows" | first -%}
{%- assign pcb = site.data.registry_start.start | where: "capability", "aipe.pcb-agent" | first -%}
{%- assign wf_repo = "https://github.com/AIPE-Labs/AIPE-Workflows/blob/" | append: wf.release -%}

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='workflows' %}
    <h1>DAB Converter Engineering Workflow</h1>
    <p class="lead">A 10 kW, 800 V to 400 V, 100 kHz dual-active-bridge designed through the AIPE workflow engine: requirements → analytical single-phase-shift design → executed ngspice switching simulation → waveform-driven magnetics, device and thermal design → Gmsh/Elmer field checks and FreeCAD geometry → Core Engineering State with evidence → review package. Eighteen tasks in one checkpointed graph, each computed by a specialist AIPE repository at a tagged release. A normal run executes fifteen; the three routed boards are long-running builds. Maturity: <strong>prototype</strong> (analytical, software, circuit-simulation and field-simulation gates pass; the CAD/PCB gate is partial in a normal run and reads fail when the routed boards are built, because no board is clean; measurement and hardware qualification not claimed).</p>
    <p class="small db-figure-note">This page follows AIPE-Workflows {{ wf.release }} and AIPE-PCB-Agent {{ pcb.release }}. Every figure is a model result: an analytical formula, manufacturer data or an executed simulation. None is a measurement.</p>
  </div>
</header>

<section class="section"><div class="container">
  <h2>Two records of the same workflow</h2>
  <div class="grid grid-two">
    <div class="card"><h3>Linux reference, from tagged releases</h3><p>Produced in continuous integration on 15 December 2026 on a GitHub Ubuntu 24.04 runner, with every capability installed from its release tag (ngspice 42, Gmsh 4.15.2, Elmer FEM 26.2, FreeCAD 1.1.3, KiCad 10.0.9). Fifteen of the eighteen tasks have a result. Continuous integration repeats the run on every push and fails if any output value differs from the reference by more than 1e-6.</p></div>
    <div class="card"><h3>Windows record of 21 October 2026</h3><p>Recorded on one Windows 11 workstation with ngspice 47 and development checkouts without tags: all fourteen tasks of the task graph of that date. It is kept as recorded. Thirteen of its tasks are re-executed on Linux; its fourteenth, a check of boards generated beforehand, no longer exists.</p></div>
  </div>
  <p class="small db-figure-note"><a href="{{ wf_repo }}/docs/reproducibility.md" rel="noopener">How to repeat the run, and how the two records compare ↗</a></p>
</div></section>

<section class="section section-alt"><div class="container">
  <h2>What runs today</h2>
  <div class="grid">
    <div class="card"><h3>Analytical design and control</h3><p>Lossless single-phase-shift model in AIPE-Electrical-Design: a 22.5° phase shift transfers 10 kW with 35 µH and a 2:1 turns ratio, at 13.68 A RMS and 14.29 A peak series current. The control baseline has a current loop crossing over at 2 kHz with 93.65° phase margin and a voltage loop at 300 Hz with 60.00°. Its plant law is checked against short ngspice runs: the largest relative error is 0.05 % in the Linux reference, against a limit of 3 %.</p></div>
    <div class="card"><h3>Executed switching simulation</h3><p>ngspice runs the generated Level 1 (ideal) model: 9 996.99 W output and 13.678 A RMS series current, with a time-step check. The Level 2 behavioural model gives 9 694.4 W input, 9 608.0 W output and a total loss of 131.2 W. Its waveforms feed every downstream stage.</p></div>
    <div class="card"><h3>Magnetics, devices and cooling from the waveforms</h3><p>AIPE-Magnetics-Design, with catalogue data from AIPE-Magnetics-Database, selects an E 70/33/32 core with 20:10 turns from the executed currents: 35.05 W loss (19.14 W core, 15.91 W copper) and a 63.1 K hot-spot rise. AIPE-Semiconductor-Database selects C4MS047120K for the primary bridge and C3M0025065K for the secondary, at 9.04 W and 17.45 W per switch from manufacturer model data, 105.98 W for the eight devices. AIPE-Thermal-Design compares cooling options; the best, a liquid cold plate, gives a 63.0 °C junction temperature.</p></div>
    <div class="card"><h3>Field checks and geometry</h3><p>AIPE-Field-Simulation runs Gmsh and Elmer on the transformer window and on the selected heat sink. AIPE-CAD-Agent builds the transformer and the heat sink in FreeCAD from the same Engineering State. These four tasks are part of the Linux reference and of every CI run.</p></div>
    <div class="card"><h3>PCB: generated, not clean</h3><p>A normal run makes two partial builds with AIPE-PCB-Agent and KiCad: the devices the run selected are placed on the primary and secondary boards and ERC finds no error and no warning. Nothing is routed and no DRC is run, so these are not boards. The three routed boards are separate long-running tasks; see the table below.</p></div>
    <div class="card"><h3>Evidence and review package</h3><p>Every task returns an execution envelope with tool versions, artifact hashes and numerical checks, and results enter the AIPE-Core Engineering State as evidence: thirteen state versions and fourteen evidence records in the Linux reference. The run status is <code>completed_with_blocked</code>, because the three routed boards are not started. <code>aipe-workflows report</code> writes JSON, Markdown and HTML review packages; <code>iterate</code> and <code>reconcile</code> record feedback loops between modules.</p></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <h2>Install and run</h2>
  <p>The engine installs from its release tag, without a clone, a specialist package or a solver:</p>
  {% include registry-quickstart.html id='aipe.workflows' lang='en' %}
  <p>Running the DAB workflow needs the specialist packages at their release tags, and ngspice; the FEM, CAD and PCB tasks also need Gmsh, Elmer, FreeCAD and KiCad 10. Where a package or tool is missing, the engine records the task as blocked, with the reason, and its gate does not pass. Nothing is fabricated in its place.</p>
<pre><code>aipe-workflows plan   examples/dab-10kw/specification.yaml --checkouts ../releases   # what would run, what is blocked and why
aipe-workflows run    examples/dab-10kw/specification.yaml --checkouts ../releases --run-dir runs/dab
aipe-workflows status runs/dab        # executed / not_executed / failed, as JSON
aipe-workflows verify runs/dab &amp;&amp; aipe-workflows report runs/dab
aipe-workflows compare examples/dab-10kw/results-linux runs/dab</code></pre>
  <p class="small">The complete, tested command sequence from an empty directory is in <a href="{{ wf_repo }}/docs/reproducibility.md" rel="noopener">docs/reproducibility.md ↗</a>; installing the tagged capabilities is described in <a href="{{ wf_repo }}/docs/usage.md" rel="noopener">docs/usage.md ↗</a>. Other capabilities: <a href="{{ '/start/' | relative_url }}">Find a tool by task</a>.</p>
</div></section>

<section class="section section-alt"><div class="container">
  <h2>Example results</h2>
  <p>Headline quantities of the two records, as the reproducibility report of AIPE-Workflows {{ wf.release }} states them. The design decisions are identical in both: the same core and turns, the same two devices, and the liquid cold plate as the best cooling option.</p>
  <table>
    <thead><tr><th>Quantity</th><th>Linux reference, ngspice 42</th><th>Windows record, ngspice 47</th></tr></thead>
    <tbody>
      <tr><td>Analytical SPS: power, phase shift, RMS and peak current</td><td>10 000 W, 22.5°, 13.6775 A, 14.2857 A</td><td>same</td></tr>
      <tr><td>Level 1: output power</td><td>9 996.988 W</td><td>9 996.813 W</td></tr>
      <tr><td>Level 1: series current RMS</td><td>13.677976 A</td><td>13.677914 A</td></tr>
      <tr><td>Level 2: input / output power</td><td>9 694.384 W / 9 607.951 W</td><td>9 694.202 W / 9 607.835 W</td></tr>
      <tr><td>Level 2: total loss</td><td>131.226 W</td><td>131.658 W</td></tr>
      <tr><td>Control loop crossovers and phase margins</td><td>2 000 Hz / 93.65°, 300 Hz / 60.00°</td><td>same</td></tr>
      <tr><td>Transformer core / copper / total loss</td><td>19.1377 / 15.9079 / 35.0456 W</td><td>19.1377 / 15.9079 / 35.0457 W</td></tr>
      <tr><td>Device loss per switch, primary / secondary</td><td>9.0446 / 17.4493 W</td><td>9.0419 / 17.4462 W</td></tr>
      <tr><td>Semiconductor loss, eight devices</td><td>105.975 W</td><td>105.952 W</td></tr>
      <tr><td>Junction temperature, best cooling option</td><td>63.043 °C</td><td>63.040 °C</td></tr>
    </tbody>
  </table>
  <p>Of 2 875 output values present in both records, 1 998 are identical, 819 differ by less than 1e-3 and 58 differ by more. The 58 are residuals and sampled extremes of the ngspice runs and values derived from them; the report explains each group.</p>
  <p><strong>Figures that only the Windows record states.</strong> ZVS turn-on of all eight switches; peak device voltages of about 810 V and 412 V; a worst-case control phase margin of 55.4°; a transformer leakage inductance of 1.55 µH against 1.48 µH from the window FEM; a heat-sink hotspot of 59.6 °C and 0.562 K/W from FEM against 0.518 K/W from the correlation; forced-air and natural cooling at 64.3 °C and 79.2 °C; a CAD heat-sink mass of 0.275 kg. This page last checked them against AIPE-Workflows v0.3.0 on 12 December 2026. Release {{ wf.release }} re-executes these tasks in CI and compares them with the Linux reference, but its reproducibility report does not restate these figures.</p>
  <p>Device parameters are manufacturer-specified datasheet or model values or labelled assumptions, not measurements; thermal and FEM film coefficients are correlation inputs, not CFD results; clearance requirements in the CAD checks are illustrative caller inputs.</p>
</div></section>

<section class="section"><div class="container">
  <h2>The routed boards: no board is clean</h2>
  <p>The three KiCad boards (primary power, secondary power, control) are generated by <a href="https://github.com/AIPE-Labs/AIPE-PCB-Agent">AIPE-PCB-Agent</a> {{ pcb.release }} for the devices the run selected. Each build takes 40 to 100 minutes and starts only with <code>run --with-long</code>; a weekly CI workflow builds them. The result of the CI build of 15 December 2026 with KiCad 10.0.9:</p>
  <table>
    <thead><tr><th>Board</th><th>Outcome</th><th>Open connections</th><th>ERC errors / warnings</th><th>DRC errors / warnings</th><th>Router stopped by</th></tr></thead>
    <tbody>
      <tr><td>primary-power (C4MS047120K)</td><td><code>generated_not_clean</code></td><td>26 of 757</td><td>0 / 0</td><td>0 / 18</td><td>completed</td></tr>
      <tr><td>secondary-power (C3M0025065K)</td><td><code>generated_not_clean</code></td><td>23 of 772</td><td>0 / 0</td><td>0 / 18</td><td>completed</td></tr>
      <tr><td>control</td><td><code>generated_not_clean</code></td><td>52 of 553</td><td>0 / 0</td><td>0 / 39</td><td>wall-time limit</td></tr>
    </tbody>
  </table>
  <p>Each task is therefore recorded as failed, and the <code>cad_pcb</code> gate reads <strong>fail</strong> for a run that includes them: ran, not passed. In a normal run, which does not start them, the gate reads <strong>partial</strong>. The control board's router was stopped by its time limit, so its count depends on the speed of the machine; AIPE-PCB-Agent has seen 24 to 61. The DRC warnings are dangling tracks. The boards follow the run only in their bridge MOSFETs; track widths, gate drive, spacing classes, heat sink and magnetics come from AIPE-PCB-Agent's own requirement files.</p>
  <p>These are CAD statements about generated files under the recorded rule set, not a statement that a board is correct, complete or manufacturable. Nothing was fabricated, energised or measured.</p>
  <p class="small">The Windows record of October 2026 checked boards that had been generated beforehand and reported 82 / 81 / 499 unconnected items and 22 / 2 / 0 DRC errors. That task was removed in AIPE-Workflows 0.5.0; those figures describe earlier boards, not the ones above.</p>
</div></section>

<section class="section section-alt"><div class="container">
  <h2>Not claimed</h2>
  <p>No CFD, no manufacturer SPICE model run (Level 3), no laboratory measurement and no hardware qualification. The three gates that need a person or a laboratory read <code>not_run</code>, and the engine never asserts them. The earlier analytical teaching series remains available: <a href="{% post_url 2026-09-10-dab-converter-from-principles-to-control %}">DAB circuit, modelling and control tutorial →</a></p>
</div></section>
