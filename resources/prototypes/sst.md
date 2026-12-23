---
layout: default
title: Solid-State Transformer Design Reference
permalink: /resources/prototypes/sst/
description: A design concept and reading path for a modular solid-state transformer (SST). No AIPE tool designs an SST today; the page links to the analytical article series and to the DAB workflow that does run.
---

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='workflows' %}
    <h1>Solid-State Transformer</h1>
    <p class="lead">A design concept and a reading path for a modular SST, from the converter cell to system integration and control.</p>
    <p class="small db-figure-note">No AIPE tool performs these design steps for an SST today. What exists is the analytical article series, and the DAB workflow for the isolation stage alone.</p>
  </div>
</header>

<section class="section"><div class="container"><p><a href="{% post_url 2026-09-10-three-stage-solid-state-transformer %}">Read the complete three-stage SST learning series →</a></p><p>The linked articles are analytical teaching drafts. They state their assumptions and distinguish planned models and hardware from completed validation.</p></div></section>

<section class="section">
  <div class="container">
    <h2>Why Solid-State Transformers?</h2>
    <p class="lead">
      Solid-state transformers replace bulky line-frequency transformers with compact, controllable
      power electronics, which allows bidirectional power flow, voltage regulation and the direct
      connection of renewables, storage and DC loads.
    </p>
    <div class="grid">
      <div class="card">
        <h3>Multi-stage architecture</h3>
        <p>AC-DC rectification, isolated DC-DC conversion (for example a dual active bridge) and
        DC-AC inversion. The stages have to be designed together for the mission profile of the whole SST.</p>
      </div>
      <div class="card">
        <h3>Modular cell design</h3>
        <p>Cascaded H-bridge or modular multilevel cells. Device selection, magnetics sizing and
        thermal balance have to hold across all modules.</p>
      </div>
      <div class="card">
        <h3>Medium-voltage operation</h3>
        <p>For medium-voltage designs, insulation coordination, dv/dt management and module voltage sharing require dedicated engineering and validation.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <span class="section-kicker">Concept · not implemented</span>
    <h2>Design steps an SST would need</h2>
    <p class="lead section-lead-spaced">These are the steps a complete SST design flow would have to cover. None of them is performed by an AIPE tool today.</p>
    <div class="grid">
      <div class="card">
        <h3>Topology exploration</h3>
        <p>Comparing DAB, LLC and resonant CLLC cells for the isolation stage on efficiency, power
        density and fault tolerance. AIPE has no topology screening.</p>
      </div>
      <div class="card">
        <h3>Control co-design</h3>
        <p>Cell-level soft switching and current balancing, stage-level voltage regulation and
        system-level power-flow control. AIPE has a control baseline for one DAB only.</p>
      </div>
      <div class="card">
        <h3>Validation and feedback</h3>
        <p>Test plans for each module (efficiency mapping, thermal cycling, fault injection) and the
        return of measured results into the models. AIPE holds no measurement and generates no test plan.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>What exists today</h2>
    <div class="grid grid-two">
      <div class="card">
        <h3>The SST article series</h3>
        <p>Analytical teaching articles on the three stages, the high-frequency transformer and system integration, with their assumptions stated.</p>
        <p class="small"><a href="{% post_url 2026-09-10-three-stage-solid-state-transformer %}">Three-stage SST series →</a></p>
      </div>
      <div class="card">
        <h3>The DAB workflow</h3>
        <p>An executed 10 kW dual-active-bridge workflow: analytical design, circuit simulation, magnetics, devices, cooling, field checks and geometry. It covers one isolated DC-DC converter, not an SST.</p>
        <p class="small"><a href="{{ '/resources/prototypes/dab/' | relative_url }}">DAB converter engineering workflow →</a> · <a href="{{ '/start/' | relative_url }}">Find a tool by task</a></p>
      </div>
    </div>
  </div>
</section>
