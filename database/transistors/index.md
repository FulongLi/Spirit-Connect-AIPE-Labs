---
layout: default
title: Transistor Database
permalink: /database/transistors/
description: AIPE Semiconductor Database — 163 Wolfspeed SiC device records rebuilt from the manufacturer's simulation models, with units, conditions, source and rights status, a loss evaluation layer, a read-only device page and an MCP server. No laboratory measurement yet.
---

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='data' %}
    <h1>Transistor Database</h1>
    <p class="lead">Power semiconductor device records with units, operating conditions, source and rights status. Today it holds Wolfspeed SiC model data, and no laboratory measurement yet.</p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://aipe-labs.github.io/AIPE-Semiconductor-Database/" rel="noopener">Open the device page ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database" rel="noopener">GitHub ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/CONTRIBUTING.md" rel="noopener">Contribute data ↗</a>
    </div>
    <p class="small db-figure-note">AIPE Semiconductor Database v3.4.1, released 9 December 2026. All figures on this page are from that release.</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <h2>What is in it today</h2>
    <p class="lead section-lead-spaced">
      One manufacturer, one technology, and model values only. The numbers below are the whole of it.
    </p>
    <div class="grid">
      <div class="card">
        <h3>163 device records</h3>
        <p>All Wolfspeed SiC: 119 discrete devices and 44 module models, rebuilt from the manufacturer's simulation model files. They are model values, not measurements.</p>
      </div>
      <div class="card">
        <h3>19 datasheet candidates</h3>
        <p>Unreviewed transcriptions from datasheets of Infineon, onsemi, ROHM, STMicroelectronics, Microchip and Wolfspeed. They are the only records with voltage and current ratings.</p>
      </div>
      <div class="card">
        <h3>0 laboratory measurements</h3>
        <p>Nothing measured confirms any value yet. A contribution window for measured data is open.</p>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <h3>In every record</h3>
        <ul class="db-spec-list">
          <li><b>Static conduction</b> <span>on-state drop against current and temperature</span></li>
          <li><b>Reverse conduction and recovery</b> <span>third quadrant</span></li>
          <li><b>Switching energies</b> <span>E<sub>on</sub>, E<sub>off</sub> tables</span></li>
          <li><b>Thermal impedance</b> <span>junction to case</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>In no record</h3>
        <ul class="db-spec-list">
          <li><b>Capacitances, E<sub>oss</sub></b> <span>0 of 163 devices</span></li>
          <li><b>Gate charge</b> <span>0 of 163 devices</span></li>
          <li><b>Ratings, SOA, reliability</b> <span>some ratings in the 19 candidates</span></li>
          <li><b>GaN, IGBT, silicon devices</b> <span>none</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>With every value</h3>
        <ul class="db-spec-list">
          <li><b>Unit</b> <span>SI</span></li>
          <li><b>Operating conditions</b> <span>as the source stated them</span></li>
          <li><b>Data class</b> <span>manufacturer model, datasheet transcription or measurement</span></li>
          <li><b>Source and rights status</b> <span>per record</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <h2>How to use it</h2>
    <div class="grid grid-two">
      <div class="card">
        <h3>In the browser</h3>
        <p>A read-only page shows the same records to people.</p>
        <p class="small"><a href="https://aipe-labs.github.io/AIPE-Semiconductor-Database/" rel="noopener">Device page ↗</a></p>
        <h3>Loss evaluation</h3>
        <p>From a Component Stress record, the package computes conduction and switching loss of a switch position, with any number of devices in parallel, over one operating point or a set, and screens devices with the parallel count as a search variable. Reverse recovery is not evaluated, and only parts with datasheet ratings are ranked. A quantity the records cannot support is reported as a gap, never estimated.</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/loss-evaluation.md" rel="noopener">Loss evaluation documentation ↗</a> · <a href="{{ '/start/' | relative_url }}">Find a tool by task</a></p>
      </div>
      <div class="card">
        <h3>From Python, the command line or an AI agent</h3>
        {% include registry-quickstart.html id='aipe.semiconductor-database' lang='en' %}
        <p class="small">Commands as declared in the AIPE Registry. <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/agents.md" rel="noopener">Agent setup ↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>Rights and limits</h2>
    <div class="grid">
      <div class="card">
        <h3>Model values, not measurements</h3>
        <p>Every record is flagged as manufacturer model data. No measured evidence backs any loss result the package computes.</p>
      </div>
      <div class="card">
        <h3>Wolfspeed model data</h3>
        <p>Redistributed according to the repository owner's determination of 8 December 2026. No licence is named and no permission by the manufacturer is recorded. Wolfspeed is the source and owner of the model data; AIPE is not affiliated with or endorsed by Wolfspeed.</p>
      </div>
      <div class="card">
        <h3>Other rights</h3>
        <p>Datasheet candidates: rights not established. Code: MIT. AIPE's own data layer: CC BY 4.0, to the extent AIPE holds rights in it. Rights holders can ask for correction or removal through an issue.</p>
      </div>
    </div>
    <p class="small db-figure-note">
      Details: <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/LICENSING.md" rel="noopener">licensing and data rights ↗</a> ·
      <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/limitations.md" rel="noopener">limitations ↗</a>.
    </p>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <span class="section-kicker">Planned · not stored today</span>
    <h2>Target record format</h2>
    <p class="lead section-lead-spaced">
      A part number and a few headline numbers are not enough to size a converter. The aim is to hold every device as
      <em>curves and waveforms</em> with their test conditions attached. The figures below illustrate that format;
      they are drawings, not data from the database.
    </p>

    <div class="db-figure-wide">
      {% include fig-transistor-dpt.html lang=page.lang %}
    </div>

    <div class="db-figure-grid">
      {% include fig-transistor-iv.html lang=page.lang %}
      {% include fig-transistor-cv.html lang=page.lang %}
    </div>

    <div class="db-figure-grid">
      {% include fig-transistor-esw.html lang=page.lang %}
      {% include fig-transistor-zth.html lang=page.lang %}
    </div>

    <p class="small db-figure-note">
      Background reading:
      <a href="{% post_url 2026-09-10-double-pulse-testing %}">double-pulse testing</a> ·
      <a href="{% post_url 2026-09-10-static-electrical-characterisation %}">static characterisation</a> ·
      <a href="{% post_url 2026-09-10-gate-charge-capacitance-dynamic-resistance %}">gate charge &amp; capacitance</a> ·
      <a href="{% post_url 2026-09-10-transient-thermal-impedance %}">transient thermal impedance</a>.
    </p>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>Contribute measured data</h2>
    <p class="lead">
      Universities, companies, laboratories and device manufacturers can contribute measured data under CC BY 4.0 or CC0. You do not need git: deposit the original files with a DOI and fill in the issue form. Every contribution keeps its contributor, licence and original files, and a person reviews it.
    </p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/issues/new?template=contribute-data.yml" rel="noopener">Contribute data ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/wanted-measurements.md" rel="noopener">Wanted measurements ↗</a>
      <a class="btn btn-ghost" href="{{ '/database/magnetics/' | relative_url }}">Magnetics database</a>
    </div>
  </div>
</section>
