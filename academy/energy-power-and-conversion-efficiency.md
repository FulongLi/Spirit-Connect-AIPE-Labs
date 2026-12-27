---
academic_references:
- mit-22-081j-2010
- mit-8-21-2009
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/energy-conversion/energy-power-and-conversion-efficiency.md
concept: energy-power-and-conversion-efficiency
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/energy-power-and-conversion-efficiency/
estimated_time: 40
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_energy_and_efficiency.py
labs:
- labs/renewable-energy/re_energy_and_efficiency.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: beginner
math: true
module: re.conversion
next_links:
- title: Modules, strings and shade
  url: /academy/renewable-energy/pv-modules-strings-and-partial-shading/
permalink: /academy/renewable-energy/energy-power-and-conversion-efficiency/
prerequisite_links:
- title: Quantities, units and engineering estimation
  url: /academy/foundations/quantities-units-and-estimation/
- title: Rates, areas and first-order equations
  url: /academy/foundations/rates-areas-and-first-order-equations/
render_with_liquid: false
source_path: curriculum/renewable-energy/energy-conversion/energy-power-and-conversion-efficiency.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: 9e88eee9b2059cf20d180b30b1c07b749b03e422854679bf89b29de4c1c8edfd
title: 'Energy, power and efficiency: counting what a source delivers'
track: energy-conversion
translation_status: original
translations:
  en: /academy/renewable-energy/energy-power-and-conversion-efficiency/
  zh: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
zh_url: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
---

> Module: `re.conversion` · Energy conversion fundamentals, lesson 1 · Level: beginner · Suggested time: 40 minutes · Lab: `labs/renewable-energy/re_energy_and_efficiency.py`

A solar array and a wind turbine are bought by their rated power, but a site lives on energy, hour after hour. This lesson gives the numbers that lead from one to the other: the energy of a day, the capacity factor and the efficiency of a chain of conversions.

## What you will be able to do

- Compute the energy of a day from a power curve, and from it the full-load hours and the capacity factor of a source.
- Estimate what sunlight and wind offer per square metre.
- Multiply the efficiencies along a conversion chain and find its weakest link.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-plant.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-plant.svg" alt="A single-line diagram: a photovoltaic array, a battery and a wind turbine each stand behind a converter on a common DC bus; below the bus an inverter leads to an AC bus with the site load and the network" loading="lazy"></picture></figure>

*Figure 1. The course plant: array, battery and wind turbine on one DC bus, and one inverter to the network.*

Every lesson of this course computes with this one plant. A photovoltaic array, a battery and a small wind turbine each feed a common DC bus through a converter of their own, and one inverter joins the bus to the network and to the load of the site.

All its parameters are representative and assumed: they describe no product and no site. Time comes from one synthetic day. Irradiance, wind speed and load are formulas of the hour, written in the design file of the plant, and no measured series stands behind them.

## Power is a rate, energy is its area

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re01-day&quot;,&quot;id&quot;:&quot;hour&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Hour of the day&quot;,&quot;default&quot;:11,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re01-day.f01&quot;,&quot;value&quot;:&quot;2 h&quot;,&quot;alt&quot;:&quot;At 2 h the array delivers 0.00 kW, the turbine 1.33 kW and the load takes 2.40 kW. Since midnight the array has gathered 0.0 kWh, the turbine 3.5 kWh, and the load has taken 4.9 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;0.0 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;3.5 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;4.9 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f02&quot;,&quot;value&quot;:&quot;4 h&quot;,&quot;alt&quot;:&quot;At 4 h the array delivers 0.00 kW, the turbine 0.38 kW and the load takes 2.46 kW. Since midnight the array has gathered 0.0 kWh, the turbine 5.0 kWh, and the load has taken 9.7 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;0.0 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;5.0 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;9.7 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f03&quot;,&quot;value&quot;:&quot;6 h&quot;,&quot;alt&quot;:&quot;At 6 h the array delivers 0.00 kW, the turbine 0.67 kW and the load takes 4.23 kW. Since midnight the array has gathered 0.0 kWh, the turbine 6.1 kWh, and the load has taken 15.6 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;0.0 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;6.1 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;15.6 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f04&quot;,&quot;value&quot;:&quot;8 h&quot;,&quot;alt&quot;:&quot;At 8 h the array delivers 2.97 kW, the turbine 0.13 kW and the load takes 6.07 kW. Since midnight the array has gathered 2.0 kWh, the turbine 6.9 kWh, and the load has taken 26.8 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;2.0 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;6.9 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;26.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f05&quot;,&quot;value&quot;:&quot;10 h&quot;,&quot;alt&quot;:&quot;At 10 h the array delivers 6.51 kW, the turbine 0.37 kW and the load takes 2.86 kW. Since midnight the array has gathered 11.3 kWh, the turbine 7.2 kWh, and the load has taken 35.9 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;11.3 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;7.2 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;35.9 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f06&quot;,&quot;value&quot;:&quot;12 h&quot;,&quot;alt&quot;:&quot;At 12 h the array delivers 7.77 kW, the turbine 0.37 kW and the load takes 2.41 kW. Since midnight the array has gathered 25.8 kWh, the turbine 8.2 kWh, and the load has taken 40.9 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;25.8 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;8.2 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;40.9 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f07&quot;,&quot;value&quot;:&quot;14 h&quot;,&quot;alt&quot;:&quot;At 14 h the array delivers 6.37 kW, the turbine 0.48 kW and the load takes 2.55 kW. Since midnight the array has gathered 40.6 kWh, the turbine 8.8 kWh, and the load has taken 45.8 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;40.6 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;8.8 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;45.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f08&quot;,&quot;value&quot;:&quot;16 h&quot;,&quot;alt&quot;:&quot;At 16 h the array delivers 2.86 kW, the turbine 1.55 kW and the load takes 4.15 kW. Since midnight the array has gathered 50.5 kWh, the turbine 10.9 kWh, and the load has taken 51.8 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;50.5 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;10.9 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;51.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f09&quot;,&quot;value&quot;:&quot;18 h&quot;,&quot;alt&quot;:&quot;At 18 h the array delivers 0.00 kW, the turbine 1.02 kW and the load takes 8.40 kW. Since midnight the array has gathered 53.1 kWh, the turbine 13.4 kWh, and the load has taken 63.7 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;53.1 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;13.4 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;63.7 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f10&quot;,&quot;value&quot;:&quot;20 h&quot;,&quot;alt&quot;:&quot;At 20 h the array delivers 0.00 kW, the turbine 2.62 kW and the load takes 8.40 kW. Since midnight the array has gathered 53.1 kWh, the turbine 16.6 kWh, and the load has taken 81.8 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;53.1 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;16.6 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;81.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f11&quot;,&quot;value&quot;:&quot;22 h&quot;,&quot;alt&quot;:&quot;At 22 h the array delivers 0.00 kW, the turbine 1.58 kW and the load takes 4.15 kW. Since midnight the array has gathered 53.1 kWh, the turbine 21.4 kWh, and the load has taken 94.8 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;53.1 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;21.4 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;94.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day&quot;,&quot;value&quot;:&quot;24 h&quot;,&quot;alt&quot;:&quot;At 24 h the array delivers 0.00 kW, the turbine 1.57 kW and the load takes 2.55 kW. Since midnight the array has gathered 53.1 kWh, the turbine 24.1 kWh, and the load has taken 101.2 kWh.&quot;,&quot;readouts&quot;:[[&quot;Array, energy so far&quot;,&quot;53.1 kWh&quot;],[&quot;Turbine, energy so far&quot;,&quot;24.1 kWh&quot;],[&quot;Load, energy so far&quot;,&quot;101.2 kWh&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-day.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-day.svg" alt="A plot over 24 hours with three curves: the array peaks at noon, the turbine wanders at a low level, the load has a small bump in the morning and a large one in the evening; the areas under the array and turbine curves are shaded" loading="lazy"></picture></figure>

*Figure 2. Power of array, turbine and load over the synthetic day, and the energy gathered so far. On the AIPE website the hour can be changed.*

Power $$P$$ says how fast energy is delivered, in watts. Energy $$E$$ is what has been delivered, in watt-hours: one kilowatt held for one hour is one kilowatt-hour (kWh). On a plot of power against time, energy is the area under the curve:

$$
E = \int_0^{T} P(t)\,dt \approx \sum_k P_k\,\Delta t
$$

Here $$T$$ is the period counted, one day. The lab adds the samples $$P_k$$ of the day, one every quarter of an hour ($$\Delta t$$), which is the sum of [Rates, areas and first-order equations](/academy/foundations/rates-areas-and-first-order-equations/).

The curves show why the two quantities must be kept apart. The array reaches by far the highest power of the two sources for a few hours, yet the load takes the largest area, because it never stops.

## Full-load hours and capacity factor

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-full-load.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-full-load.svg" alt="Two plots over 24 hours: the power curve of the array and of the turbine, each with a rectangle at the height of the rating that has the same area as the curve" loading="lazy"></picture></figure>

*Figure 3. Each rectangle stands at the rated power and holds the energy of the day.*

A source rarely runs at its rating $$P_{rated}$$. Its full-load hours $$t_{FL}$$ say how long it would have to run at the rating to deliver the same energy, and the capacity factor $$CF$$ is that time as a share of the period $$T$$:

$$
t_{FL} = \frac{E}{P_{rated}}, \qquad CF = \frac{E}{P_{rated}\,T}
$$

A capacity factor belongs to a source at a site over a period, not to the machine alone: the sun sets and the wind drops, whatever the hardware could do. Even at noon the array stays below its rating, which holds for cool cells, and the energy is counted at the DC bus, behind its converter.

One synthetic day shows the idea. The value of a year needs the sun and the wind of a year.

## What the resource offers

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-resource.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-resource.svg" alt="A curve of the power of the wind per square metre against wind speed, rising ever more steeply, and a dashed horizontal line for sunlight at noon, which the curve crosses near twelve metres per second" loading="lazy"></picture></figure>

*Figure 4. Power per square metre: wind against its speed, and sunlight at noon.*

Sunlight arrives as a power per area, the irradiance $$G$$. On a clear day at noon it is about 1000 W/m² on a surface that faces the sun. Moving air of density $$\rho$$ and speed $$v$$ carries its kinetic energy through every square metre it crosses:

$$
p_{wind} = \tfrac{1}{2}\,\rho\,v^3
$$

The cube rules everything in wind power: a wind twice as fast carries eight times the power. At 6 m/s, the mean speed of the site, a square metre of wind carries 132 W, far less than full sunlight, but it may do so at night as well. The mean power of a wind that varies is higher than that, because the cube weighs the windy hours most.

## A chain multiplies

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-chain.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-chain.svg" alt="Two groups of horizontal bars that shrink from link to link: from the wind to the network the bars fall to well under half after the rotor; from the array terminals to the network they stay close to full length" loading="lazy"></picture></figure>

*Figure 5. What is left after each link of a chain, as a share of what entered it.*

No converter passes on all it receives. Its efficiency $$\eta$$ is the power it delivers over the power it takes, and along a chain the efficiencies multiply:

$$
\eta = \eta_1\,\eta_2 \cdots \eta_n
$$

A chain is therefore never better than its weakest link. From the wind to the network that link is the rotor, which takes less than half of the power of the wind that meets it. That is physics more than workmanship: the air must still flow away behind the rotor, so no rotor can take it all.

The electronic links lose a few per cent each.

## Worked example

The course plant on its synthetic day. Every value is assumed.

1. The array is rated 8.84 kW and delivers 53.1 kWh to the DC bus: 6.0 h at full load, a capacity factor of 25.0 %.
2. The turbine is rated 5 kW and delivers 24.1 kWh: 4.8 h at full load, a capacity factor of 20.1 %.
3. The load takes 101.2 kWh. The two sources together deliver 77.2 kWh to the DC bus, which is 76.3 % of it before the loss of the inverter, and not at the hours at which the load asks for it.
4. From the wind to the network: 0.42 for the rotor, 0.90 for generator and rectifier and 0.988 for the inverter multiply to 0.373.

These are calculations on an assumed plant and a synthetic day, not a measurement.

## Try it

```sh
python labs/renewable-energy/re_energy_and_efficiency.py
python labs/renewable-energy/re_energy_and_efficiency.py --hour 12
python labs/renewable-energy/re_energy_and_efficiency.py --wind-speed 6
```

The script needs only Python. It takes every parameter from [the design file of the plant](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py), which prints the whole design when it is run.

Predict first: by noon, has the load taken half of the energy of its day?

## Check yourself

1. An array rated 3 kW delivers 12 kWh in a day. What are its full-load hours and its capacity factor for that day?
2. The wind rises from 5 m/s to 10 m/s. By which factor does its power per square metre grow?
3. Three links have the efficiencies 0.95, 0.90 and 0.60. What is the efficiency of the chain, and which link is worth improving first?
4. A load takes a steady 2 kW all day. A source delivers 48 kWh that day, all of it around noon. Does the source cover the load?
5. Why is the capacity factor of an array far below one even with perfect hardware?

<details markdown="1"><summary>Answers</summary>

1. 12 kWh/3 kW = 4 h at full load; 4 h/24 h = 16.7 %.
2. By 2 × 2 × 2 = 8: the power goes with the cube of the speed.
3. 0.95 × 0.90 × 0.60 = 0.513. The link of 0.60: the chain cannot be better than it.
4. In energy yes: 2 kW × 24 h = 48 kWh. In power no: without a store the load has nothing at night, and the source has a surplus at noon.
5. The rating holds for full sunlight on the array. At night there is none, and in the morning, in the evening and under cloud there is less.

</details>

## Where AIPE uses this

No AIPE tool computes the energy balance of a day yet; the lab is the reference for these numbers. What it takes from elsewhere is the plant: [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py) holds every parameter of the course plant once, and the inverter in it is the 10 kW inverter of the power-electronics lessons, beginning with [From DC to three-phase AC: the two-level bridge](/academy/power-electronics/two-level-inverter-switching-states/).

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 8.21 — The Physics of Energy (Fall 2009), https://ocw.mit.edu/courses/8-21-the-physics-of-energy-fall-2009/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Next: [Modules, strings and shade](/academy/renewable-energy/pv-modules-strings-and-partial-shading/).
