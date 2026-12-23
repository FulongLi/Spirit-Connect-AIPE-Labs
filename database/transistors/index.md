---
layout: default
title: Transistor Database
permalink: /database/transistors/
description: AIPE Semiconductor Database — Wolfspeed SiC device records rebuilt from the manufacturer's simulation models, and datasheet values of several manufacturers transcribed by machine and not reviewed by a person, with units, conditions, source and rights status. Rights in the datasheet values are not established. No laboratory measurement yet.
---
{%- assign db = site.data.semiconductor_database -%}
{%- assign ds = db.datasheet -%}

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='data' %}
    <h1>Transistor Database</h1>
    <p class="lead">Power semiconductor device records with units, operating conditions, source and rights status. It holds Wolfspeed SiC model data and datasheet values of {{ ds.makers.size }} manufacturers transcribed by machine. No person has reviewed the datasheet values, and there is no laboratory measurement yet.</p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://aipe-labs.github.io/AIPE-Semiconductor-Database/" rel="noopener">Open the device page ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database" rel="noopener">GitHub ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/CONTRIBUTING.md" rel="noopener">Contribute data ↗</a>
    </div>
    <p class="small db-figure-note">AIPE Semiconductor Database {{ db.release }}, released {{ db.released | date: "%-d %B %Y" }}. All figures on this page are from that release.</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <h2>What is in it today</h2>
    <p class="lead section-lead-spaced">
      Two collections of different standing, and nothing measured. It is not complete: what was left out is listed below.
    </p>
    <div class="grid">
      <div class="card">
        <h3>{{ db.canonical.total }} model records</h3>
        <p>All Wolfspeed SiC: {{ db.canonical.discrete }} discrete devices and {{ db.canonical.modules }} module models, rebuilt from the manufacturer's simulation model files. They are model values, not measurements.</p>
      </div>
      <div class="card">
        <h3>{{ ds.total }} datasheet records</h3>
        <p>Table values transcribed by machine from the datasheets of {{ ds.makers.size }} manufacturers; {{ ds.sic_mosfet_discrete }} discrete SiC MOSFETs, {{ ds.sic_mosfet_module }} SiC MOSFET modules, {{ ds.igbt_discrete }} discrete IGBTs, {{ ds.igbt_module }} IGBT modules and {{ ds.si_mosfet | plus: ds.diode | plus: ds.gan }} others. {{ ds.machine_transcribed }} were read once by machine. For {{ ds.sample_checked }}, a second machine reading found no difference; a datasheet with a difference stays among the first and its differences are listed, not resolved. No person has reviewed any record. Values printed only as curves are not included.</p>
      </div>
      <div class="card">
        <h3>0 laboratory measurements</h3>
        <p>Nothing measured confirms any value yet. A contribution window for measured data is open.</p>
      </div>
    </div>
    <p class="small db-figure-note">Also held: {{ db.candidates }} earlier datasheet transcriptions (candidates) from Infineon, onsemi, ROHM, STMicroelectronics, Microchip and Wolfspeed, unreviewed.</p>

    <div class="grid">
      <div class="card">
        <h3>Datasheet records by manufacturer</h3>
        <ul class="db-spec-list">
          {%- for m in ds.makers %}
          <li><b>{{ m.name }}</b> <span>{{ m.records }}</span></li>
          {%- endfor %}
        </ul>
        <p class="community-note">The manufacturers are the source and owners of their data. None of them supplied or endorsed these records.</p>
      </div>
      <div class="card">
        <h3>Left out of the datasheet records</h3>
        <ul class="db-spec-list">
          <li><b>Automotive variants</b> <span>{{ ds.partlists.left_out_automotive }} part names</span></li>
          <li><b>Other voltage classes</b> <span>{{ ds.partlists.left_out_other_voltage_class }}</span></li>
          <li><b>Obsolete, last shipments, not recommended</b> <span>{{ ds.partlists.left_out_by_status }}</span></li>
          <li><b>Not drawn within the budget</b> <span>{{ ds.partlists.left_out_not_drawn_within_budget }} IGBTs, older generation or random draw</span></li>
          <li><b>Other module topologies</b> <span>{{ ds.partlists.left_out_other_topology }} IGBT modules</span></li>
          <li><b>Datasheet not retrievable</b> <span>{{ ds.partlists.identity_only }}, held by name only</span></li>
          <li><b>Curves</b> <span>not digitised</span></li>
        </ul>
        <p class="community-note">Counted against the {{ ds.partlists.listed }} part names in the lists that Infineon, onsemi, ROHM, Vishay, Wolfspeed and Mitsubishi Electric published on their own sites: discrete SiC MOSFETs, SiC MOSFET modules, and IGBT discretes and modules. {{ ds.partlists.selected }} were selected, printed in {{ ds.partlists.datasheets }} datasheets. One further listed part is a SiC diode module, not a MOSFET module. <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/{{ db.release }}/docs/datasheet-coverage.md" rel="noopener">Coverage report ↗</a></p>
      </div>
      <div class="card">
        <h3>Manufacturers not collected</h3>
        <ul class="db-spec-list">
          <li><b>In the register</b> <span>{{ db.register.makers }} manufacturers</span></li>
          <li><b>Place-holders</b> <span>{{ db.register.placeholders }}, nothing collected</span></li>
          <li><b>Sites that refuse automated reading</b> <span>{{ db.register.not_readable_automatically }}, among them Fuji Electric and Microchip</span></li>
          <li><b>Other technologies</b> <span>{{ ds.si_mosfet }} silicon MOSFET, {{ ds.gan }} GaN and {{ ds.diode }} diode records only</span></li>
        </ul>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/{{ db.release }}/docs/manufacturers.md" rel="noopener">Manufacturer register ↗</a></p>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <h3>In every model record</h3>
        <ul class="db-spec-list">
          <li><b>Static conduction</b> <span>on-state drop against current and temperature</span></li>
          <li><b>Reverse conduction and recovery</b> <span>third quadrant</span></li>
          <li><b>Switching energies</b> <span>E<sub>on</sub>, E<sub>off</sub> tables</span></li>
          <li><b>Thermal impedance</b> <span>junction to case</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>In no model record</h3>
        <ul class="db-spec-list">
          <li><b>Capacitances, E<sub>oss</sub></b> <span>0 of {{ db.canonical.total }} devices</span></li>
          <li><b>Gate charge</b> <span>0 of {{ db.canonical.total }} devices</span></li>
          <li><b>Ratings</b> <span>0 of {{ db.canonical.total }} devices</span></li>
          <li><b>SOA, reliability</b> <span>none, in any collection</span></li>
        </ul>
        <p class="community-note">The datasheet records carry ratings, capacitances and gate charge where the datasheet prints them in a table. {{ ds.linked_to_model_record }} datasheet records are linked to a model record of the same part. For a module, each value says which element it belongs to and on what basis the datasheet prints it (per switch, per module, not stated); nothing is converted.</p>
      </div>
      <div class="card">
        <h3>With every value</h3>
        <ul class="db-spec-list">
          <li><b>Unit</b> <span>SI</span></li>
          <li><b>Operating conditions</b> <span>as the source stated them</span></li>
          <li><b>Data class</b> <span>manufacturer model, datasheet transcription or measurement</span></li>
          <li><b>Source and rights status</b> <span>per record</span></li>
          <li><b>A missing quantity</b> <span>marked absent, with the reason</span></li>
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
        <p>From a Component Stress record, the package computes conduction and switching loss of a switch position, with any number of devices in parallel, over one operating point or a set, and screens devices with the parallel count as a search variable. Reverse recovery is not evaluated, only parts with datasheet ratings are ranked, and neither the evaluation nor the screening reads the {{ ds.total }} datasheet records yet. A quantity the records cannot support is reported as a gap, never estimated.</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/loss-evaluation.md" rel="noopener">Loss evaluation documentation ↗</a> · <a href="{{ '/start/' | relative_url }}">Find a tool by task</a></p>
      </div>
      <div class="card">
        <h3>From Python, the command line or an AI agent</h3>
        {% include registry-quickstart.html id='aipe.semiconductor-database' lang='en' %}
        <p class="community-note">The installed package lists the datasheet records from an index. Their values are in the release's data asset <code>aipe-semiconductor-data-{{ db.release | remove_first: "v" }}.zip</code>, read through <code>AIPE_DEVICES_DATA</code>.</p>
        <p class="small">Commands as declared in the AIPE Registry. <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md" rel="noopener">Agent setup ↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 id="rights">Rights and limits</h2>
    <div class="grid">
      <div class="card">
        <h3>Not measured, not reviewed</h3>
        <p>The model records are manufacturer model data. The datasheet records are machine transcriptions that no person has reviewed. No measured evidence backs any loss result the package computes.</p>
      </div>
      <div class="card">
        <h3>Wolfspeed model data</h3>
        <p>Redistributed according to the repository owner's determination of 8 December 2026. No licence is named and no permission by the manufacturer is recorded. Wolfspeed is the source and owner of the model data; AIPE is not affiliated with or endorsed by Wolfspeed.</p>
      </div>
      <div class="card">
        <h3>Datasheet values</h3>
        <p>Rights not established, for every manufacturer. For the manufacturers whose published terms were read, the terms restrict reuse and no consent was obtained; the repository owner decided to publish the values labelled so. AIPE is not affiliated with or endorsed by any of the manufacturers. Rights holders can ask for correction or removal through an issue.</p>
      </div>
    </div>
    <p class="small db-figure-note">As the AIPE Registry states it for this release:</p>
    <ul class="small registry-limitations">
      {%- for line in db.data_rights %}
      <li>Data: {{ line | escape }} <a href="{{ db.data_rights_basis }}" rel="noopener">basis ↗</a></li>
      {%- endfor %}
      {%- for line in db.registry_limitations %}
      <li>{{ line | escape }}</li>
      {%- endfor %}
    </ul>
    <p class="small">Code: MIT. AIPE's own data layer: CC BY 4.0, to the extent AIPE holds rights in it.</p>
    <p class="small db-figure-note">
      Details: <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md" rel="noopener">licensing and data rights ↗</a> ·
      <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/datasheet-tier.md" rel="noopener">how the datasheet records are made ↗</a> ·
      <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/limitations.md" rel="noopener">limitations ↗</a>.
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
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/wanted-measurements.md" rel="noopener">Wanted measurements ↗</a>
      <a class="btn btn-ghost" href="{{ '/database/magnetics/' | relative_url }}">Magnetics database</a>
    </div>
  </div>
</section>
