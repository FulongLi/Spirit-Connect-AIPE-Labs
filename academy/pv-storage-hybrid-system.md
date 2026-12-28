---
academic_references:
- mit-22-081j-2010
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/pv-storage-hybrid-system.md
concept: pv-storage-hybrid-system
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/pv-storage-hybrid-system/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_hybrid_plant.py
labs:
- labs/renewable-energy/re_hybrid_plant.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.hybrid-systems
next_links:
- title: 'Energy management: a rule, and something better than a rule'
  url: /academy/renewable-energy/rule-based-and-optimal-dispatch/
permalink: /academy/renewable-energy/pv-storage-hybrid-system/
prerequisite_links:
- title: 'Variability: ramps, smoothing and curtailment'
  url: /academy/renewable-energy/variability-ramps-and-smoothing/
- title: 'Battery management: limits, balancing and charging'
  url: /academy/renewable-energy/battery-management-and-charging/
- title: 'Wind turbines: the power in the wind and the power curve'
  url: /academy/renewable-energy/wind-turbine-power-and-control-regions/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/pv-storage-hybrid-system.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 383b830b88b16d3670ea0178edcf20f903f28c86ab85bc65a4937d1b8cfb1814
title: 'A hybrid plant: array, turbine and battery on one DC bus'
track: grid-integration-and-systems
translation_status: original
translations:
  en: /academy/renewable-energy/pv-storage-hybrid-system/
  zh: /academy/renewable-energy/pv-storage-hybrid-system-zh/
zh_url: /academy/renewable-energy/pv-storage-hybrid-system-zh/
---

> Module: `re.hybrid-systems` · Microgrids and hybrid energy systems, lesson 1 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/renewable-energy/re_hybrid_plant.py`

Each part of the plant has had a lesson of its own. Now they run together for a day. The whole is one equation, the power balance of the DC bus, applied ninety-six times.

## What you will be able to do

- Describe coupling on the DC side and on the AC side, and say which converter holds the DC bus.
- Write the power balance of the DC bus and simulate a day step by step: the state of charge and the exchange with the network.
- Compute the self-sufficiency and the self-consumption of the day, and find where a limit binds.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-plant.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-plant.svg" alt="A single-line diagram: array, battery and wind turbine each behind a numbered converter on a common DC bus, and a fourth converter, the inverter, from the bus to the AC bus with the site load and the network" loading="lazy"></picture></figure>

*Figure 1. The course plant and the duty of each of its four converters.*

Four converters meet on the bus, and each has one duty. Converter 1 holds the array at its maximum power point, as in [Maximum power point tracking: how the converter finds the point and stays on it](/academy/renewable-energy/maximum-power-point-tracking/). Converter 3 sets the speed of the rotor, as in [Wind turbines: the power in the wind and the power curve](/academy/renewable-energy/wind-turbine-power-and-control-regions/).

Neither of them asks what the bus needs. The inverter, converter 4, does: it holds the voltage of the DC bus by passing on whatever arrives, in either direction, as in [From array to grid: system architectures and the DC link](/academy/renewable-energy/pv-inverter-architectures/).

That leaves converter 2. The power of the battery is the one free choice in the plant, and choosing it is what energy management means.

## Coupling on the DC side and on the AC side

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-coupling.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-coupling.svg" alt="Two single-line diagrams on one AC bus: on the left array and battery share a DC bus and one inverter, on the right each has an inverter of its own" loading="lazy"></picture></figure>

*Figure 2. An array and a battery, coupled on the DC side and on the AC side.*

The course plant is coupled on the DC side. The battery is charged from the array without passing the inverter, and one inverter serves all. Its rating then bounds everything the plant can send out at once.

Coupled on the AC side, the battery has an inverter of its own. It can be added to a plant that already stands, and it can be placed elsewhere. In return, energy from the array to the battery and back to the load passes an inverter three times instead of once.

## The balance, step by step

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re13-day&quot;,&quot;id&quot;:&quot;hour-of-the-day&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Hour of the day&quot;,&quot;default&quot;:6,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re13-day.f01&quot;,&quot;value&quot;:&quot;0 h&quot;,&quot;alt&quot;:&quot;At 0 h the array delivers 0.00 kW, the turbine 1.57 kW and the load takes 2.55 kW. Battery: discharging 1.01 kW. Network: no exchange. State of charge 50 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;discharging 1.01 kW&quot;],[&quot;Network&quot;,&quot;no exchange&quot;],[&quot;State of charge&quot;,&quot;50 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f02&quot;,&quot;value&quot;:&quot;2 h&quot;,&quot;alt&quot;:&quot;At 2 h the array delivers 0.00 kW, the turbine 1.33 kW and the load takes 2.40 kW. Battery: discharging 1.10 kW. Network: no exchange. State of charge 43 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;discharging 1.10 kW&quot;],[&quot;Network&quot;,&quot;no exchange&quot;],[&quot;State of charge&quot;,&quot;43 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f03&quot;,&quot;value&quot;:&quot;4 h&quot;,&quot;alt&quot;:&quot;At 4 h the array delivers 0.00 kW, the turbine 0.38 kW and the load takes 2.46 kW. Battery: discharging 2.11 kW. Network: no exchange. State of charge 26 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;discharging 2.11 kW&quot;],[&quot;Network&quot;,&quot;no exchange&quot;],[&quot;State of charge&quot;,&quot;26 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f04&quot;,&quot;value&quot;:&quot;6 h&quot;,&quot;alt&quot;:&quot;At 6 h the array delivers 0.00 kW, the turbine 0.67 kW and the load takes 4.23 kW. Battery: at rest. Network: import 3.57 kW. State of charge 10 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;at rest&quot;],[&quot;Network&quot;,&quot;import 3.57 kW&quot;],[&quot;State of charge&quot;,&quot;10 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f05&quot;,&quot;value&quot;:&quot;8 h&quot;,&quot;alt&quot;:&quot;At 8 h the array delivers 2.97 kW, the turbine 0.13 kW and the load takes 6.07 kW. Battery: at rest. Network: import 3.01 kW. State of charge 10 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;at rest&quot;],[&quot;Network&quot;,&quot;import 3.01 kW&quot;],[&quot;State of charge&quot;,&quot;10 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f06&quot;,&quot;value&quot;:&quot;10 h&quot;,&quot;alt&quot;:&quot;At 10 h the array delivers 6.51 kW, the turbine 0.37 kW and the load takes 2.86 kW. Battery: charging 3.99 kW. Network: no exchange. State of charge 20 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;charging 3.99 kW&quot;],[&quot;Network&quot;,&quot;no exchange&quot;],[&quot;State of charge&quot;,&quot;20 %&quot;]]},{&quot;frame&quot;:&quot;re13-day&quot;,&quot;value&quot;:&quot;12 h&quot;,&quot;alt&quot;:&quot;At 12 h the array delivers 7.77 kW, the turbine 0.37 kW and the load takes 2.41 kW. Battery: charging 5.70 kW. Network: no exchange. State of charge 67 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;charging 5.70 kW&quot;],[&quot;Network&quot;,&quot;no exchange&quot;],[&quot;State of charge&quot;,&quot;67 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f08&quot;,&quot;value&quot;:&quot;14 h&quot;,&quot;alt&quot;:&quot;At 14 h the array delivers 6.37 kW, the turbine 0.48 kW and the load takes 2.55 kW. Battery: at rest. Network: export 4.21 kW. State of charge 90 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;at rest&quot;],[&quot;Network&quot;,&quot;export 4.21 kW&quot;],[&quot;State of charge&quot;,&quot;90 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f09&quot;,&quot;value&quot;:&quot;16 h&quot;,&quot;alt&quot;:&quot;At 16 h the array delivers 2.86 kW, the turbine 1.55 kW and the load takes 4.15 kW. Battery: at rest. Network: export 0.21 kW. State of charge 90 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;at rest&quot;],[&quot;Network&quot;,&quot;export 0.21 kW&quot;],[&quot;State of charge&quot;,&quot;90 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f10&quot;,&quot;value&quot;:&quot;18 h&quot;,&quot;alt&quot;:&quot;At 18 h the array delivers 0.00 kW, the turbine 1.02 kW and the load takes 8.40 kW. Battery: discharging 4.78 kW. Network: import 2.67 kW. State of charge 56 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;discharging 4.78 kW&quot;],[&quot;Network&quot;,&quot;import 2.67 kW&quot;],[&quot;State of charge&quot;,&quot;56 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f11&quot;,&quot;value&quot;:&quot;20 h&quot;,&quot;alt&quot;:&quot;At 20 h the array delivers 0.00 kW, the turbine 2.62 kW and the load takes 8.40 kW. Battery: at rest. Network: import 5.81 kW. State of charge 50 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;at rest&quot;],[&quot;Network&quot;,&quot;import 5.81 kW&quot;],[&quot;State of charge&quot;,&quot;50 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f12&quot;,&quot;value&quot;:&quot;22 h&quot;,&quot;alt&quot;:&quot;At 22 h the array delivers 0.00 kW, the turbine 1.58 kW and the load takes 4.15 kW. Battery: at rest. Network: import 2.59 kW. State of charge 50 %.&quot;,&quot;readouts&quot;:[[&quot;Battery&quot;,&quot;at rest&quot;],[&quot;Network&quot;,&quot;import 2.59 kW&quot;],[&quot;State of charge&quot;,&quot;50 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-day.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-day.svg" alt="Two plots over the day: above, the power of the array, the turbine and the load; below, the power of the battery and the exchange with the network, with a vertical line at one hour" loading="lazy"></picture></figure>

*Figure 3. The powers of the plant through its synthetic day. On the AIPE website the hour can be changed.*

With $$p_b$$ the power of the battery at the bus, positive on discharge, and $$\eta$$ the efficiency of the inverter, the bus and the AC side each have a balance:

$$
p_{pv} + p_w + p_b = p_{inv}
$$

$$
\eta\,p_{inv} + p_{imp} = p_{load} + p_{exp}
$$

The rule of this lesson is the simplest one. A surplus charges the battery and a deficit discharges it; only what the battery cannot take or give crosses to the network. The battery itself is the circuit of [The battery as a circuit: open-circuit voltage, resistance and state of charge](/academy/renewable-energy/battery-models-and-state-of-charge/), whose state of charge moves with the charge that passes.

At noon the array delivers 7.77 kW and the turbine 0.37 kW, and the load takes 2.41 kW. The battery charges with 5.70 kW, and nothing crosses to the network.

## The state of charge and its limits

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-soc.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-soc.svg" alt="A plot of the state of charge over the day: it falls to the lower limit by about five, stays there until nine, rises to the upper limit by about thirteen, stays there, falls to half by eighteen and stays there; the hours in which it is held are shaded" loading="lazy"></picture></figure>

*Figure 4. The state of charge through the day, and the hours in which the battery is held: full, empty, or at the reserve of the rule.*

The day must be able to repeat, so it ends where it began: at 50 %. After noon the rule therefore stops the discharge at that level. It is one rule among several: the plain rule, without that stop, would empty the battery in the evening and begin the next day at the lower limit.

A limit binds where the curve is flat. The battery is full for 3.5 h of the afternoon, and the surplus of those hours is exported. From 18 h it rests at the level of midnight, the reserve that the rule keeps, and the evening peak is imported.

Two other limits never bind on this day. The inverter carries at most 7.90 kW of its 10 kW, and the battery current stays below its limit. On this day the energy of the battery is the bottleneck, not its power.

## Self-sufficiency and self-consumption

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-shares.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-shares.svg" alt="Two stacked bars of the energy of the load: without the battery, a part straight from array and turbine and a part imported; with the battery, a third part through the battery, and less imported" loading="lazy"></picture></figure>

*Figure 5. Where the energy of the load comes from, without the battery and with it.*

Two shares describe such a day. Self-sufficiency is the share of the load that the plant covers itself. Self-consumption is the share of the generation that stays on the site, with the export referred to the DC bus:

$$
\text{self-sufficiency} = 1 - \frac{E_{imp}}{E_{load}}
$$

$$
\text{self-consumption}
$$

$$
{} = 1 - \frac{E_{exp}/\eta}{E_{pv} + E_w}
$$

The first asks how much the site still needs the network, the second how much of its own harvest it uses. A plant much larger than its load scores high on the first and low on the second.

## Worked example

The synthetic day of the course plant. Every value is assumed.

1. The array delivers 53.1 kWh and the turbine 24.1 kWh to the DC bus. The load takes 101.2 kWh.
2. Without the battery, 53.4 kWh are imported and 28.5 kWh exported. The self-sufficiency is 47.2 %.
3. With the battery, from 50 % at midnight back to 50 %, 37.3 kWh are imported and 11.1 kWh exported.
4. The self-sufficiency is then 63.1 % and the self-consumption 85.4 %.
5. The battery has moved 16.1 kWh to the load and lost 1.2 kWh on the way.

These are results of a model with assumed parameters, not a measurement.

## Try it

```sh
python labs/renewable-energy/re_hybrid_plant.py
python labs/renewable-energy/re_hybrid_plant.py --hour 19
```

The script needs only Python. It takes the plant and the day from `plant_design.py`.

Predict first: at 19 h the load is at its peak. Is the battery discharging?

## Check yourself

1. At one moment the array delivers 6 kW and the turbine 1 kW to the bus, and the battery charges with 3 kW. What power enters the inverter?
2. The inverter of question 1 has an efficiency of 98 % and the load takes 2 kW. What crosses to the network, and in which direction?
3. A site uses 80 kWh in a day and imports 30 kWh. What is its self-sufficiency?
4. Its plant generates 60 kWh at the DC bus, and 9.8 kWh are exported through an inverter of 98 %. What is its self-consumption?
5. Why does the battery of the course plant not help in the evening peak, although it was full in the afternoon?

<details markdown="1"><summary>Answers</summary>

1. 6 kW + 1 kW − 3 kW = 4 kW.
2. 0.98 × 4 kW = 3.92 kW on the AC side; 1.92 kW are exported.
3. 1 − 30/80 = 62.5 %.
4. The export is 10 kWh at the DC bus, so 1 − 10/60 = 83 %.
5. The rule discharges it into the first deficit it meets, and it must end the day at the charge it began with. By the time the peak comes it is back at that level. A better rule would wait, and for that it must know the hours ahead.

</details>

## Where AIPE uses this

No AIPE tool simulates a plant over a day yet; the lab is the reference for these numbers. Its parts are the labs of the earlier lessons, and the plant stands once in [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py).

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Variability: ramps, smoothing and curtailment](/academy/renewable-energy/variability-ramps-and-smoothing/). Next: [Energy management: a rule, and something better than a rule](/academy/renewable-energy/rule-based-and-optimal-dispatch/).
