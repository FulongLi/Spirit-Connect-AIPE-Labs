---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/isolated-and-resonant/soft-switching-zvs-and-zcs.md
concept: soft-switching-zvs-and-zcs
covers: []
domain: power-electronics
en_url: /academy/power-electronics/soft-switching-zvs-and-zcs/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/soft_switching.py
labs:
- labs/power-electronics/soft_switching.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.resonant
next_links:
- title: LLC gain curve fundamentals
  url: /academy/power-electronics/llc-gain-curve-fundamentals/
permalink: /academy/power-electronics/soft-switching-zvs-and-zcs/
prerequisite_links:
- title: Estimating conduction and switching loss
  url: /academy/power-electronics/conduction-and-switching-loss-estimation/
render_with_liquid: false
source_path: curriculum/power-electronics/isolated-and-resonant/soft-switching-zvs-and-zcs.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: fd34814b5bc714ad0888de2e9f297abc5d912495f7a28ff7dad829f2b2eb8238
title: 'Soft switching: ZVS and ZCS'
track: isolated-and-resonant
translation_status: original
translations:
  en: /academy/power-electronics/soft-switching-zvs-and-zcs/
  zh: /academy/power-electronics/soft-switching-zvs-and-zcs-zh/
zh_url: /academy/power-electronics/soft-switching-zvs-and-zcs-zh/
---

> Module: `pe.resonant` · Resonant and soft-switched converters, lesson 1 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/soft_switching.py`

A switch that turns on with the full voltage across it burns energy at every edge. Let the current of the circuit remove that voltage first, and the edge costs nothing.

## What you will be able to do

- Say what zero-voltage switching and zero-current switching are, and which loss each removes.
- Find the charge a leg must move, and the time a given current needs for it.
- State the energy condition for zero-voltage switching and check it for a leg.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-leg.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-leg.svg" alt="A circuit: a leg of two switches across a DC link, each with its diode and its output capacitance, and an inductor at the midpoint whose current flows into the midpoint" loading="lazy"></picture></figure>

*Figure 1. A leg with the output capacitances of its switches and an inductor at its midpoint.*

Every switch has an output capacitance, $$C_{oss}$$ in Figure 1. While a switch blocks, that capacitance is charged to the link voltage. In hard switching, as in [Estimating conduction and switching loss](/academy/power-electronics/conduction-and-switching-loss-estimation/), the switch turns on against that voltage, and its channel carries the load current and the charge of both capacitances while the voltage is still high.

Soft switching reverses the order. The lower switch turns off first, and for a short dead time no channel conducts.

A current that flows into the midpoint then charges the lower capacitance and discharges the upper one, until the diode of the upper switch conducts. Now the upper switch turns on with no voltage across it: zero-voltage switching, ZVS.

## The charge that must move

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-charge.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-charge.svg" alt="Two panels against voltage: the output capacitance, which is large near zero and falls steeply, and the charge, which rises fast at first and then slowly" loading="lazy"></picture></figure>

*Figure 2. Output capacitance and charge of the representative MOSFET against voltage.*

The output capacitance of a power MOSFET is not a constant: it is many times larger at low voltage than at the link voltage. What counts is therefore the charge $$Q_{oss}$$ that the capacitance holds at the link voltage $$V_{dc}$$. One capacitance must be emptied and the other filled, so the current must move

$$
Q = 2\,Q_{oss}(V_{dc})
$$

## Enough current, for long enough

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;z1-transition&quot;,&quot;id&quot;:&quot;current&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Inductor current&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;z1-transition.f01&quot;,&quot;value&quot;:&quot;2 A&quot;,&quot;alt&quot;:&quot;Inductor current of 2 A: the voltage stops 458 V short of the other rail after 107 ns, and turn-on at that instant loses 33.99 microjoules.&quot;,&quot;readouts&quot;:[[&quot;Voltage left&quot;,&quot;458 V&quot;],[&quot;Time until the voltage stops rising&quot;,&quot;107 ns&quot;],[&quot;Lost if turned on at that instant&quot;,&quot;33.99 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f02&quot;,&quot;value&quot;:&quot;3 A&quot;,&quot;alt&quot;:&quot;Inductor current of 3 A: the voltage stops 269 V short of the other rail after 100 ns, and turn-on at that instant loses 13.20 microjoules.&quot;,&quot;readouts&quot;:[[&quot;Voltage left&quot;,&quot;269 V&quot;],[&quot;Time until the voltage stops rising&quot;,&quot;100 ns&quot;],[&quot;Lost if turned on at that instant&quot;,&quot;13.20 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f03&quot;,&quot;value&quot;:&quot;4 A&quot;,&quot;alt&quot;:&quot;Inductor current of 4 A: the voltage stops 105 V short of the other rail after 98 ns, and turn-on at that instant loses 2.74 microjoules.&quot;,&quot;readouts&quot;:[[&quot;Voltage left&quot;,&quot;105 V&quot;],[&quot;Time until the voltage stops rising&quot;,&quot;98 ns&quot;],[&quot;Lost if turned on at that instant&quot;,&quot;2.74 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f04&quot;,&quot;value&quot;:&quot;5 A&quot;,&quot;alt&quot;:&quot;Inductor current of 5 A: the voltage stops 4 V short of the other rail after 98 ns, and turn-on at that instant loses 0.01 microjoules.&quot;,&quot;readouts&quot;:[[&quot;Voltage left&quot;,&quot;4 V&quot;],[&quot;Time until the voltage stops rising&quot;,&quot;98 ns&quot;],[&quot;Lost if turned on at that instant&quot;,&quot;0.01 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f05&quot;,&quot;value&quot;:&quot;6 A&quot;,&quot;alt&quot;:&quot;Inductor current of 6 A: the voltage reaches the other rail after 64 ns and nothing is lost at turn-on.&quot;,&quot;readouts&quot;:[[&quot;Voltage left&quot;,&quot;0 V&quot;],[&quot;Time until the voltage stops rising&quot;,&quot;64 ns&quot;],[&quot;Lost if turned on at that instant&quot;,&quot;0.00 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition&quot;,&quot;value&quot;:&quot;8 A&quot;,&quot;alt&quot;:&quot;Inductor current of 8 A: the voltage reaches the other rail after 44 ns and nothing is lost at turn-on.&quot;,&quot;readouts&quot;:[[&quot;Voltage left&quot;,&quot;0 V&quot;],[&quot;Time until the voltage stops rising&quot;,&quot;44 ns&quot;],[&quot;Lost if turned on at that instant&quot;,&quot;0.00 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f07&quot;,&quot;value&quot;:&quot;12 A&quot;,&quot;alt&quot;:&quot;Inductor current of 12 A: the voltage reaches the other rail after 28 ns and nothing is lost at turn-on.&quot;,&quot;readouts&quot;:[[&quot;Voltage left&quot;,&quot;0 V&quot;],[&quot;Time until the voltage stops rising&quot;,&quot;28 ns&quot;],[&quot;Lost if turned on at that instant&quot;,&quot;0.00 μJ&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-transition.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-transition.svg" alt="The voltage across the lower switch against time: it rises from zero, slowly, then steeply, then slowly, and reaches a dashed line at the link voltage before a second dashed line that marks the end of the dead time" loading="lazy"></picture></figure>

*Figure 3. Voltage across the lower switch after it has turned off. On the AIPE website the inductor current can be changed.*

A current $$I$$ that stays constant during the transition moves the charge in the time

$$
t = \frac{2\,Q_{oss}(V_{dc})}{I}
$$

The dead time must be at least that long. The current must have the right direction at the instant of switching: into the midpoint when the lower switch turns off, out of it when the upper one does. And it must not be too small, or the dead time ends before the voltage has arrived.

A leg that feeds an inductive load meets the first condition at one of its two edges only. Converters built for soft switching shape their current so that it has the right direction at both.

## The energy condition

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-condition.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-condition.svg" alt="A straight falling line on logarithmic axes: the least inductor current against the inductance, with a marker at the inductor of the lesson" loading="lazy"></picture></figure>

*Figure 4. Least inductor current for zero-voltage switching against the inductance.*

Often the current comes from a small inductor, such as the leakage inductance of a transformer, and falls while it works. The inductor $$L$$ must then hold enough energy for the whole transition. Take its far end as connected to the rail the midpoint starts from, here the lower one. One capacitance passes its energy to the other; what the inductor has to supply is the charge of one switch, pushed back into the link:

$$
\tfrac{1}{2}\,L\,I^2 \ge Q_{oss}(V_{dc})\,V_{dc}
$$

With too little energy the voltage stops short of the rail and swings back. The switch then turns on against what is left. This is why soft-switched converters often lose their soft switching at light load.

## What is saved

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-loss.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-loss.svg" alt="Four bars of energy per event: hard turn-on, the capacitive part of it, turn-on at zero voltage, which is zero, and turn-off" loading="lazy"></picture></figure>

*Figure 5. Energy lost in the channel per switching event, hard and soft.*

Zero-voltage switching removes the turn-on loss altogether, and with it the reverse recovery: the opposite diode is not conducting, so no diode is forced off. The turn-off remains; in a real circuit the capacitances soften it, which the lab does not model.

The capacitive part of the turn-on loss is the same at every load current. As a power it grows in proportion to the switching frequency, so that soft switching matters most where that frequency is high.

## Zero-current switching

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-zero-current.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-zero-current.svg" alt="Three bars of energy per event: the turn-off of an IGBT with its tail, the recovery of a PiN diode, and the turn-off of a MOSFET" loading="lazy"></picture></figure>

*Figure 6. Energy per event that switching at zero current avoids.*

The other way to switch softly is to wait until the current through the switch has fallen to zero by itself, and to turn off then: zero-current switching, ZCS. It suits devices whose loss sits in the turn-off. An IGBT leaves a tail of current behind, as [Inside a power MOSFET and an IGBT](/academy/power-electronics/mosfet-and-igbt-structure/) showed, and a diode whose current falls slowly through zero has little charge left to recover.

ZCS does not remove the capacitive turn-on loss, so a MOSFET at high frequency gains more from ZVS.

## Worked example

The leg of the inverter of the earlier lessons on 800 V, with the representative MOSFET, an inductor of 10 μH and a dead time of 150 ns. Device figures are assumed and describe no product.

1. Charge: each switch holds 163 nC at the link voltage, so 325 nC must move.
2. A constant current and an instant turn-off: the load current of 22.7 A moves it in 14 ns, and the dead time needs at least 2.2 A.
3. Energy: the inductor must supply 130 μJ, for which it needs 5.1 A.
4. With 8 A in the inductor the voltage reaches the rail after 44 ns. With 4 A it stops 105 V short and swings back.
5. A hard turn-on at the load current loses 0.61 mJ.

These are model results with assumed figures, not a measurement. The far end of the inductor is taken as connected to the rail the midpoint starts from; a source that helps the transition lowers the current that is needed.

## Try it

```sh
python labs/power-electronics/soft_switching.py
python labs/power-electronics/soft_switching.py --current 4
python labs/power-electronics/soft_switching.py --inductance 50e-6
```

The script needs only Python and uses no AIPE tool. It integrates the transition with the voltage-dependent capacitance and checks the energy condition against it.

Predict first: the inductor has 50 μH instead of 10 μH. Does the least current rise or fall, and by which factor?

## Check yourself

1. Each switch of a leg holds 100 nC at the link voltage. Which charge must the current move in a transition?
2. A constant current of 4 A does it. How long does the transition take?
3. The link voltage is 400 V and the inductor has 20 μH. Which current satisfies the energy condition?
4. With the figures of questions 1 and 3 and one hard turn-on per period at 100 kHz, which power does the capacitive part of the turn-on loss amount to?
5. Why does a soft-switched converter often lose its soft switching at light load?

<details markdown="1"><summary>Answers</summary>

1. Twice the charge of one switch: 200 nC.
2. 200 nC/4 A = 50 ns.
3. The inductor must hold 100 nC × 400 V = 40 μJ. That needs the square root of 2 × 40 μJ/20 μH, which is 2.0 A.
4. 40 μJ × 100 kHz = 4.0 W for each switch that turns on hard once per period.
5. The energy for the transition comes from the inductor current at the instant of switching, and that current falls with the load. The charge that must move stays the same. Below a certain load the energy is no longer enough, and the voltage stops short of the rail.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/tree/v0.6.0) models a dual active bridge and, as read at release v0.6.0, reports for each bridge whether its current has the direction that zero-voltage switching needs. Its documentation calls this a necessary condition only; no charge or energy check of the kind this lesson makes was found in it. Release v0.6.0 was read for this lesson and not run, and the lab uses no AIPE tool.

On the AIPE website, [LLC Resonant Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/llc-resonant-converter/) shows a converter built around soft switching.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapters on resonant conversion and soft switching.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on resonant converters and zero-voltage and zero-current switching.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Dual active bridge fundamentals](/academy/power-electronics/dual-active-bridge-fundamentals/). Next: [LLC gain curve fundamentals](/academy/power-electronics/llc-gain-curve-fundamentals/).
