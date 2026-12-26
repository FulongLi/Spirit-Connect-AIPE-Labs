---
title: "Core loss under dual-active-bridge flux waveforms"
lang: "en"
permalink: "/frontiers/core-loss-under-dab-waveforms/"
translation_key: "core-loss-under-dab-waveforms"
status: "compared-with-open-data"
question: "How far are the Steinmetz equation and iGSE, as a converter design tool uses them, from measured core loss under the flux waveforms of a dual active bridge, and does the error move the transformer design of a 10 kW reference converter?"
description: "Steinmetz and iGSE core loss against open measurements under dual-active-bridge flux, and what the error does to a 10 kW transformer design."
domains:
  - "magnetics"
  - "converters"
topics:
  - "core loss"
  - "dual active bridge"
  - "iGSE"
  - "transformer design"
opened: 2026-12-25
updated: 2026-12-25
featured: false
schema: 2
finding: "For the 10 kW reference transformer the tool's core-loss model is adequate when the core is hot; on a cold core it reads 38 % high, and it has no term for DC bias."
limits: "One small toroid per material: nothing here is agreement with a built E-core transformer. No data above 90 °C; the published design is at 100 °C. Three-slope flux is not covered. DC bias is covered at the design flux only up to 15 A/m. Copper loss and temperature rise are the tool's unvalidated estimates. Not reviewed by a person."
ai_disclosure: "Planned, computed, checked and written by AI agents: a builder and a separate checker that recomputed the headline numbers with its own code, supervised by a planning agent that rebuilt the results. No person has reviewed the code, the numbers or this text. Nothing was built or measured by AIPE."
evidence:
  - kind: "open-data-comparison"
    summary: "The tool's iGSE was evaluated on every measured row. At the design point its median error is +38 % / +21 % / +10 % / -3 % at 25 / 50 / 70 / 90 °C, on 17 to 18 held-out rows per temperature from one toroid; third-party data, unreviewed by AIPE."
    date: 2026-12-25
    link: "https://github.com/FulongLi/AIPE-Research/blob/9a6c9546a75971d67a5f3fe10da57826f1aa9511/topics/001-core-loss-under-dab-waveforms/results/heldout_verdicts.json"
    dataset:
      name: "Princeton MagNet packaged scalar core-loss databases (N87 and nine more ferrites)"
      source: "PrincetonUniversity/magnet on GitHub, read through AIPE Magnetics Database 0.5.0"
      licence: "MIT"
  - kind: "model"
    summary: "The reference transformer was redesigned with loss read from the measured table instead of iGSE: same core and turns at 90 °C, total loss within 3.7 %. A design calculation, not a built transformer; no data at the published 100 °C."
    date: 2026-12-25
    link: "https://github.com/FulongLi/AIPE-Research/blob/9a6c9546a75971d67a5f3fe10da57826f1aa9511/topics/001-core-loss-under-dab-waveforms/results/design_consequence.json"
hardware_stage:
  - id: "H1"
    prediction: "At no load with the core at 25 °C, the wound E 70/33/32 loses 33.9 W as the toroid data say, not the 46.6 W of the tool's model."
    quantity: "Core loss"
    operating_point: "100 kHz, 0.146 T, 50 % triangular flux, no DC bias, core at 25 °C"
    predicted:
      value: 33.9
      low: 27.1
      high: 40.7
      unit: "W"
      dominated_by: "Transfer from the toroid of the data to the E core (shape, lot); assumed, not derived"
    build: "E 70/33/32 core set in N87, ungapped, 20 + 10 turns of thin wire, on a full bridge at 800 V and 100 kHz, blocking capacitor."
    measurement: "Two-winding B-H loop at no load: open-winding voltage times driven-winding current, cycle average."
    instrument:
      class: "Oscilloscope of 200 MHz or more with differential voltage probe and coaxial shunt, deskewed"
      requirement: "5 % of the loss; data and model differ by 37 %, and 2 ns of skew costs about 1 %."
    criterion:
      confirmed: "Measured value between 27.1 and 40.7 W."
      refuted: "Measured value outside 27.1 to 40.7 W."
      inconclusive: "Measurement uncertainty above 6.8 W, the half-width of the band."
  - id: "H2"
    prediction: "The core loss at 25 °C is 1.87 times the loss at 90 °C, as the toroid data say; the tool's model gives 2.66."
    quantity: "Ratio of core loss at 25 °C to core loss at 90 °C"
    operating_point: "100 kHz, 0.146 T, 50 % triangular flux, no DC bias, core at 25 °C and at 90 °C"
    predicted:
      value: 1.87
      low: 1.68
      high: 2.05
      unit: ""
      dominated_by: "Temperature gradient in a large core and lot spread of the loss minimum; assumed"
    build: "E 70/33/32 core set in N87, ungapped, 20 + 10 turns of thin wire, on a full bridge at 800 V and 100 kHz, in a thermal chamber."
    measurement: "Two-winding B-H loop at no load: open-winding voltage times driven-winding current, cycle average, at both temperatures."
    instrument:
      class: "Oscilloscope of 200 MHz or more with differential voltage probe and coaxial shunt, deskewed; thermal chamber"
      requirement: "3 % of the ratio; probe gain cancels; data and model differ by 42 %; skew below 2 ns at 90 °C."
    criterion:
      confirmed: "Measured value between 1.68 and 2.05."
      refuted: "Measured value outside 1.68 to 2.05."
      inconclusive: "Measurement uncertainty above 0.19, the half-width of the band."
  - id: "H4"
    prediction: "A DC field of 15 A/m in the ferrite raises the core loss at 25 °C to 1.20 times its value without bias; the tool's model has no such term."
    quantity: "Ratio of core loss with 15 A/m DC field in the ferrite to core loss without"
    operating_point: "100 kHz, 0.146 T, 50 % triangular flux, core at 25 °C, with and without 15 A/m DC field"
    predicted:
      value: 1.20
      low: 1.13
      high: 1.27
      unit: ""
      dominated_by: "Knowledge of the DC field inside the ferrite of a mated E core (residual gap); assumed"
    build: "E 70/33/32 core set in N87, ungapped, 20 + 10 turns of thin wire, on a full bridge at 800 V and 100 kHz, plus a DC winding via a choke."
    measurement: "Two-winding B-H loop at no load: open-winding voltage times driven-winding current, cycle average, with and without bias."
    instrument:
      class: "Oscilloscope of 200 MHz or more with differential voltage probe and coaxial shunt, deskewed; DC source of 1 % accuracy"
      requirement: "3 % of the ratio against a predicted rise of 20 %; the DC field must be known from the measured inductance."
    criterion:
      confirmed: "Measured value between 1.13 and 1.27."
      refuted: "Measured value outside 1.13 to 1.27."
      inconclusive: "Measurement uncertainty above 0.07, the half-width of the band."
hardware_stage_link: "https://github.com/FulongLi/AIPE-Research/blob/9a6c9546a75971d67a5f3fe10da57826f1aa9511/topics/001-core-loss-under-dab-waveforms/HARDWARE-STAGE.md"
software_stage_complete: true
hub:
  uses:
    - "aipe.magnetics-design"
    - "aipe.magnetics-database"
    - "aipe.electrical-design"
  produces: []
learn:
  - title: "Core loss and winding loss"
    url: /academy/power-electronics/core-loss-and-winding-loss/
    kind: "AIPE Academy"
  - title: "The transformer in a converter: model and design"
    url: /academy/power-electronics/transformer-design-for-converters/
    kind: "AIPE Academy"
  - title: "AIPE Magnetics Database"
    url: /database/magnetics/
    kind: "Data"
  - title: "AIPE Magnetics Design"
    url: /hub/tools/magnetics-design/
    kind: "Tool"
figures:
  - "efig-core-loss-dab-temperature.html"
  - "efig-core-loss-dab-bias.html"
intro: "Every transformer core turns part of the power it carries into heat. This core loss decides how large the core must be and how hot it runs, and since nobody can measure every operating point, a design tool predicts it from a formula: here iGSE, the loss model the design tool uses, fitted to measurements with sine-shaped flux. A dual active bridge, a common isolated DC-DC converter, drives the core with triangular flux instead. This work compared the formula with open measurements under such flux and asked whether the difference would change the transformer of a 10 kW reference design."
done_items:
  - text: "Error of the tool's loss model at the design point against measured N87 rows: +38 % at 25 °C, +21 % at 50 °C, +10 % at 70 °C, -3 % at 90 °C."
    check: "Recomputed by the checker with its own code and by the planning agent: same medians."
  - text: "Design rerun with measured loss at 90 °C: same core and turns, total loss within 3.7 %, hot-spot rise -0.8 K."
    check: "Tool runs repeated by the checker; the hot-spot rise was not checked independently."
  - text: "DC bias: 15 A/m raises the measured loss at the design point to 1.13 to 1.23 times; the model has no term for it."
    check: "Ratio recomputed by the checker and by the planning agent with other interpolations."
  - text: "A two-parameter DC-bias correction passes on held-out rows (16.7 % against 29.2 %) and fails at the design point (14.4 % against 11.5 %)."
    check: "Fit and held-out errors recomputed by the checker for N87 only."
  - text: "The tool's shipped parameter sets and the published design are reproduced; one command rebuilds every number."
    check: "Sets refitted by the checker; the whole run rebuilt by the planning agent."
open_software:
  - "Flux with three slopes (uneven leakage split, voltage ratio away from 1): the open table holds no such waveform."
  - "The comparison at the published design temperature of 100 °C: the open data end at 90 °C."
  - "DC bias above 15 A/m at the design flux amplitude: the table does not reach it at 100 kHz."
  - "The DC-bias correction for the nine other materials is computed here but was not recomputed by the checker."
  - "The first hypothesis stays inconclusive: 17 to 18 rows in the design cell where 20 were required."
---

## Research question

Converter design tools compute transformer core loss with the Steinmetz equation or iGSE, fitted to sinusoidal data. A dual active
bridge puts a triangular or trapezoidal flux on the core. How large is the error for the transformer of a 10 kW, 800 V to 400 V,
100 kHz reference design, and does it change the design?

## Hypothesis

Written down before the first result: at zero DC bias and 50 % triangular flux, iGSE is within 20 % of the measured loss at the design
point; and the error does not move the design (same core and turns, total loss within 10 %).

## Existing knowledge

That Steinmetz-type models err under non-sinusoidal flux and DC bias is established and is not claimed here. The design tool itself
declares that its iGSE uses sinusoidal-fit parameters and models neither DC bias nor relaxation. What was missing is the size of the
error for this tool, material and design. No literature reference is listed, because none was opened and checked for this page.

## AI-assisted investigation

The metric, the held-out data and the thresholds were registered first. The models as shipped were evaluated on every measured row;
the 85 to 120 kHz band was held out and opened once. The reference transformer was redesigned with core loss read from the measured
table. One correction, for DC bias, was fitted outside the held-out band and tested inside it against a refitted baseline. A separate
checker recomputed the headline numbers from the raw table by another route.

## Preliminary findings

- At 90 °C, the highest temperature the data cover, the design is unchanged: E 70/33/32 with 21 : 10 turns either way; total loss
  +1.1 % at the design temperature and -3.7 % at the estimated operating temperatures; hot-spot rise -0.8 K.
- At the design point the median error of the shipped iGSE is +38 % / +21 % / +10 % / -3 % at 25 / 50 / 70 / 90 °C.
  The first hypothesis is inconclusive by its own rule (17 to 18 rows per temperature, 20 required).
- A DC bias of 15 A/m raises the measured loss at the design point to 1.13 to 1.23 times the zero-bias value. The model has no such term.
- With flat dwell (leakage integrated in the transformer) iGSE falls behind: median -30 % / -29 % / -20 % / -8 % at a dwell fraction of 0.8.
- The two-parameter bias correction passes the held-out test for N87 (16.7 % against 29.2 % for the baseline) but does not
  help at the design point (14.4 % against 11.5 %).

## Limitations and unknowns

The measurements are from one small toroid per material; the reference transformer is a large E core. The data end at 90 °C and the
published design is at 100 °C. Flux with three slopes (uneven leakage split, voltage ratio away from 1) is not in the data. How much
DC bias a real converter has is not addressed. Copper loss and temperature rise are the design tool's unvalidated estimates. The
checker's other interpolations of the table lie about 1 % below the one used here.

## Human review and validation

None so far. No person has reviewed the code, the numbers or the text, and nothing has been built or measured by AIPE. The comparison
is with third-party open measurements, which the database marks as unreviewed.

## Open contributions

The hardware stage lists five predictions with value, band, method, instrument requirement and criterion; the first needs one core set,
one bobbin and a no-load test at room temperature. Measured results come back as a CSV file and are compared by one command. Loss data
for N87 between 90 and 100 °C, and for three-slope flux, would close two of the gaps.
