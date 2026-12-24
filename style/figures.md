---
layout: default
title: Figure style
permalink: /style/figures/
description: Reference sheet of the AIPE figure style - number tiles, a curve, comparison bars and a block diagram.
sitemap: false
zh_url: /zh/
robots: noindex
---
{%- assign db = site.data.semiconductor_database -%}
<header class="hero hero-compact"><div class="container">
  <h1>Figure style</h1>
  <p class="lead">One style for figures on project pages and in Academy lessons. Four forms: number tile, curve, comparison bars, block diagram.</p>
</div></header>
<section class="section"><div class="container afig-sheet">
  <p class="afig-label">Number tiles</p>
  <div class="afig-tiles">
    <div class="afig-tile"><span class="afig-tile-v">{{ db.datasheet.total }}</span><span class="afig-tile-l">datasheet records</span></div>
    <div class="afig-tile"><span class="afig-tile-v">{{ db.datasheet.makers.size }}</span><span class="afig-tile-l">manufacturers</span></div>
    <div class="afig-tile"><span class="afig-tile-v">{{ db.canonical.total }}</span><span class="afig-tile-l">model records</span></div>
    <div class="afig-tile"><span class="afig-tile-v">0</span><span class="afig-tile-l">laboratory measurements</span></div>
  </div>

  <p class="afig-label">Curve</p>
  <figure class="afig">
    <h3>The three references stay inside half the DC link</h3>
    <p class="afig-sub">Phase reference voltages in volts over one fundamental period; <i>V</i><sub>dc</sub> = 800 V, modulation index 0.9</p>
    {% include afig-style-curve.html lang='en' %}
    <figcaption>Illustration of the style: computed from the sine formula, not output of an AIPE tool and not a measurement.</figcaption>
  </figure>

  <p class="afig-label">Comparison bars</p>
  <figure class="afig">
    <h3>Two manufacturers hold two thirds of the datasheet records</h3>
    <p class="afig-sub">Datasheet records per manufacturer, AIPE Semiconductor Database {{ db.release }}</p>
    {% include afig-bars.html rows=db.datasheet.makers name='name' value='records' aria='Horizontal bars of datasheet records per manufacturer, from Infineon with the most to Texas Instruments with one.' %}
    <figcaption>Source: AIPE Semiconductor Database {{ db.release }}, the site's synced counts. Machine transcriptions, not reviewed by a person.</figcaption>
  </figure>

  <p class="afig-label">Block diagram</p>
  <figure class="afig">
    <h3>What goes in and what comes out</h3>
    <p class="afig-sub">At most seven blocks; the focal block alone carries the accent</p>
    <div class="afig-flow">
      <div class="afig-col"><span class="afig-cap">You give</span>
        <div class="afig-blk"><b>Operating point</b><span>voltages, power, frequency</span></div>
        <div class="afig-blk"><b>Circuit values</b><span>turns ratio, inductance</span></div>
      </div>
      <div class="afig-arr"><svg viewBox="0 0 22 12" aria-hidden="true"><path d="M1 6h17"/><path d="M14 2l5 4-5 4"/></svg></div>
      <div class="afig-core"><b>Electrical Design</b><span>analytical model</span></div>
      <div class="afig-arr"><svg viewBox="0 0 22 12" aria-hidden="true"><path d="M1 6h17"/><path d="M14 2l5 4-5 4"/></svg></div>
      <div class="afig-col"><span class="afig-cap">You get</span>
        <div class="afig-blk"><b>Currents</b><span>RMS, peak, switching</span></div>
        <div class="afig-blk"><b>Waveforms</b><span>one period</span></div>
        <div class="afig-blk"><b>Component Stress</b><span>for the next step</span></div>
      </div>
    </div>
  </figure>

  <p class="afig-label">Series colours, in this order</p>
  <figure class="afig">
    <span class="afig-swatch"><i style="background: var(--af-s1)"></i>1 · #1f6f9c</span>
    <span class="afig-swatch"><i style="background: var(--af-s2)"></i>2 · #c8641e</span>
    <span class="afig-swatch"><i style="background: var(--af-s3)"></i>3 · #2e9463</span>
    <span class="afig-swatch"><i style="background: var(--af-s4)"></i>4 · #8a5fb5</span>
  </figure>

  <p class="afig-label">State</p>
  <figure class="afig">
    <span class="afig-st afig-st-ok"><i></i>pass</span>
    <span class="afig-st afig-st-warn"><i></i>partial</span>
  </figure>
</div></section>
