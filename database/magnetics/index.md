---
layout: default
title: Magnetic Database
permalink: /database/magnetics/
description: AIPE Magnetics Database v0.5.0 — open, provenance-tracked soft-magnetic material properties, core dimensions and measured core-loss, permeability and B-H tables in SI units, with an online explorer, a Hugging Face dataset and a read-only MCP server.
---

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='data' %}
    <h1>Magnetic Database</h1>
    <p class="lead">Open soft-magnetic data for power electronics: material properties, core dimensions and measured loss, permeability and B-H tables. Every value keeps its source, licence and data class, in SI units.</p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://aipe-labs.github.io/AIPE-Magnetics-Database/" rel="noopener">Open the data explorer ↗</a>
      <a class="btn btn-ghost" href="https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset" rel="noopener">Hugging Face dataset ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database" rel="noopener">GitHub ↗</a>
    </div>
    <p class="small db-figure-note">AIPE Magnetics Database v0.5.0, released 9 December 2026. Status: prototype. All figures on this page are from that release.</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <h2>What is in the release</h2>
    <p class="lead section-lead-spaced">
      Records are collected from 11 open sources (39 were investigated), among them Princeton MagNet, Paderborn LEA,
      OpenMagnetics MAS and HEFMAG, then converted to SI units and deduplicated across sources.
    </p>
    <div class="grid">
      <div class="card">
        <h3>1,164 materials</h3>
        <p>Ferrites, powder cores, amorphous and nanocrystalline grades, each consolidated from the sources that report it.</p>
      </div>
      <div class="card">
        <h3>21,237 cores</h3>
        <p>2,294 core shapes and 18,943 manufacturer parts, with their dimensions, material and gapping.</p>
      </div>
      <div class="card">
        <h3>1,764 measurement tables</h3>
        <p>867,331 retrievable rows of core loss, complex permeability, permittivity and B-H data; 621,066 of them are independent experimental measurements.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <h2>Where to use it</h2>
    <div class="grid grid-two">
      <div class="card">
        <h3>In the browser</h3>
        <p>Search materials, plot loss, permeability and B-H tables, browse core shapes and parts, and see the source of every value.</p>
        <p class="small"><a href="https://aipe-labs.github.io/AIPE-Magnetics-Database/" rel="noopener">Data explorer ↗</a></p>
      </div>
      <div class="card">
        <h3>As a dataset</h3>
        <p>The original files, the normalised records and Parquet tables are on Hugging Face and load with the <code>datasets</code> library. The Hugging Face release of 27 November 2026 holds the data of v0.4; the detail v0.5.0 added to core shape records is not in it yet.</p>
        <p class="small"><a href="https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset" rel="noopener">AIPE-Labs/AIPE-Magnetics-Dataset ↗</a></p>
      </div>
      <div class="card">
        <h3>From Python or the command line</h3>
        <p>A read-only Python API and CLI. The package bundles the committed data, so queries work offline after installation.</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database#python--cli-quick-start" rel="noopener">Quick start on GitHub ↗</a></p>
      </div>
      <div class="card">
        <h3>With an AI agent</h3>
        <p>A local, read-only MCP server with plugins for Claude Code and Codex. Its tools return records with units and provenance and never write files.</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database#use-with-ai-agents" rel="noopener">Agent setup on GitHub ↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>What a record contains</h2>
    <p class="lead section-lead-spaced">
      Three kinds of record, kept apart: materials, cores and measurement tables. Experimental measurements,
      manufacturer datasheet curves and fitted parameters are never mixed.
    </p>
    <div class="grid">
      <div class="card">
        <h3>Material</h3>
        <ul class="db-spec-list">
          <li><b>Saturation flux density</b> <span>1,130 materials</span></li>
          <li><b>Initial permeability</b> <span>789 materials</span></li>
          <li><b>Published loss parameters</b> <span>596 materials; 258 state a frequency range</span></li>
          <li><b>Measured core-loss tables</b> <span>159 materials</span></li>
          <li><b>Also, where reported</b> <span>density, Curie temperature, resistivity</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>Core</h3>
        <ul class="db-spec-list">
          <li><b>Shape family and size</b> <span>E, ETD, PQ, RM, toroid and others</span></li>
          <li><b>Dimensions</b> <span>nominal values or tolerance ranges</span></li>
          <li><b>Complete nominal dimensions</b> <span>1,904 of 2,294 shapes; 13,753 of 18,943 parts</span></li>
          <li><b>Material and gapping</b> <span>manufacturer parts, as published</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>Every value</h3>
        <ul class="db-spec-list">
          <li><b>Source</b> <span>URL, commit or DOI, locator</span></li>
          <li><b>Licence</b> <span>that of its source; nothing is relicensed</span></li>
          <li><b>Data class</b> <span>measurement, datasheet, derived or fitted</span></li>
          <li><b>SI unit</b> <span>the published unit is kept beside it</span></li>
          <li><b>Conditions</b> <span>frequency, flux density, temperature, waveform, DC bias</span></li>
        </ul>
      </div>
    </div>

    <div class="db-figure-wide">
      {% include fig-magnetics-cores.html lang=page.lang %}
    </div>

    <div class="db-figure-grid">
      {% include fig-magnetics-coreloss.html lang=page.lang %}
      <div class="card">
        <h3>Design view</h3>
        <p>For every material and every core, the API, the CLI and the MCP server report which of the quantities a magnetic design needs are present, partial or missing, and why. A design tool can then choose materials and cores by the data that exist. Nothing is computed, fitted or interpolated.</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/design-view.md" rel="noopener">Design view documentation ↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <h2>What it does not hold</h2>
    <p class="lead section-lead-spaced">
      The database serves data only, and that data has gaps. Check these before relying on it for a design.
    </p>
    <div class="grid">
      <div class="card">
        <h3>Not verified by AIPE</h3>
        <p>Values are as published by their sources. A record that passes the schema checks has not been confirmed by experiment, and every third-party record is marked unreviewed.</p>
      </div>
      <div class="card">
        <h3>No effective core parameters</h3>
        <p>Cores carry dimensions only: no A<sub>e</sub>, ℓ<sub>e</sub>, V<sub>e</sub>, winding window or mass. Many shapes give tolerance ranges without a nominal value. Only five curated TDK cores carry datasheet effective parameters.</p>
      </div>
      <div class="card">
        <h3>No winding or thermal data</h3>
        <p>No wire, litz, foil or insulation records, and no thermal resistance or cooling data.</p>
      </div>
      <div class="card">
        <h3>Loss data for part of the materials</h3>
        <p>About half of the materials have published loss parameters and 159 have measured loss tables. The others have neither.</p>
      </div>
      <div class="card">
        <h3>81 B-H tables without rows</h3>
        <p>81 digitised datasheet B-H loops are described, but their rows can no longer be retrieved from the upstream source.</p>
      </div>
      <div class="card">
        <h3>No design or loss prediction</h3>
        <p>Loss models, fitting and component sizing belong to <a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Design" rel="noopener">AIPE-Magnetics-Design ↗</a>, which reads this database.</p>
      </div>
    </div>
    <p class="small db-figure-note">
      Details: <a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/provenance-and-limitations.md" rel="noopener">provenance and limitations ↗</a>.
    </p>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>Contribute measured data</h2>
    <p class="lead">
      Universities, manufacturers and laboratories can offer measurements of materials, cores and wound components. You do not need git: deposit the original files with a DOI, state the licence you grant (CC BY 4.0 or CC0), then fill in the issue form. A person reviews every contribution, and nothing is imported automatically.
    </p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/issues/new?template=contribute-data.yml" rel="noopener">Contribute data ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/contributing-data.md" rel="noopener">How contributions are handled ↗</a>
      <a class="btn btn-ghost" href="{{ '/contact/' | relative_url }}">Contact us</a>
    </div>
    <p class="small db-figure-note">
      Related: <a href="{{ '/resources/prototypes/rogowski-coil/' | relative_url }}">Rogowski coil design reference</a> for current measurement ·
      <a href="{% post_url 2026-09-10-sst-high-frequency-transformer-design %}">high-frequency transformer design</a>.
    </p>
  </div>
</section>
