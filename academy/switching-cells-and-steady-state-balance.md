---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/dc-dc-conversion/switching-cells-and-steady-state-balance.md
concept: switching-cells-and-steady-state-balance
covers: []
domain: power-electronics
en_url: /academy/power-electronics/switching-cells-and-steady-state-balance/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/switching_cell.py
labs:
- labs/power-electronics/switching_cell.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.topologies
next_links:
- title: 'The steady-state equivalent circuit: conversion ratio with losses'
  url: /academy/power-electronics/steady-state-equivalent-circuit-and-efficiency/
permalink: /academy/power-electronics/switching-cells-and-steady-state-balance/
prerequisite_links:
- title: Capacitors, inductors and RC/RL transients
  url: /academy/foundations/capacitors-inductors-and-rc-rl-transients/
- title: 'Periodic waveforms: average, RMS and harmonics'
  url: /academy/foundations/periodic-waveforms-average-rms-and-harmonics/
- title: Diodes and transistors as switches
  url: /academy/foundations/diodes-and-transistors-as-switches/
render_with_liquid: false
source_path: curriculum/power-electronics/dc-dc-conversion/switching-cells-and-steady-state-balance.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 32597323e24f9a8f0e8e2ed4ef41550e150faeb6f8949b4d36f7c09cc7a7f08e
title: 'The switching cell: buck, boost and the half-bridge'
track: dc-dc-conversion
translation_status: original
translations:
  en: /academy/power-electronics/switching-cells-and-steady-state-balance/
  zh: /academy/power-electronics/switching-cells-and-steady-state-balance-zh/
zh_url: /academy/power-electronics/switching-cells-and-steady-state-balance-zh/
---

> Module: `pe.topologies` · Converter fundamentals and topologies, lesson 1 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/switching_cell.py`

A resistor can lower a voltage, but it turns the difference into heat. A switch that is fully on or fully off loses almost nothing, and two of them with an inductor are the cell that every converter of this course is built from.

## What you will be able to do

- Find the conversion ratio of the cell, output voltage over input voltage, from volt-second balance, in both directions of power flow.
- Compute the ripple of the inductor current and the average and RMS current of each switch.
- Recognise the buck converter, the boost converter and the inverter leg as one circuit.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-cell.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-cell.svg" alt="A circuit: a voltage source between two rails, two switches in series between the rails, and from the node between them an inductor that leads to a capacitor and a load" loading="lazy"></picture></figure>

*Figure 1. The switching cell between a port of higher voltage and a port of lower voltage.*

## Two states

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;c1-states&quot;,&quot;id&quot;:&quot;state&quot;,&quot;kind&quot;:&quot;steps&quot;,&quot;label&quot;:&quot;State of the cell&quot;,&quot;default&quot;:0,&quot;steps&quot;:[{&quot;frame&quot;:&quot;c1-states&quot;,&quot;value&quot;:&quot;Upper switch on&quot;,&quot;alt&quot;:&quot;The upper switch is closed. A thick line runs from the source through the upper switch and the inductor to the load and back: the switch node is at the upper rail and the inductor current rises.&quot;,&quot;readouts&quot;:[[&quot;Switch node&quot;,&quot;24 V&quot;],[&quot;Inductor voltage&quot;,&quot;+12 V&quot;],[&quot;Inductor current&quot;,&quot;rises&quot;]]},{&quot;frame&quot;:&quot;c1-states.f02&quot;,&quot;value&quot;:&quot;Lower switch on&quot;,&quot;alt&quot;:&quot;The lower switch is closed. A thick line runs round the lower switch, the inductor and the load: the switch node is at the lower rail, the source is disconnected and the inductor current falls.&quot;,&quot;readouts&quot;:[[&quot;Switch node&quot;,&quot;0 V&quot;],[&quot;Inductor voltage&quot;,&quot;−12 V&quot;],[&quot;Inductor current&quot;,&quot;falls&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-states.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-states.svg" alt="The cell with the upper switch closed: a thick line runs from the source through the upper switch and the inductor to the load and back" loading="lazy"></picture></figure>

*Figure 2. The two states of the cell; shown here with the upper switch on. On the AIPE website the figure steps between the two.*

The two switches are never on together, because that would short the source, and never off together, apart from a short dead time ignored here, because the inductor current needs a path. That leaves two states. With the upper switch on, the switch node is at $$V_{high}$$; with the lower switch on, it is at zero.

The inductor sees the difference between the switch node and the output. Its current rises in the first state and falls in the second, and it never stops.

## The duty cycle sets the average

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;c1-duty&quot;,&quot;id&quot;:&quot;duty&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Duty cycle of the upper switch&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;c1-duty.f01&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;Duty cycle 10 percent: the switch node is at 24 V for 1 of every 10 microseconds, its average, the output voltage, is 2.4 V, and the inductor current is 0.5 A with a ripple of 0.14 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;2.4 V&quot;],[&quot;Inductor current&quot;,&quot;0.5 A&quot;],[&quot;Current ripple&quot;,&quot;0.14 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f02&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;Duty cycle 20 percent: the switch node is at 24 V for 2 of every 10 microseconds, its average, the output voltage, is 4.8 V, and the inductor current is 1.0 A with a ripple of 0.26 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;4.8 V&quot;],[&quot;Inductor current&quot;,&quot;1.0 A&quot;],[&quot;Current ripple&quot;,&quot;0.26 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f03&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;Duty cycle 30 percent: the switch node is at 24 V for 3 of every 10 microseconds, its average, the output voltage, is 7.2 V, and the inductor current is 1.5 A with a ripple of 0.34 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;7.2 V&quot;],[&quot;Inductor current&quot;,&quot;1.5 A&quot;],[&quot;Current ripple&quot;,&quot;0.34 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f04&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;Duty cycle 40 percent: the switch node is at 24 V for 4 of every 10 microseconds, its average, the output voltage, is 9.6 V, and the inductor current is 2.0 A with a ripple of 0.38 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;9.6 V&quot;],[&quot;Inductor current&quot;,&quot;2.0 A&quot;],[&quot;Current ripple&quot;,&quot;0.38 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;Duty cycle 50 percent: the switch node is at 24 V for 5 of every 10 microseconds, its average, the output voltage, is 12.0 V, and the inductor current is 2.5 A with a ripple of 0.40 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;12.0 V&quot;],[&quot;Inductor current&quot;,&quot;2.5 A&quot;],[&quot;Current ripple&quot;,&quot;0.40 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f06&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;Duty cycle 60 percent: the switch node is at 24 V for 6 of every 10 microseconds, its average, the output voltage, is 14.4 V, and the inductor current is 3.0 A with a ripple of 0.38 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;14.4 V&quot;],[&quot;Inductor current&quot;,&quot;3.0 A&quot;],[&quot;Current ripple&quot;,&quot;0.38 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f07&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;Duty cycle 70 percent: the switch node is at 24 V for 7 of every 10 microseconds, its average, the output voltage, is 16.8 V, and the inductor current is 3.5 A with a ripple of 0.34 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;16.8 V&quot;],[&quot;Inductor current&quot;,&quot;3.5 A&quot;],[&quot;Current ripple&quot;,&quot;0.34 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f08&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;Duty cycle 80 percent: the switch node is at 24 V for 8 of every 10 microseconds, its average, the output voltage, is 19.2 V, and the inductor current is 4.0 A with a ripple of 0.26 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;19.2 V&quot;],[&quot;Inductor current&quot;,&quot;4.0 A&quot;],[&quot;Current ripple&quot;,&quot;0.26 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f09&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;Duty cycle 90 percent: the switch node is at 24 V for 9 of every 10 microseconds, its average, the output voltage, is 21.6 V, and the inductor current is 4.5 A with a ripple of 0.14 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;21.6 V&quot;],[&quot;Inductor current&quot;,&quot;4.5 A&quot;],[&quot;Current ripple&quot;,&quot;0.14 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-duty.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-duty.svg" alt="Above, the switch-node voltage as a rectangle between zero and 24 V with its average at 12 V; below, the inductor current as a small triangle around 2.5 A" loading="lazy"></picture></figure>

*Figure 3. Switch-node voltage and inductor current at a duty cycle of 50 %. On the AIPE website the duty cycle can be changed.*

The share of the period $$T$$ for which the upper switch is on is the duty cycle $$D$$. The switch node is then a rectangle with the average

$$
\bar{v}_{sw} = D\,V_{high}
$$

Inductor and capacitor form a low-pass filter. It lets the average through and holds back the rectangle's alternating part, so the output is a nearly constant voltage that the duty cycle sets.

## Balance gives the ratio and the ripple

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-balance.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-balance.svg" alt="Above, the inductor voltage: plus 12 V for half the period and minus 12 V for the other half, the two areas equal. Below, the inductor current rising from 2.3 A to 2.7 A and falling back" loading="lazy"></picture></figure>

*Figure 4. Volt-second balance of the inductor over one period.*

In steady state the inductor current repeats, so the volt-seconds of the two states cancel. With the output voltage taken as constant:

$$
(V_{high} - V_{low})\,D\,T
$$

$$
{} = V_{low}\,(1 - D)\,T
$$

$$
\Rightarrow\quad V_{low} = D\,V_{high}
$$

The first state alone gives the ripple of the current, peak to peak:

$$
\Delta i_L = \frac{(V_{high} - V_{low})\,D\,T}{L}
$$

Charge balance of the capacitor says that the average inductor current is the load current. The capacitor takes only the ripple: for half a period this is a triangle of height $$\Delta i_L/2$$ and base $$T/2$$, and its charge moves the voltage by $$\Delta i_L/(8 f C)$$, peak to peak.

## Who carries the current

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-currents.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-currents.svg" alt="Above, the current of the upper switch: a piece of the inductor current during the first half of each period. Below, the current of the lower switch during the second half. Both average 1.25 A" loading="lazy"></picture></figure>

*Figure 5. The currents of the two switch positions.*

Each switch carries the inductor current while it is on. With $$I_L$$ the average inductor current, the upper switch has the average $$D\,I_L$$ and the lower one $$(1 - D)\,I_L$$. While the ripple is small, their RMS values are $$\sqrt{D}\,I_L$$ and $$\sqrt{1 - D}\,I_L$$.

The current of the upper switch is the current drawn from the source. It is chopped, while the output current is smooth. With no loss in the cell, $$V_{high}\,D\,I_L = V_{low}\,I_L$$: power in equals power out.

## The other way: boost

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-boost.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-boost.svg" alt="The same circuit with a 12 V source at the right, behind the inductor, and capacitor and load at the left between the rails at 24 V; an arrow shows power flowing from right to left" loading="lazy"></picture></figure>

*Figure 6. The cell with source and load exchanged.*

Nothing in the balance says which port is the source. Put the source at the low-voltage port and the load at the other, and the same equation reads

$$
V_{high} = \frac{V_{low}}{1 - D_{low}}
$$

with $$D_{low} = 1 - D$$ the duty cycle of the lower switch. The inductor current now flows towards the higher voltage: this is the boost converter. With two switches that conduct both ways, the cell passes power in either direction.

## With a sine: a half-bridge leg

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-half-bridge.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-half-bridge.svg" alt="A rectangular voltage between plus and minus 400 V whose pulses are wide in the first half of the period and narrow in the second, and a sine through it with a peak of 334.7 V" loading="lazy"></picture></figure>

*Figure 7. The switch-node voltage of a leg whose duty cycle follows a sine.*

The duty cycle need not stay constant. Let it swing slowly around one half: counted from the lower rail as before, the average of the switch node swings around half of $$V_{high}$$, which is now called the DC link voltage. Counted from the middle of the link instead, it alternates:

$$
\bar{v}_{sw} - \tfrac12 V_{high} = \left(D - \tfrac12\right) V_{high}
$$

The cell is then one leg of an inverter, a half-bridge. Its load returns to the middle of the link or to a second leg.

## Worked example

The cell with 24 V at its high-voltage port and a duty cycle of 0.5 at 100 kHz, with 150 μH, 100 μF and a load of 4.8 Ω.

1. Output: 0.5 × 24 V = 12 V, so the load takes 2.5 A and 30 W.
2. Ripple of the inductor current: (24 − 12) V × 5 μs/150 μH = 0.4 A.
3. Ripple of the capacitor voltage: $$\Delta i_L/(8 f C)$$ = 5 mV.
4. Each switch: average 1.25 A and RMS value 1.77 A. The average of the upper one is the current from the source.
5. Read as a boost stage: 12 V in at the low-voltage port, the same duty cycles, 24 V out.
6. As a leg on an 800 V link whose duty cycle swings between 0.0816 and 0.9184: counted from the middle of the link, the average of the switch node has a peak of (0.9184 − 0.5) × 800 V = 334.7 V.

A calculation on ideal elements, not a measurement. The switches conduct both ways when on; a cell with a diode in one position stops conducting at light load, which [Buck converter fundamentals](/academy/power-electronics/buck-converter-fundamentals/) treats.

## Try it

```sh
python labs/power-electronics/switching_cell.py
python labs/power-electronics/switching_cell.py --duty 0.25
python labs/power-electronics/switching_cell.py --inductance 47e-6 --no-simulation
```

The script needs only Python and uses no AIPE tool. It compares its balances with the time-stepping simulation of `labs/power-electronics/buck_switching.py`, which uses neither balance, and says so when that part is skipped. Predict first: at a duty cycle of 0.25, is the ripple of the inductor current larger or smaller than at 0.5?

## Check yourself

1. A cell has 48 V at its high-voltage port and a duty cycle of 0.25. What is the output voltage?
2. The same cell has 100 μH and switches at 200 kHz. What is the ripple of the inductor current?
3. It delivers 5 A. What are the average currents of the upper and the lower switch?
4. Read as a boost stage with 12 V in, what must the duty cycle of the lower switch be for 48 V out?
5. Why must the two switches never be on together, and never off together?

<details markdown="1"><summary>Answers</summary>

1. 0.25 × 48 V = 12 V.
2. $$T$$ = 5 μs, so the upper switch is on for 1.25 μs: (48 − 12) V × 1.25 μs/100 μH = 0.45 A.
3. Upper: 0.25 × 5 A = 1.25 A. Lower: 0.75 × 5 A = 3.75 A.
4. $$48 = 12/(1 - D_{low})$$ gives $$D_{low}$$ = 0.75.
5. Both on shorts the source through the two switches. Both off leaves the inductor current without a path, and the inductor raises the voltage until it finds one. In a real cell a diode across each switch gives it that path during the short dead time.

</details>

## Where AIPE uses this

The three legs of the inverter that [AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) models are three such cells, and the 334.7 V of step 6 is the bridge voltage of [Sine-triangle PWM](/academy/power-electronics/sine-triangle-pwm/). The same package sizes single buck and boost stages in continuous conduction (`aipe_electrical.analysis.dcdc`), which the lab of [the boost converter](/academy/power-electronics/boost-converter-fundamentals/) compares itself with. The lab of this lesson uses no AIPE tool and is checked against the repository's switched simulation.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapter on steady-state converter analysis.
- J. G. Kassakian, D. J. Perreault, G. C. Verghese and M. F. Schlecht, *Principles of Power Electronics*, 2nd edition, Cambridge University Press, 2023: the chapters on the form and function of switching converters.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Feedback, loop gain and stability margins](/academy/foundations/feedback-loop-gain-and-stability-margins/). Next: [The steady-state equivalent circuit: conversion ratio with losses](/academy/power-electronics/steady-state-equivalent-circuit-and-efficiency/).
