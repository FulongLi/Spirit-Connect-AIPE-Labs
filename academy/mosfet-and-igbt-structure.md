---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/devices-and-components/mosfet-and-igbt-structure.md
concept: mosfet-and-igbt-structure
covers: []
domain: power-electronics
en_url: /academy/power-electronics/mosfet-and-igbt-structure/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/device_structure.py
labs:
- labs/power-electronics/device_structure.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.devices
next_links:
- title: Safe operating area
  url: /academy/power-electronics/safe-operating-area/
permalink: /academy/power-electronics/mosfet-and-igbt-structure/
prerequisite_links:
- title: Reading a power-device datasheet
  url: /academy/power-electronics/reading-a-power-device-datasheet/
- title: Power diodes and reverse recovery
  url: /academy/power-electronics/power-diodes-and-reverse-recovery/
render_with_liquid: false
source_path: curriculum/power-electronics/devices-and-components/mosfet-and-igbt-structure.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 80fed4b0047ef20eeaceede46cff71d5cbd0b2d31f092febb73815790152fceb
title: Inside a power MOSFET and an IGBT
track: devices-and-components
translation_status: original
translations:
  en: /academy/power-electronics/mosfet-and-igbt-structure/
  zh: /academy/power-electronics/mosfet-and-igbt-structure-zh/
zh_url: /academy/power-electronics/mosfet-and-igbt-structure-zh/
---

> Module: `pe.devices` · Power semiconductor devices, lesson 5 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/device_structure.py`

The figures of a datasheet are not independent of each other. On-resistance, blocking voltage, capacitance, the body diode and the tail current all follow from how one layer of the device is built.

## What you will be able to do

- Find the thickness of the drift region and its resistance for a rated voltage, in silicon and in silicon carbide.
- Explain from the structure why the capacitances fall with voltage and where the body diode comes from.
- Explain why an IGBT conducts with a low drop and turns off with a tail current.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/s4-cell.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/s4-cell.svg" alt="A cross-section drawn as layers: source metal and gate at the top, two p wells with small n-plus regions, a thick n-minus drift region, an n-plus substrate and the drain metal at the bottom; arrows show electrons flowing under the gate and down" loading="lazy"></picture></figure>

*Figure 1. One cell of a vertical power MOSFET; a schematic drawing, not to scale.*

A chip holds thousands of such cells in parallel. With the gate on, a thin channel under the oxide joins the n-plus source to the drift region, and electrons flow straight down to the drain.

With the gate off, the junction between the p body and the drift region blocks. That same junction is a diode from source to drain: the body diode.

## Field and thickness

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/s4-field.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/s4-field.svg" alt="Two triangles of electric field against depth with the same area: a low, long one for silicon and a tall, short one for silicon carbide" loading="lazy"></picture></figure>

*Figure 2. Electric field in the drift region at 1200 V, in silicon and in silicon carbide.*

When the device blocks, the drift region is emptied of carriers and carries an electric field that falls in a straight line with depth. The blocking voltage is the area of that triangle. A material stands a certain critical field $$E_c$$ before it breaks down, so a drift region of thickness $$W$$ blocks at most

$$
V_B = \tfrac12\,E_c\,W
$$

Silicon stands about 0.3 MV/cm and silicon carbide about 2.5 MV/cm. For the same voltage the layer of silicon carbide is far thinner, and it can also be doped more heavily, because the field may fall more steeply in it.

## Resistance grows with the square

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;s4-resistance&quot;,&quot;id&quot;:&quot;voltage&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Rated blocking voltage&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;s4-resistance.f01&quot;,&quot;value&quot;:&quot;600 V&quot;,&quot;alt&quot;:&quot;Rated voltage 600 V: the drift region of silicon has 38.1 milliohm square centimetres, that of silicon carbide 0.113, with a layer 4.8 micrometres thick.&quot;,&quot;readouts&quot;:[[&quot;Silicon&quot;,&quot;38.1 mΩ·cm²&quot;],[&quot;Silicon carbide&quot;,&quot;0.113 mΩ·cm²&quot;],[&quot;Silicon-carbide layer&quot;,&quot;4.8 μm&quot;]]},{&quot;frame&quot;:&quot;s4-resistance.f02&quot;,&quot;value&quot;:&quot;900 V&quot;,&quot;alt&quot;:&quot;Rated voltage 900 V: the drift region of silicon has 85.8 milliohm square centimetres, that of silicon carbide 0.254, with a layer 7.2 micrometres thick.&quot;,&quot;readouts&quot;:[[&quot;Silicon&quot;,&quot;85.8 mΩ·cm²&quot;],[&quot;Silicon carbide&quot;,&quot;0.254 mΩ·cm²&quot;],[&quot;Silicon-carbide layer&quot;,&quot;7.2 μm&quot;]]},{&quot;frame&quot;:&quot;s4-resistance&quot;,&quot;value&quot;:&quot;1200 V&quot;,&quot;alt&quot;:&quot;Rated voltage 1200 V: the drift region of silicon has 152.5 milliohm square centimetres, that of silicon carbide 0.452, with a layer 9.6 micrometres thick.&quot;,&quot;readouts&quot;:[[&quot;Silicon&quot;,&quot;152.5 mΩ·cm²&quot;],[&quot;Silicon carbide&quot;,&quot;0.452 mΩ·cm²&quot;],[&quot;Silicon-carbide layer&quot;,&quot;9.6 μm&quot;]]},{&quot;frame&quot;:&quot;s4-resistance.f04&quot;,&quot;value&quot;:&quot;1700 V&quot;,&quot;alt&quot;:&quot;Rated voltage 1700 V: the drift region of silicon has 306.1 milliohm square centimetres, that of silicon carbide 0.907, with a layer 13.6 micrometres thick.&quot;,&quot;readouts&quot;:[[&quot;Silicon&quot;,&quot;306.1 mΩ·cm²&quot;],[&quot;Silicon carbide&quot;,&quot;0.907 mΩ·cm²&quot;],[&quot;Silicon-carbide layer&quot;,&quot;13.6 μm&quot;]]},{&quot;frame&quot;:&quot;s4-resistance.f05&quot;,&quot;value&quot;:&quot;3300 V&quot;,&quot;alt&quot;:&quot;Rated voltage 3300 V: the drift region of silicon has 1153.6 milliohm square centimetres, that of silicon carbide 3.417, with a layer 26.4 micrometres thick.&quot;,&quot;readouts&quot;:[[&quot;Silicon&quot;,&quot;1153.6 mΩ·cm²&quot;],[&quot;Silicon carbide&quot;,&quot;3.417 mΩ·cm²&quot;],[&quot;Silicon-carbide layer&quot;,&quot;26.4 μm&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/s4-resistance.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/s4-resistance.svg" alt="Two parallel rising lines on logarithmic axes, silicon more than two decades above silicon carbide, each with a marked point at 1200 V" loading="lazy"></picture></figure>

*Figure 3. Resistance times area of the drift region against rated voltage, marked at 1200 V. On the AIPE website the rated voltage can be changed.*

In the on-state the current crosses the same layer. A thicker and more lightly doped layer blocks more and conducts worse, and the two effects multiply. With the permittivity $$\varepsilon$$ and the electron mobility $$\mu_n$$ of the material, the resistance times the chip area is

$$
R_{on}\,A = \frac{4\,V_B^2}{\varepsilon\,\mu_n\,E_c^3}
$$

The cube of the critical field is why silicon carbide took over the high-voltage MOSFET. A given on-resistance is bought with chip area, and chip area sets cost and capacitance.

The critical field itself falls a little as the doping gets lighter, so real devices grow somewhat faster than the square. Super-junction MOSFETs and field-stop IGBTs shape the field differently and escape this simple triangle. The lab uses mobilities of 1350 and 950 cm²/(V·s) and relative permittivities of 11.7 and 9.7, for silicon and silicon carbide.

## Capacitance that shrinks

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/s4-capacitance.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/s4-capacitance.svg" alt="Above, the depletion width growing with the square root of the voltage; below, the capacitance per area falling steeply at first and then slowly" loading="lazy"></picture></figure>

*Figure 4. Depletion width and capacitance per area of the silicon-carbide drift region.*

The emptied part of the drift region, the depletion layer, is the dielectric of a capacitor between drain and source. Its width $$W_d$$ grows with the square root of the voltage $$v$$, so the capacitance per area falls:

$$
\frac{C}{A} = \frac{\varepsilon}{W_d(v)}, \qquad W_d(v) = W\sqrt{v/V_B}
$$

This is the falling curve of [the datasheet lesson](/academy/power-electronics/reading-a-power-device-datasheet/). It also explains why the stored charge and the stored energy have to be taken from the whole curve.

## The IGBT: a flooded drift region

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/s4-igbt.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/s4-igbt.svg" alt="The same cross-section with a p-plus layer at the bottom instead of the n-plus substrate; besides the electron arrows, arrows point upwards from that layer into the drift region" loading="lazy"></picture></figure>

*Figure 5. One cell of an IGBT; a schematic drawing, not to scale.*

An IGBT has the gate structure of a MOSFET, but its bottom layer is p-plus instead of n-plus. That layer injects holes into the drift region while the device is on. The drift region then holds far more carriers than its doping provides, and its resistance collapses.

The price is a junction in the current path: the on-state voltage has a knee of about a volt, as [the first lesson of this module](/academy/power-electronics/the-ideal-switch-and-real-devices/) showed. There is no body diode either, so a separate diode is added in anti-parallel.

## The tail

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-inside/s4-tail.narrow.svg"><img src="/assets/academy/power-electronics/devices-inside/s4-tail.svg" alt="Current at turn-off: a dashed line that falls to zero and stays, and a solid line that falls quickly to a few amperes and then decays slowly, with the area under the slow part shaded" loading="lazy"></picture></figure>

*Figure 6. Current at turn-off of a MOSFET and of an IGBT.*

When the gate turns off, the channel stops supplying electrons at once. The holes stored in the drift region remain: some are swept out as the voltage rises, and the rest disappear slowly, by recombination or through the collector. Until they are gone a tail current flows, while the device already holds the full voltage.

A tail that starts at $$I_0$$ and decays with the time constant $$\tau$$ holds the charge $$Q_{tail} = I_0\,\tau$$, which costs

$$
E_{tail} = V_{dc}\,Q_{tail}
$$

at every turn-off. This is why an IGBT is used at lower switching frequencies than a MOSFET of the same voltage.

## Worked example

A drift region for 1200 V, and the representative MOSFET of this module with its 40 mΩ. The material constants are round values; the tail of the IGBT is assumed. Nothing here is the data of a product.

1. Silicon: a thickness of 80 μm, and a resistance times area of 152.5 mΩ·cm².
2. Silicon carbide: 9.6 μm and 0.452 mΩ·cm².
3. For 40 mΩ the drift region alone would need 3.81 cm² of silicon, a chip far too large, or 1.13 mm² of silicon carbide. Channel, substrate and package add to the resistance of a real device, so a real chip is several times larger than that.
4. IGBT at 800 V: a tail that starts at 3.4 A and decays with a time constant of 250 ns holds 0.85 μC.
5. Energy of the tail: 800 V × 0.85 μC = 0.68 mJ, out of the 1.21 mJ that the representative IGBT loses at turn-off.

A one-dimensional sketch with round constants, not a device simulation and not a measurement.

## Try it

```sh
python labs/power-electronics/device_structure.py
python labs/power-electronics/device_structure.py --blocking-voltage 650
python labs/power-electronics/device_structure.py --tail-time 500e-9
```

The script needs only Python and uses no AIPE tool. It checks that the field triangle holds the blocking voltage and that its depletion capacitance falls as the capacitance law of the representative MOSFET does.

Predict first: a drift region for 650 V instead of 1200 V. Is its resistance times area about half, or much less than half?

## Check yourself

1. How thick is a drift region of silicon carbide that blocks 650 V, with the critical field of this lesson?
2. By what factor does the resistance times area grow from 650 V to 1200 V?
3. A junction capacitance is measured at 100 V. What is left of it at 400 V?
4. The tail of an IGBT starts at 2 A and decays with a time constant of 200 ns, at 600 V. What energy does it cost?
5. Why is a 1200 V switch of silicon usually an IGBT, and one of silicon carbide a MOSFET?

<details markdown="1"><summary>Answers</summary>

1. $$W = 2 V_B/E_c$$ = 2 × 650 V/(2.5 MV/cm) = 5.2 μm.
2. $$(1200/650)^2$$ = 3.41.
3. The depletion layer is twice as wide at four times the voltage, so half the capacitance is left.
4. $$Q_{tail}$$ = 2 A × 200 ns = 0.4 μC, and 600 V × 0.4 μC = 0.24 mJ.
5. At 1200 V the drift region of silicon is so resistive that a MOSFET would need an impractically large chip. Flooding it with holes, as the IGBT does, makes it conduct, at the price of a knee voltage and a tail. In silicon carbide the drift region is thin and heavily doped, so a MOSFET reaches a low resistance without stored charge.

</details>

## Where AIPE uses this

The [AIPE Semiconductor Database](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/tree/v3.6.0) keeps what this structure produces at the terminals: on-resistance, capacitances and switching energies of recorded MOSFETs and IGBTs, each with its conditions. It does not model the inside of a device, and no AIPE tool does. The lab of this lesson is a sketch for understanding, not a design tool.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- B. J. Baliga, *Fundamentals of Power Semiconductor Devices*, 2nd edition, Springer, 2019: breakdown voltage, power MOSFETs and insulated gate bipolar transistors.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapters on semiconductor physics and on the devices.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Power diodes and reverse recovery](/academy/power-electronics/power-diodes-and-reverse-recovery/). Next: [Safe operating area](/academy/power-electronics/safe-operating-area/).
