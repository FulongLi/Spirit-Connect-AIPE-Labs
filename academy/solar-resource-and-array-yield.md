---
academic_references:
- mit-2-627-2013
- mit-ec-s07-2004
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/solar-photovoltaics/solar-resource-and-array-yield.md
concept: solar-resource-and-array-yield
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/solar-resource-and-array-yield/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_array_yield.py
labs:
- labs/renewable-energy/re_array_yield.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.pv-systems
next_links:
- title: 'From array to grid: system architectures and the DC link'
  url: /academy/renewable-energy/pv-inverter-architectures/
permalink: /academy/renewable-energy/solar-resource-and-array-yield/
prerequisite_links:
- title: Modules, strings and shade
  url: /academy/renewable-energy/pv-modules-strings-and-partial-shading/
- title: 'Energy, power and efficiency: counting what a source delivers'
  url: /academy/renewable-energy/energy-power-and-conversion-efficiency/
render_with_liquid: false
source_path: curriculum/renewable-energy/solar-photovoltaics/solar-resource-and-array-yield.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: 3a10c90608c756393ac1a4c8c4f6fd9857bb0e9655b2a8ed1cfb312d6a185d9a
title: 'Sun on the array: resource, temperature and yield'
track: solar-photovoltaics
translation_status: original
translations:
  en: /academy/renewable-energy/solar-resource-and-array-yield/
  zh: /academy/renewable-energy/solar-resource-and-array-yield-zh/
zh_url: /academy/renewable-energy/solar-resource-and-array-yield-zh/
---

> Module: `re.pv-systems` · PV systems, inverters and grid interfaces, lesson 1 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/renewable-energy/re_array_yield.py`

The rating of an array says what it gives in standard sunlight on a cool cell. A day offers neither for long, and this lesson counts what a day does give: the sun it brings, what warm cells and the converter take, and one ratio that sums it up.

## What you will be able to do

- Say what tilt, orientation and season change in the irradiance an array receives.
- Compute the energy of a day from an irradiance curve and the rating of an array, in peak-sun hours.
- Correct for cell temperature and the losses on the way with the performance ratio, and say what a real yield estimate needs that a synthetic day does not have.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-yield.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-yield.svg" alt="Five horizontal bars that shrink from top to bottom: the energy at the rating for the sun of the day, with cool cells, at the array terminals with warm cells, at the DC bus and at the network" loading="lazy"></picture></figure>

*Figure 1. The energy of the array on the synthetic day, from what its rating would give down to the network.*

The top bar is a reference, not a quantity that exists anywhere: the rating of the array times the sun of the day. Each bar below it is what is left after one more thing has been taken into account. The largest step is the temperature of the cells.

Every number comes from the course plant and its synthetic day. The irradiance is a formula of the hour in the plane of the array, with no site, no date and no measured series behind it, and every parameter is assumed.

## The plane and the sun

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-angle.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-angle.svg" alt="A curve of the share of a direct beam that a plane receives against the angle between beam and normal: it starts at 100 per cent, falls slowly and then faster, and reaches zero at 90 degrees" loading="lazy"></picture></figure>

*Figure 2. Share of a direct beam that a plane receives, against the angle of incidence.*

A beam of irradiance $$G_{beam}$$ that meets a plane at the angle $$\theta$$ from its normal is spread over a larger area:

$$
G_{plane} = G_{beam}\,\cos\theta
$$

At 30° the plane still receives 86.6 % of the beam, at 60° only 50.0 %. Tilt and orientation decide how $$\theta$$ runs through the day and the year. A steep array faces the low sun of winter, a flat one the high sun of summer; an array turned east gives its most in the morning.

The season does two more things: it sets the length of the day, and a low sun sends its light through more air. Light scattered by sky and cloud arrives from all directions, so even a plane turned away from the sun receives some.

## Peak-sun hours

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-sun.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-sun.svg" alt="A plot over 24 hours of the irradiance in the plane of the array, rising from six to 1000 watts per square metre at noon and falling to zero at eighteen, with a rectangle of the same area at 1000 watts per square metre" loading="lazy"></picture></figure>

*Figure 3. The irradiance of the synthetic day and the rectangle of equal area at standard irradiance.*

The sun of a day is the area under its irradiance curve, the irradiation $$H$$ in kWh/m². Divided by the standard irradiance $$G_{STC}$$ of 1000 W/m², it is a time: the hours of standard sun that would bring the same energy. An array of the rating $$P_{rated}$$, which is its power at exactly that irradiance, would then deliver

$$
E_{ref} = P_{rated}\,\frac{H}{G_{STC}}
$$

This is the full-load reasoning of [Energy, power and efficiency](/academy/renewable-energy/energy-power-and-conversion-efficiency/), applied to the sun instead of the source.

## Warm cells

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-temperature.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-temperature.svg" alt="A plot over 24 hours of two temperatures: the ambient temperature, swinging gently, and the cell temperature, equal to it at night and far above it by day" loading="lazy"></picture></figure>

*Figure 4. Ambient and cell temperature over the synthetic day.*

A cell in the sun turns most of the light it absorbs into heat. In the plant its temperature is taken as the ambient temperature $$T_a$$ plus a rise in proportion to the irradiance:

$$
T_{cell} = T_a + c\,G
$$

with $$c$$ such that 1000 W/m² warm the cell by 30 K. The voltage of a warm cell is lower, as [Modules, strings and shade](/academy/renewable-energy/pv-modules-strings-and-partial-shading/) showed for the string, and the power of this array falls by 0.41 % for every kelvin. The array is at its warmest just when the sun is strongest.

## The performance ratio

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re04-cloud&quot;,&quot;id&quot;:&quot;cloud-share&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Share of the irradiance the cloud lets through&quot;,&quot;default&quot;:9,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re04-cloud.f01&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 10 % of the irradiance through, the day brings 5.57 kWh/m² and the array delivers 44.2 kWh to the DC bus, a performance ratio of 0.899.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;5.57 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;44.2 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.899&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f02&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 20 % of the irradiance through, the day brings 5.69 kWh/m² and the array delivers 45.3 kWh to the DC bus, a performance ratio of 0.900.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;5.69 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;45.3 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.900&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f03&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 30 % of the irradiance through, the day brings 5.81 kWh/m² and the array delivers 46.3 kWh to the DC bus, a performance ratio of 0.901.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;5.81 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;46.3 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.901&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f04&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 40 % of the irradiance through, the day brings 5.94 kWh/m² and the array delivers 47.3 kWh to the DC bus, a performance ratio of 0.902.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;5.94 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;47.3 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.902&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f05&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 50 % of the irradiance through, the day brings 6.06 kWh/m² and the array delivers 48.4 kWh to the DC bus, a performance ratio of 0.903.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;6.06 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;48.4 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.903&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f06&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 60 % of the irradiance through, the day brings 6.18 kWh/m² and the array delivers 49.4 kWh to the DC bus, a performance ratio of 0.903.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;6.18 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;49.4 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.903&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f07&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 70 % of the irradiance through, the day brings 6.31 kWh/m² and the array delivers 50.3 kWh to the DC bus, a performance ratio of 0.903.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;6.31 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;50.3 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.903&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f08&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 80 % of the irradiance through, the day brings 6.43 kWh/m² and the array delivers 51.3 kWh to the DC bus, a performance ratio of 0.902.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;6.43 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;51.3 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.902&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f09&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 90 % of the irradiance through, the day brings 6.55 kWh/m² and the array delivers 52.2 kWh to the DC bus, a performance ratio of 0.901.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;6.55 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;52.2 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.901&quot;]]},{&quot;frame&quot;:&quot;re04-cloud&quot;,&quot;value&quot;:&quot;100 %&quot;,&quot;alt&quot;:&quot;With a cloud that lets 100 % of the irradiance through, the day brings 6.68 kWh/m² and the array delivers 53.1 kWh to the DC bus, a performance ratio of 0.899.&quot;,&quot;readouts&quot;:[[&quot;Sun of the day&quot;,&quot;6.68 kWh/m²&quot;],[&quot;Energy at the DC bus&quot;,&quot;53.1 kWh&quot;],[&quot;Performance ratio&quot;,&quot;0.899&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-cloud.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-cloud.svg" alt="A plot over 24 hours of the power of the array at the DC bus under a dashed curve of what its rating would give; a band between thirteen and half past fourteen marks a cloud" loading="lazy"></picture></figure>

*Figure 5. Power at the DC bus against what the rating would give. On the AIPE website the share of the irradiance that the cloud lets through can be changed.*

The performance ratio $$PR$$ compares what was delivered with the reference. Here both are taken at the DC bus:

$$
PR = \frac{E}{E_{ref}}
$$

It leaves the sun out and keeps what the system does with it, so it hardly moves when a cloud takes part of the day away. A yield estimate for a real array needs more than this day has: irradiance measured over years at the site, in the plane or converted to it, with its spectrum and its scattered share; reflection at flat angles, dirt, shade and wiring; and the ageing of the modules.

## Worked example

The array of the course plant on its synthetic day. Every value is assumed.

1. The irradiance of the day adds up to 6.68 kWh/m²: 6.68 h of standard sun. At its rating of 8.84 kW the array would give 59.0 kWh.
2. The warmest cell reaches 50.2 °C in air of 20.6 °C, and the array then gives 88.4 % of its rating, the slightly weaker light of that hour included.
3. Over the day the warm cells take 4.2 kWh and the weak light of morning and evening 0.7 kWh: 54.2 kWh at the array terminals.
4. The converter passes 98 % of it, 53.1 kWh at the DC bus. The performance ratio is 0.90.
5. With the cloud of the design, which lets 35 % through, the day gives 46.8 kWh.

These are calculations on an assumed array and a synthetic day, not a measurement.

## Try it

```sh
python labs/renewable-energy/re_array_yield.py
python labs/renewable-energy/re_array_yield.py --cloud-share 0.35
python labs/renewable-energy/re_array_yield.py --cloud-share 0.1
```

The script needs only Python. It takes the array, the law of the cell temperature and the day from `plant_design.py`.

Predict first: the cloud lets only a tenth of the irradiance through. Does the performance ratio of the day fall with the energy?

## Check yourself

1. A day brings 5.2 kWh/m² to an array rated 4 kW with a performance ratio of 0.85. Which energy does it deliver?
2. The air is at 30 °C and the irradiance is 800 W/m². How warm is a cell that rises by 30 K per 1000 W/m²?
3. The power of that array falls by 0.4 % per kelvin. How much lower is it at that cell temperature than at 25 °C?
4. A direct beam meets a plane at 45° from its normal. Which share of the beam does the plane receive?
5. Why may the energy of the synthetic day not be multiplied by 365 to estimate a year?

<details markdown="1"><summary>Answers</summary>

1. 5.2 h × 4 kW × 0.85 = 17.7 kWh.
2. 30 °C + 0.8 × 30 K = 54 °C.
3. 54 °C − 25 °C = 29 K, and 29 × 0.4 % = 11.6 %.
4. The cosine of 45°, 70.7 %.
5. The day is one clear day of a made-up shape. A year has short and long days, a low and a high sun, cloud and cold, and none of that is in one day.

</details>

## Where AIPE uses this

No AIPE tool estimates a yield yet; the lab is the reference for these numbers. It takes the day and the temperature law from [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py), so that every later lesson of the course counts the same energy for the same day.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 2.627 — Fundamentals of Photovoltaics (Fall 2013), https://ocw.mit.edu/courses/2-627-fundamentals-of-photovoltaics-fall-2013/
- MIT EC.S07 — Photovoltaic Solar Energy Systems (Fall 2004), https://ocw.mit.edu/courses/ec-s07-photovoltaic-solar-energy-systems-fall-2004/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Maximum power point tracking: how the converter finds the point and stays on it](/academy/renewable-energy/maximum-power-point-tracking/). Next: [From array to grid: system architectures and the DC link](/academy/renewable-energy/pv-inverter-architectures/).
