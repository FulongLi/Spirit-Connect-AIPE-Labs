---
academic_references:
- mit-2-627-2013
- mit-ec-s07-2004
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/solar-photovoltaics/pv-modules-strings-and-partial-shading.md
concept: pv-modules-strings-and-partial-shading
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/pv-modules-strings-and-partial-shading/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_pv_string_shading.py
labs:
- labs/renewable-energy/re_pv_string_shading.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.pv
next_links:
- title: 'Maximum power point tracking: how the converter finds the point and stays
    on it'
  url: /academy/renewable-energy/maximum-power-point-tracking/
permalink: /academy/renewable-energy/pv-modules-strings-and-partial-shading/
prerequisite_links:
- title: 'Solar PV fundamentals: from photons to the maximum power point'
  url: /academy/renewable-energy/solar-pv-fundamentals/
- title: Diodes and transistors as switches
  url: /academy/foundations/diodes-and-transistors-as-switches/
render_with_liquid: false
source_path: curriculum/renewable-energy/solar-photovoltaics/pv-modules-strings-and-partial-shading.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: db3bcba1294bad14a48e477d80c512d7adf8e2592c7a3b74df7f5a03cba455fd
title: Modules, strings and shade
track: solar-photovoltaics
translation_status: original
translations:
  en: /academy/renewable-energy/pv-modules-strings-and-partial-shading/
  zh: /academy/renewable-energy/pv-modules-strings-and-partial-shading-zh/
zh_url: /academy/renewable-energy/pv-modules-strings-and-partial-shading-zh/
---

> Module: `re.pv` · Solar PV fundamentals, lesson 2 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/renewable-energy/re_pv_string_shading.py`

One module gives a few tens of volts, and a converter on an 800 V bus wants hundreds. Modules are therefore wired into strings, and a string is only as good as the current its weakest module can carry.

## What you will be able to do

- Build the curve of a string and of an array from the curve of a module, and check the string against the voltage of its converter, cold and hot.
- Predict the curve of a string with one shaded module, with and without bypass diodes, and its two maxima.
- Estimate what the mismatch costs and what a shaded cell has to stand.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re02-string.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re02-string.svg" alt="A circuit: three photovoltaic modules in series between a positive and a negative terminal, a diode across each module; the middle module is highlighted as shaded and the current path runs through its diode" loading="lazy"></picture></figure>

*Figure 1. Three of the 18 modules of a string, each with its bypass diode; the middle one is shaded.*

In a string every module carries the same current. The module is the one of [Solar PV fundamentals](/academy/renewable-energy/solar-pv-fundamentals/): a current source set by the light, with a diode beside it. A module in shade has a smaller source, and that is the whole difficulty.

The bypass diode is a diode as in [Diodes and transistors as switches](/academy/foundations/diodes-and-transistors-as-switches/), wired against the module's own voltage. While the module delivers, the diode blocks. When the string forces more current through the module than its light supplies, the diode conducts and the current steps over the module.

## Series adds voltage, parallel adds current

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re02-curves.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re02-curves.svg" alt="Three curves of current against voltage: a narrow one for the module, one eighteen times as wide for the string, and one of the same width and twice the height for the array" loading="lazy"></picture></figure>

*Figure 2. Current against voltage of the module, the string and the array at standard test conditions.*

With $$N_s$$ equal modules in series and $$N_p$$ equal strings in parallel, the curve of the module is stretched along both axes:

$$
V_{array} = N_s\,V_{module}, \qquad I_{array} = N_p\,I_{module}, \qquad P_{array} = N_s\,N_p\,P_{module}
$$

The shape stays, and so does the fill factor. This holds only while all modules are alike and equally lit; the rest of the lesson is about what happens when they are not.

## The voltage window: cold and hot

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re02-window.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re02-window.svg" alt="Two falling straight lines against cell temperature, the open-circuit voltage of the string and below it the voltage at the maximum power point, both under a dashed line for the DC bus" loading="lazy"></picture></figure>

*Figure 3. Voltages of the string against cell temperature; the dashed line is the DC bus.*

The voltage of a cell falls as it warms, so the string has its highest voltage on a cold, bright morning with no load: the open-circuit voltage $$V_{oc}$$ at the coldest cell temperature. The boost converter of the plant can only step up, so this voltage must stay below the bus voltage $$V_{bus}$$:

$$
N_s\,V_{oc,module}(T_{cold}) < V_{bus}
$$

At the hot end the voltage is lowest and the duty cycle of the converter highest. At the warmest cell of the synthetic day the maximum power point has fallen to 478 V, the dot in the figure.

## A shaded module becomes a load

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re02-reverse.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re02-reverse.svg" alt="A curve of the voltage of the shaded module against the current pushed through it: positive up to its own photocurrent, then falling steeply below zero; with a bypass diode it stays at zero" loading="lazy"></picture></figure>

*Figure 4. Voltage of the shaded module against the current the string pushes through it.*

Up to its own photocurrent the shaded module delivers. Beyond it the surplus current can only pass through the leakage path of the cells, the shunt resistance of the model, and that takes a negative voltage: the module takes power from its neighbours and turns it into heat. The model has no reverse breakdown and its shunt resistance is assumed, so the reverse voltages drawn here are those of the model, not of a real cell.

The same happens inside a module. One cell at half light among fully lit cells, at the string current, stands −19.0 V and turns 157 W into heat in this model, where a lit cell delivers 4.1 W. The exact figure follows from the assumed shunt resistance; the order of magnitude is the point.

That is a hot spot, and it is why modules in use carry several bypass diodes, each across a group of cells.

## The string with and without diodes

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re02-iv-shade.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re02-iv-shade.svg" alt="Three curves of string current against voltage: the unshaded string, the string without diodes at about half the current, and the string with diodes, which follows the unshaded curve at low voltage and steps down at high voltage" loading="lazy"></picture></figure>

*Figure 5. Current of the string against its voltage with one module at half light.*

Without diodes the shaded module throttles the whole string towards its own current. With diodes the curve has a step. At low voltage the diode conducts and the other modules work at their full current; at high voltage the shaded module takes part and limits the current.

## Two maxima

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re02-power&quot;,&quot;id&quot;:&quot;shade&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Irradiance on the shaded module&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re02-power.f01&quot;,&quot;value&quot;:&quot;0 W/m²&quot;,&quot;alt&quot;:&quot;With 0 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and there is no second maximum. Without bypass diodes the string would give 0.33 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;none&quot;]]},{&quot;frame&quot;:&quot;re02-power.f02&quot;,&quot;value&quot;:&quot;100 W/m²&quot;,&quot;alt&quot;:&quot;With 100 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and there is no second maximum. Without bypass diodes the string would give 0.67 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;none&quot;]]},{&quot;frame&quot;:&quot;re02-power.f03&quot;,&quot;value&quot;:&quot;200 W/m²&quot;,&quot;alt&quot;:&quot;With 200 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and there is no second maximum. Without bypass diodes the string would give 1.12 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;none&quot;]]},{&quot;frame&quot;:&quot;re02-power.f04&quot;,&quot;value&quot;:&quot;300 W/m²&quot;,&quot;alt&quot;:&quot;With 300 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and a second maximum stands at 1.66 kW at 632 V. Without bypass diodes the string would give 1.66 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;1.66 kW at 632 V&quot;]]},{&quot;frame&quot;:&quot;re02-power.f05&quot;,&quot;value&quot;:&quot;400 W/m²&quot;,&quot;alt&quot;:&quot;With 400 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and a second maximum stands at 2.20 kW at 624 V. Without bypass diodes the string would give 2.20 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;2.20 kW at 624 V&quot;]]},{&quot;frame&quot;:&quot;re02-power&quot;,&quot;value&quot;:&quot;500 W/m²&quot;,&quot;alt&quot;:&quot;With 500 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and a second maximum stands at 2.71 kW at 614 V. Without bypass diodes the string would give 2.71 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;2.71 kW at 614 V&quot;]]},{&quot;frame&quot;:&quot;re02-power.f07&quot;,&quot;value&quot;:&quot;600 W/m²&quot;,&quot;alt&quot;:&quot;With 600 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and a second maximum stands at 3.20 kW at 602 V. Without bypass diodes the string would give 3.20 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;3.20 kW at 602 V&quot;]]},{&quot;frame&quot;:&quot;re02-power.f08&quot;,&quot;value&quot;:&quot;700 W/m²&quot;,&quot;alt&quot;:&quot;With 700 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and a second maximum stands at 3.65 kW at 589 V. Without bypass diodes the string would give 3.65 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;3.65 kW at 589 V&quot;]]},{&quot;frame&quot;:&quot;re02-power.f09&quot;,&quot;value&quot;:&quot;800 W/m²&quot;,&quot;alt&quot;:&quot;With 800 W/m² on the shaded module the largest maximum of the string is 4.17 kW at 504 V, and a second maximum stands at 4.04 kW at 571 V. Without bypass diodes the string would give 4.04 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.17 kW at 504 V&quot;],[&quot;Second maximum&quot;,&quot;4.04 kW at 571 V&quot;]]},{&quot;frame&quot;:&quot;re02-power.f10&quot;,&quot;value&quot;:&quot;900 W/m²&quot;,&quot;alt&quot;:&quot;With 900 W/m² on the shaded module the largest maximum of the string is 4.34 kW at 546 V, and a second maximum stands at 4.17 kW at 504 V. Without bypass diodes the string would give 4.34 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.34 kW at 546 V&quot;],[&quot;Second maximum&quot;,&quot;4.17 kW at 504 V&quot;]]},{&quot;frame&quot;:&quot;re02-power.f11&quot;,&quot;value&quot;:&quot;1000 W/m²&quot;,&quot;alt&quot;:&quot;With 1000 W/m² on the shaded module the largest maximum of the string is 4.42 kW at 533 V, and there is no second maximum. Without bypass diodes the string would give 4.42 kW at most.&quot;,&quot;readouts&quot;:[[&quot;Largest maximum&quot;,&quot;4.42 kW at 533 V&quot;],[&quot;Second maximum&quot;,&quot;none&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re02-power.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re02-power.svg" alt="A plot of string power against voltage: a dashed curve with one maximum for the unshaded string, and a solid curve with a maximum near 500 volts and a second, lower one at a higher voltage" loading="lazy"></picture></figure>

*Figure 6. Power of the string against its voltage with one shaded module. On the AIPE website the irradiance on the shaded module can be changed.*

A step in the current can give the power curve two maxima. At the left one the shaded module is bypassed and contributes nothing; at the right one it contributes and holds the others back. Which is higher depends on how deep the shade is, and a tracker that climbs the nearest hill can settle on the lower one.

The mismatch loss is counted against what the modules could give if each worked at its own maximum, which is less than the unshaded string gives.

## Worked example

The array of the course plant, all cells at standard test conditions unless said. Every value is assumed.

1. One module gives 245.6 W. 18 in series give 4.42 kW at 533 V, and two such strings 8.84 kW.
2. At a cell temperature of −10 °C the open-circuit voltage of the string is 749 V, below the 800 V bus.
3. One module at 500 W/m², with bypass diodes: the largest maximum is 4.17 kW, and there is a second one of 2.71 kW. Without diodes only that second maximum is left.
4. Each at its own maximum, the 18 modules could give 4.30 kW. Against that the string loses 0.12 kW to mismatch with diodes and 1.59 kW without.
5. One cell at that shade in an otherwise lit module turns 157 W into heat in this model.

These are results of a model with assumed parameters, not a measurement.

## Try it

```sh
python labs/renewable-energy/re_pv_string_shading.py
python labs/renewable-energy/re_pv_string_shading.py --shade 0
python labs/renewable-energy/re_pv_string_shading.py --shade 900
```

The script needs only Python. It takes the module from `pv_model.py` and the string, the bus and the day from `plant_design.py`.

Predict first: the shaded module receives 900 W/m² instead of 500 W/m². Is the largest maximum still the one at which the module is bypassed?

## Check yourself

1. A module has an open-circuit voltage of 40 V and a short-circuit current of 10 A. What do 12 in series give, and 3 such strings in parallel?
2. The module of the plant has 41.6 V on open circuit at −10 °C. Would a string of 19 stay below the 800 V bus, and one of 20?
3. A string carries 8 A. One module is shaded so that its photocurrent is 3 A. What happens to it with a bypass diode, and without?
4. Why does the power curve of a string with one shaded module have two maxima?
5. A string of 18 has one module in deep shade. How much of its unshaded power can it still deliver with ideal bypass diodes?

<details markdown="1"><summary>Answers</summary>

1. 12 × 40 V = 480 V at 10 A; three strings give 480 V at 30 A.
2. 19 × 41.6 V = 790 V: below the bus, with almost no margin. 20 × 41.6 V = 832 V: above it.
3. With a diode the surplus of 5 A flows through the diode and the module's voltage is near zero. Without it the module is forced into reverse voltage and heats.
4. Below the step of the current curve the shaded module is bypassed, above it the module limits the current. Power is voltage times current, so each part has its own maximum.
5. 17 of 18 modules work at their own maximum: 17/18 = 94 %.

</details>

## Where AIPE uses this

No AIPE tool models a shaded string yet; the lab is the reference for these numbers. It stands on the module model of the reference lesson, [`pv_model.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/pv_model.py), and solves the same equation for the voltage at a given current, which is what a series connection needs.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 2.627 — Fundamentals of Photovoltaics (Fall 2013), https://ocw.mit.edu/courses/2-627-fundamentals-of-photovoltaics-fall-2013/
- MIT EC.S07 — Photovoltaic Solar Energy Systems (Fall 2004), https://ocw.mit.edu/courses/ec-s07-photovoltaic-solar-energy-systems-fall-2004/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Energy, power and efficiency: counting what a source delivers](/academy/renewable-energy/energy-power-and-conversion-efficiency/). Next: [Maximum power point tracking: how the converter finds the point and stays on it](/academy/renewable-energy/maximum-power-point-tracking/). This lesson builds on [Solar PV fundamentals](/academy/renewable-energy/solar-pv-fundamentals/).
