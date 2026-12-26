---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/devices-and-components/safe-operating-area.md
concept: safe-operating-area
covers: []
domain: power-electronics
en_url: /academy/power-electronics/safe-operating-area/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/device_soa.py
labs:
- labs/power-electronics/device_soa.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.devices
next_links:
- title: Capacitors in power converters
  url: /academy/power-electronics/capacitors-in-power-converters/
permalink: /academy/power-electronics/safe-operating-area/
prerequisite_links:
- title: Conduction and switching behaviour of MOSFETs and IGBTs
  url: /academy/power-electronics/conduction-and-switching-behaviour/
- title: Inside a power MOSFET and an IGBT
  url: /academy/power-electronics/mosfet-and-igbt-structure/
render_with_liquid: false
source_path: curriculum/power-electronics/devices-and-components/safe-operating-area.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 398f0bc6c344fe02fdda0d0a70342eabfc5b9173884a7b028554063f5511175a
title: Safe operating area
track: devices-and-components
translation_status: original
translations:
  en: /academy/power-electronics/safe-operating-area/
  zh: /academy/power-electronics/safe-operating-area-zh/
zh_url: /academy/power-electronics/safe-operating-area-zh/
---

> Module: `pe.devices` · Power semiconductor devices, lesson 6 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/power-electronics/device_soa.py`

A rated voltage and a rated current do not say whether a device may see both together. The safe operating area does: it is the map of voltage and current pairs the device survives, and for how long.

## What you will be able to do

- Name the four limits of a safe-operating-area diagram and say where each comes from.
- Find the power a device may dissipate in a single pulse from its thermal impedance and its case temperature.
- Check a pulse and the path of a switching edge against the area.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/a4-area.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/a4-area.svg" alt="A closed area on logarithmic axes of voltage and current, bounded by a rising line at the left, a horizontal line at the top, a vertical line at the right and three falling lines between them, one for continuous operation and one for each pulse length" loading="lazy"></picture></figure>

*Figure 1. Safe operating area of the representative MOSFET with the case at 25 °C; model lines.*

Four limits enclose the area. At the left, the voltage at a given current cannot be lower than the drop across the on-resistance, taken hot. At the top stands the largest pulse current, which bond wires and chip metal set; at the right the rated voltage, at which the junction breaks down.

Between them runs a limit of power, and it is a different line for every pulse length.

## Why a short pulse may be larger

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/a4-impedance.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/a4-impedance.svg" alt="A curve on logarithmic axes that rises with the pulse length and flattens at 0.5 kelvin per watt, with three marked points" loading="lazy"></picture></figure>

*Figure 2. Thermal impedance from junction to case against the length of a single pulse.*

Power heats the junction, and the junction may not exceed its limit $$T_{j,max}$$. In continuous operation the heat crosses the whole path to the case, with the thermal resistance. In a short pulse it has only reached the chip and what lies next to it, whose heat capacity takes it up.

The thermal impedance $$Z_{th}(t_p)$$ expresses this: the temperature rise per watt at the end of a pulse of length $$t_p$$. With the case at $$T_c$$ the pulse may carry

$$
P_{max}(t_p) = \frac{T_{j,max} - T_c}{Z_{th}(t_p)}
$$

On logarithmic axes a constant power $$v\,i$$ is a straight falling line, and a shorter pulse moves it outwards.

## A hot case shrinks the area

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;a4-derating&quot;,&quot;id&quot;:&quot;case&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Case temperature&quot;,&quot;default&quot;:0,&quot;steps&quot;:[{&quot;frame&quot;:&quot;a4-derating&quot;,&quot;value&quot;:&quot;25 °C&quot;,&quot;alt&quot;:&quot;Case at 25 degrees Celsius: 2171 W are allowed for one millisecond and 300 W continuously. The pulse of 2000 W would end at a junction temperature of 163 degrees, inside the area.&quot;,&quot;readouts&quot;:[[&quot;Allowed for 1 ms&quot;,&quot;2171 W&quot;],[&quot;Allowed continuously&quot;,&quot;300 W&quot;],[&quot;Junction at the end of the pulse&quot;,&quot;163 °C&quot;]]},{&quot;frame&quot;:&quot;a4-derating.f02&quot;,&quot;value&quot;:&quot;50 °C&quot;,&quot;alt&quot;:&quot;Case at 50 degrees Celsius: 1809 W are allowed for one millisecond and 250 W continuously. The pulse of 2000 W would end at a junction temperature of 188 degrees, outside the area.&quot;,&quot;readouts&quot;:[[&quot;Allowed for 1 ms&quot;,&quot;1809 W&quot;],[&quot;Allowed continuously&quot;,&quot;250 W&quot;],[&quot;Junction at the end of the pulse&quot;,&quot;188 °C&quot;]]},{&quot;frame&quot;:&quot;a4-derating.f03&quot;,&quot;value&quot;:&quot;75 °C&quot;,&quot;alt&quot;:&quot;Case at 75 degrees Celsius: 1447 W are allowed for one millisecond and 200 W continuously. The pulse of 2000 W would end at a junction temperature of 213 degrees, outside the area.&quot;,&quot;readouts&quot;:[[&quot;Allowed for 1 ms&quot;,&quot;1447 W&quot;],[&quot;Allowed continuously&quot;,&quot;200 W&quot;],[&quot;Junction at the end of the pulse&quot;,&quot;213 °C&quot;]]},{&quot;frame&quot;:&quot;a4-derating.f04&quot;,&quot;value&quot;:&quot;100 °C&quot;,&quot;alt&quot;:&quot;Case at 100 degrees Celsius: 1086 W are allowed for one millisecond and 150 W continuously. The pulse of 2000 W would end at a junction temperature of 238 degrees, outside the area.&quot;,&quot;readouts&quot;:[[&quot;Allowed for 1 ms&quot;,&quot;1086 W&quot;],[&quot;Allowed continuously&quot;,&quot;150 W&quot;],[&quot;Junction at the end of the pulse&quot;,&quot;238 °C&quot;]]},{&quot;frame&quot;:&quot;a4-derating.f05&quot;,&quot;value&quot;:&quot;125 °C&quot;,&quot;alt&quot;:&quot;Case at 125 degrees Celsius: 724 W are allowed for one millisecond and 100 W continuously. The pulse of 2000 W would end at a junction temperature of 263 degrees, outside the area.&quot;,&quot;readouts&quot;:[[&quot;Allowed for 1 ms&quot;,&quot;724 W&quot;],[&quot;Allowed continuously&quot;,&quot;100 W&quot;],[&quot;Junction at the end of the pulse&quot;,&quot;263 °C&quot;]]},{&quot;frame&quot;:&quot;a4-derating.f06&quot;,&quot;value&quot;:&quot;150 °C&quot;,&quot;alt&quot;:&quot;Case at 150 degrees Celsius: 362 W are allowed for one millisecond and 50 W continuously. The pulse of 2000 W would end at a junction temperature of 288 degrees, outside the area.&quot;,&quot;readouts&quot;:[[&quot;Allowed for 1 ms&quot;,&quot;362 W&quot;],[&quot;Allowed continuously&quot;,&quot;50 W&quot;],[&quot;Junction at the end of the pulse&quot;,&quot;288 °C&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/a4-derating.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/a4-derating.svg" alt="The area with two of its power lines and one marked point for a pulse of 400 V and 5 A, which lies just inside the line for one millisecond" loading="lazy"></picture></figure>

*Figure 3. The area with the case at 25 °C and a pulse of 400 V and 5 A for 1 ms. On the AIPE website the case temperature can be changed.*

A datasheet draws its area for a case at room temperature and for single pulses. In a converter the case is hot.

The room left for heating, $$T_{j,max} - T_c$$, is then smaller, and every power line moves inwards in proportion. A pulse that is safe on the printed diagram can be far outside the area of the working device.

## A switching edge in the plane

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/a4-edges.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/a4-edges.svg" alt="The area with two paths across it from the on-state at the left to the off-state at the right; the path of the turn-on bulges above the load current, and both lie well outside the continuous power line" loading="lazy"></picture></figure>

*Figure 4. Turn-on and turn-off of the inverter leg over the area, from the circuit model. The limits are drawn for a hot junction and the paths for a cool one, so the on-state lies just left of the limit line.*

During a hard-switched edge the device holds the full voltage and carries the full current together, as [the lesson on switching](/academy/power-electronics/conduction-and-switching-behaviour/) showed. Its path crosses the plane far outside the continuous line. For a MOSFET that is allowed because the edge is over within tens of nanoseconds, provided that the path stays below the rated voltage and the largest pulse current.

What limits repeated edges is not this diagram but their average loss, which heats the junction like a continuous power.

## Checking a pulse

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/a4-heating.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/a4-heating.svg" alt="The junction temperature rises steeply and then more slowly during a pulse of one millisecond, ends just below a dashed limit line and falls again" loading="lazy"></picture></figure>

*Figure 5. Junction temperature during and after the pulse of Figure 3.*

A pulse in which the device holds voltage and current together occurs when a capacitor is charged through it, or in a fault. Its power $$P$$ raises the junction to

$$
T_j = T_c + P\,Z_{th}(t_p)
$$

at its end. The pulse is inside the area when this stays below the limit.

A diagram built from temperature alone is not the whole truth. At high voltage a MOSFET that holds current does not share it evenly over its cells, because a hotter cell conducts more near the threshold; a maker's diagram can lie lower there, as it would for the pulse of Figure 3. Short-circuit withstand time and avalanche energy are separate ratings.

## Worked example

The representative MOSFET of this module with a junction limit of 175 °C. Its figures and its thermal path are assumed and describe no product.

1. Case at 25 °C, continuous operation: 300 W.
2. A pulse of 1 ms: the thermal impedance is 0.0691 K/W, which allows 2171 W.
3. The pulse to check: 400 V and 5 A for 1 ms, which is 2000 W. It heats the junction by 138.2 K, to 163.2 °C: inside the area.
4. The same pulse with the case at 100 °C: only 1086 W are allowed, and the junction would reach 238 °C: outside.
5. The turn-on of the inverter leg reaches 25.8 kW for an instant and lasts 70 ns. It stays below the rated voltage and below the largest pulse current of 100 A.

Model lines from an assumed thermal network, not the diagram of a product and not a measurement. The network says nothing reliable about pulses much shorter than 0.4 ms, so no line is drawn for them.

## Try it

```sh
python labs/power-electronics/device_soa.py
python labs/power-electronics/device_soa.py --case-temperature 100
python labs/power-electronics/device_soa.py --pulse-duration 1e-2 --pulse-current 1.5
```

The script needs only Python and uses no AIPE tool. It takes the device from the device lessons and the thermal path from the thermal lessons, and checks the temperature at the end of the pulse against a stepwise calculation.

Predict first: the pulse lasts 10 ms instead of 1 ms, with the case at 25 °C. Is 2000 W still allowed?

## Check yourself

1. A device has a junction limit of 150 °C and 0.6 K/W from junction to case. The case is at 75 °C. What power may it dissipate continuously?
2. Which current does that allow at 50 V?
3. Its thermal impedance for a pulse of 1 ms is 0.075 K/W. What power may that pulse carry?
4. A pulse of 300 V and 4 A lasts 1 ms, with the case still at 75 °C. Where does the junction end, and is the pulse inside the area?
5. Why may the path of a switching edge leave the continuous area?

<details markdown="1"><summary>Answers</summary>

1. (150 − 75) K/(0.6 K/W) = 125 W.
2. 125 W/50 V = 2.5 A.
3. (150 − 75) K/(0.075 K/W) = 1000 W.
4. 1200 W × 0.075 K/W = 90 K, so the junction ends at 165 °C. That is above the limit: the pulse is outside the area.
5. The continuous line assumes that the power lasts until every part of the thermal path is in equilibrium. An edge lasts tens of nanoseconds, and its energy is taken up by the heat capacity of the chip. What counts for repeated edges is their average power.

</details>

## Where AIPE uses this

[AIPE Thermal Design](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/v0.3.2/docs/models.md) computes junction temperature from a loss profile and a Foster or Cauer impedance; [Transient thermal design](/academy/power-electronics/transient-thermal-design/) uses it for the repetitive loss of the inverter. It has the transient calculation, but neither it nor any other AIPE tool draws a safe operating area or checks a pulse against one today. The lab of this lesson uses the same assumed thermal network as the thermal lessons, and no AIPE tool.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: safe operating areas of the devices.
- B. J. Baliga, *Fundamentals of Power Semiconductor Devices*, 2nd edition, Springer, 2019: the chapters on power MOSFETs and insulated gate bipolar transistors.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Inside a power MOSFET and an IGBT](/academy/power-electronics/mosfet-and-igbt-structure/). Next: [Capacitors in power converters](/academy/power-electronics/capacitors-in-power-converters/).
