---
title: "Soft-switching range of the 10 kW dual active bridge"
lang: "en"
permalink: "/frontiers/dab-soft-switching-range/"
translation_key: "dab-soft-switching-range"
status: "simulated"
question: "For a 10 kW, 800 V to 400 V, 100 kHz dual active bridge under single-phase-shift modulation: where on the plane of power and port-2 voltage does each bridge lose zero-voltage switching once output-capacitance charge and dead time are counted, and how far is that from the current-direction condition the design tools use?"
description: "Where a 10 kW dual active bridge loses zero-voltage switching once output charge and dead time are counted, against the current-direction rule."
domains:
  - "converters"
  - "devices"
topics:
  - "dual active bridge"
  - "zero-voltage switching"
  - "dead time"
  - "output capacitance"
opened: 2026-12-25
updated: 2026-12-25
featured: false
schema: 2
finding: "With its 200 ns dead time the reference bridge hard-switches below about 5 kW at 400 V; the current-direction rule the tools use calls it soft down to no load."
limits: "The result hinges on the effective dead time at the devices, which no source states: 20 ns moves the 400 V boundary by about 0.7 kW. Model and circuits leave out the same parasitics (loop inductance, gate-drive spread, winding capacitance, reverse recovery). Capacitance law fitted to four datasheet scalars per part. Loss is the capacitive energy only. Not reviewed by a person."
ai_disclosure: "Planned, computed, checked and written by AI agents: a builder and a separate checker that wrote its own circuit and recomputed the headline numbers, supervised by a planning agent that rebuilt the results. No person has reviewed the code, the numbers or this text. Nothing was built or measured by AIPE."
evidence:
  - kind: "model"
    summary: "Time-domain solution of the dead-time interval with voltage-dependent output capacitance: at 400 V the leading 800 V bridge is soft only above 5.2 kW (band 3.3 to 6.5 kW); all eight switches are soft over 38 % of the plane, against 74 % by the current-direction rule."
    date: 2026-12-25
    link: "https://github.com/FulongLi/AIPE-Research/blob/ddd61124f54d70624c5dadfba63031ceb5efdcb4/topics/002-dab-soft-switching-range/results/boundaries.csv"
  - kind: "simulation"
    summary: "A switched ngspice circuit written independently by the checker, with its own capacitance law, gives the same drain voltage at turn-on on 36 pre-registered points: 100 % and 97 % within 10 % of the bus voltage. Both leave out the same parasitics; not a measurement."
    date: 2026-12-25
    link: "https://github.com/FulongLi/AIPE-Research/blob/ddd61124f54d70624c5dadfba63031ceb5efdcb4/topics/002-dab-soft-switching-range/results/confirmation.json"
hardware_stage:
  - id: "H1"
    prediction: "At 400 V and 2 kW the 800 V bridge turns on at about 757 V, hard, where the current-direction rule says soft."
    quantity: "Drain-source voltage of an incoming 800 V-bridge device at its gate turn-on"
    operating_point: "800 V, 400 V, 2 kW, 100 kHz, single phase shift, dead time 200 ns at the gates, room temperature"
    predicted:
      value: 757
      low: 504
      high: 800
      unit: "V"
      dominated_by: "Stray capacitance at the switching node (0 to 100 pF assumed), then the dead time"
    build: "Dual active bridge, 800 V to 400 V, turns ratio 2, 35 µH, C4MS047120K and C3M0025065K, open-loop single phase shift."
    measurement: "Drain and gate voltage of a low-side device on one oscilloscope; drain read when the gate leaves its off level."
    instrument:
      class: "Oscilloscope of 200 MHz or more, 100:1 high-voltage passive probe on the drain, passive probe on the gate"
      requirement: "channels deskewed to 1 ns: the drain moves by up to 15 V/ns, and 5 % of the bus is 40 V; probe gain within 2 %"
    criterion:
      confirmed: "Measured value between 504 and 800 V."
      refuted: "Measured value outside 504 to 800 V."
      inconclusive: "Measurement uncertainty above 148 V (half the band, or 5 % of the bus if larger)."
  - id: "H3"
    prediction: "With a 100 ns dead time the 800 V bridge is soft at 400 V and 3 kW, where it turns on at about 635 V with 200 ns."
    quantity: "Drain-source voltage of an incoming 800 V-bridge device at its gate turn-on"
    operating_point: "800 V, 400 V, 3 kW, 100 kHz, single phase shift, dead time 100 ns at the gates, room temperature"
    predicted:
      value: 0
      low: 0
      high: 40
      unit: "V"
      dominated_by: "The soft-switching threshold of 5 % of the bus voltage; the model's own band is 0 to 1 V"
    build: "Dual active bridge, 800 V to 400 V, turns ratio 2, 35 µH, C4MS047120K and C3M0025065K, open-loop single phase shift."
    measurement: "Drain and gate voltage of a low-side device on one oscilloscope; drain read when the gate leaves its off level."
    instrument:
      class: "Oscilloscope of 200 MHz or more, 100:1 high-voltage passive probe on the drain, passive probe on the gate"
      requirement: "channels deskewed to 1 ns and probe gain within 2 %; check at rated power that 100 ns leaves no shoot-through"
    criterion:
      confirmed: "Measured value between 0 and 40 V."
      refuted: "Measured value outside 0 to 40 V."
      inconclusive: "Measurement uncertainty above 40 V (half the band, or 5 % of the bus if larger)."
  - id: "H8"
    prediction: "At 400 V and 2 kW, shortening the dead time from 200 ns to 100 ns lowers the converter loss by 26.6 W, the capacitive turn-on energy."
    quantity: "Converter loss with 200 ns dead time minus converter loss with 100 ns"
    operating_point: "800 V, 400 V, 2 kW, 100 kHz, single phase shift, dead time 200 ns and 100 ns at the gates, equal heat-sink temperature"
    predicted:
      value: 26.6
      low: 11.5
      high: 34.1
      unit: "W"
      dominated_by: "Stray capacitance at the switching node (0 to 100 pF assumed), then the dead time"
    build: "Dual active bridge, 800 V to 400 V, turns ratio 2, 35 µH, C4MS047120K and C3M0025065K, open-loop single phase shift, dead time switchable."
    measurement: "DC power on both ports, the two dead times alternated after thermal settling; difference of the losses."
    instrument:
      class: "Two-port power analyser, 0.05 % of reading plus 0.05 % of range or better"
      requirement: "about 3 W of loss uncertainty at 2 kW before the difference cancels gain and offset, against a predicted 26.6 W; electrical measurement suffices"
    criterion:
      confirmed: "Measured value between 11.5 and 34.1 W."
      refuted: "Measured value outside 11.5 to 34.1 W."
      inconclusive: "Measurement uncertainty above 11.3 W, the half-width of the band."
hardware_stage_link: "https://github.com/FulongLi/AIPE-Research/blob/ddd61124f54d70624c5dadfba63031ceb5efdcb4/topics/002-dab-soft-switching-range/HARDWARE-STAGE.md"
software_stage_complete: true
hub:
  uses:
    - "aipe.electrical-design"
    - "aipe.semiconductor-database"
  produces: []
learn:
  - title: "Dual active bridge fundamentals"
    url: /academy/power-electronics/dual-active-bridge-fundamentals/
    kind: "AIPE Academy"
  - title: "Soft switching: ZVS and ZCS"
    url: /academy/power-electronics/soft-switching-zvs-and-zcs/
    kind: "AIPE Academy"
  - title: "Dead time, Miller turn-on and protection"
    url: /academy/power-electronics/dead-time-miller-turn-on-and-protection/
    kind: "AIPE Academy"
  - title: "AIPE Electrical Design"
    url: /hub/tools/electrical-design/
    kind: "Tool"
figures:
  - "efig-dab-soft-switching-boundary.html"
  - "efig-dab-soft-switching-dead-time.html"
intro: "A transistor that turns on while voltage still stands across it burns the energy stored in its own capacitance, every cycle. Soft switching (zero-voltage switching) lets the circuit's current empty that capacitance first, in the short dead time when both transistors of a leg are off. Design tools call a switch soft when that current flows in the right direction. This work also counts how much charge must move and how long the dead time lasts, for a 10 kW dual active bridge, an isolated direct-current converter with two transistor bridges: the soft region is about half what the rule shows."
done_items:
  - text: "Map over power and port-2 voltage under three criteria: all eight switches soft over 38 % of the plane, 74 % by the current-direction rule."
    check: "Checker's independent circuit on 36 points and recomputation; planning agent's rebuild"
  - text: "Mechanism: the current reverses inside the dead time and the voltage falls back; boundary at 400 V 5.2 kW with 200 ns, 2.2 kW with 100 ns."
    check: "Checker's circuit at 100, 150, 200 and 300 ns; planning agent's own small model"
  - text: "Design levers: 50 µH lowers the 400 V boundary to 3.3 kW; the turns ratio only moves the hard region; no setting holds the plane."
    check: "Not checked independently; planning agent's rebuild from the same code"
  - text: "Turn-on loss from the charge and energy balance at 400 V: 19.7 W at 1 kW, 27.2 W at 2 kW, where the tools assume none."
    check: "Loss recomputed by the checker; the efficiency chain not checked independently"
  - text: "Uncertainty band of the 400 V boundary, 3.3 to 6.5 kW, dominated by 20 ns of dead time."
    check: "Not checked independently"
open_software:
  - "Other modulation schemes (extended, dual, triple phase shift) on the same plane: the next topic."
  - "The reverse power direction beyond the three points the checker ran: no sensitivities or loss table yet."
  - "Parasitics left out that a circuit can carry: loop and common-source inductance, winding capacitance, reverse recovery."
  - "A dead time that follows the current, instead of one fixed value."
  - "Manufacturer device models in the circuit, in place of a capacitance law fitted to four datasheet values."
---

## Research question

Design tools call a dual active bridge soft-switched when the series current has the right direction at the switching instant.
Zero-voltage switching also needs the charge of the output capacitances to be moved within the dead time. For the 10 kW, 800 V to
400 V, 100 kHz reference design (turns ratio 2, 35 µH, 200 ns dead time, SiC devices), where does each bridge lose it, and how far is
that from the rule?

## Hypothesis

Written down before the first result: the rule is optimistic for the leading bridge; it is close for the lagging bridge; and single
phase shift cannot keep all eight switches soft over 350 V to 450 V whatever the dead time, inductance or turns ratio.

## Existing knowledge

That zero-voltage switching needs charge and not only current direction is textbook knowledge and is not claimed here. The design
tool itself states that its result is a necessary current-direction condition. What was missing is the map for this design with the
device capacitance and the dead time, and its distance from the rule. No literature reference is listed, because none was opened and
checked for this page.

## AI-assisted investigation

Three criteria and the thresholds were registered first: current direction, inductor energy against capacitor energy, and the
transition solved in time with voltage-dependent capacitance and dead time, in periodic steady state at a commanded phase shift. The
capacitance law is fitted to four datasheet values per device, because the device database holds no curve. A separate checker wrote
its own switched circuit from the raw inputs and recomputed the headline numbers.

## Preliminary findings

- At 400 V the leading 800 V bridge is soft only above 5.2 kW (band 3.3 to 6.5 kW). The rule sees no
  boundary; the two energy criteria give 1.9 and 2.5 kW.
- All eight switches are soft over 38 % of the plane of 100 W to 10 kW and 350 V to 450 V (band 30 to 48 %), against 74 % by the rule.
- The dead time sets the boundary: the bridge completes its transition, the current reverses inside the dead time and the voltage
  falls back before the gate turns on. With 100 ns the 400 V boundary is 2.2 kW (54 % soft); with 300 ns 8.5 kW (20 %).
- At 350 V the 400 V bridge is hard below 5.9 kW (rule: 4.5 kW); at 450 V the 800 V bridge is not soft up to rated power
  (rule: soft above 5.4 kW). The second hypothesis is not supported as stated.
- The capacitive energy lost at turn-on at 400 V is 19.7 W at 1 kW and 27.2 W at 2 kW, about 1.8 and 1.3 points of
  estimated efficiency, where the tool chain assumes none.
- No setting explored holds the whole plane: 57 % with 50 µH, 60 % at best. Other modulation schemes are the next topic.

## Limitations and unknowns

The boundary hinges on the effective dead time at the devices, which gate driver and device shift by an amount no source here states.
The model and both circuits leave out the same things: channel dynamics, loop and common-source inductance, gate-drive timing spread,
transformer and layout capacitance beyond a lumped 100 pF, reverse recovery, temperature. The capacitance shape is a fitted law; the
charge away from the nominal voltages is model. Loss counts the capacitive energy only, and the efficiency figures are estimates. The
only external anchor is a publisher's statement about a similar design, with which the model agrees.

## Human review and validation

None so far. No person has reviewed the code, the numbers or the text, and nothing has been built or measured by AIPE. The strongest
evidence is agreement between a model and an independently written circuit simulation of the same idealised converter.

## Open contributions

The hardware stage lists ten predictions with value, band, method, instrument requirement and criterion. The cheapest decisive one
needs an existing bridge with these devices, an oscilloscope and two probes: the drain voltage at turn-on at 400 V and 2 kW. A
measured effective dead time, and a measured charge-against-voltage curve of the two parts, would narrow the band most. Results come
back as a CSV file and are compared by one command.
