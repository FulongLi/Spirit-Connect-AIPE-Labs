---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/dc-dc-conversion/boost-converter-fundamentals.md
concept: boost-converter-fundamentals
covers: []
domain: power-electronics
en_url: /academy/power-electronics/boost-converter-fundamentals/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/boost_converter.py
labs:
- labs/power-electronics/boost_converter.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.boost
next_links:
- title: Buck-boost converter fundamentals
  url: /academy/power-electronics/buck-boost-converter-fundamentals/
permalink: /academy/power-electronics/boost-converter-fundamentals/
prerequisite_links:
- title: 'Buck converter fundamentals: from switch states to ripple and conduction
    modes'
  url: /academy/power-electronics/buck-converter-fundamentals/
- title: 'The switching cell: buck, boost and the half-bridge'
  url: /academy/power-electronics/switching-cells-and-steady-state-balance/
render_with_liquid: false
source_path: curriculum/power-electronics/dc-dc-conversion/boost-converter-fundamentals.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 8ba6bba136274871732b131a4ee6a7d604129acf2449503150d7c97481bb2914
title: 'The boost converter: a higher voltage from a lower one'
track: dc-dc-conversion
translation_status: original
translations:
  en: /academy/power-electronics/boost-converter-fundamentals/
  zh: /academy/power-electronics/boost-converter-fundamentals-zh/
zh_url: /academy/power-electronics/boost-converter-fundamentals-zh/
---

> Module: `pe.boost` · Boost and buck-boost converters, lesson 1 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/power-electronics/boost_converter.py`

A source of 12 V cannot push current into a load at 24 V, yet one inductor, one switch and one diode make it do so. The price is paid at the output, which receives its current in pulses, and this lesson shows where that comes from.

## What you will be able to do

- Derive the conversion ratio of the boost converter from volt-second balance, and its inductor current from charge balance.
- Compute the ripple of the inductor current and of the output voltage, and the voltage and current that the switch and the diode must stand.
- Say why the output capacitor works harder here than in a buck converter, and what happens at light load.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/b1-circuit.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/b1-circuit.svg" alt="A circuit: a voltage source feeds an inductor; from the far end of the inductor a transistor goes down to the return line and a diode goes on to a capacitor and a load" loading="lazy"></picture></figure>

*Figure 1. The boost converter: the switching cell with the source at its low-voltage port and a diode in the upper position.*

This is [the switching cell](/academy/power-electronics/switching-cells-and-steady-state-balance/) read from its low-voltage side. The lower switch is the controlled one, and from here on $$D$$ is its duty cycle.

## The switch stores, the diode delivers

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;b1-duty&quot;,&quot;id&quot;:&quot;duty&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Duty cycle of the switch&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;b1-duty.f01&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;Duty cycle 10 percent: the inductor has 12 V across it for 1 of every 10 microseconds and −1.3 V for the rest. The output voltage is 13.3 V and the inductor current 0.77 A with a ripple of 0.08 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;13.3 V&quot;],[&quot;Inductor current&quot;,&quot;0.77 A&quot;],[&quot;Current ripple&quot;,&quot;0.08 A&quot;]]},{&quot;frame&quot;:&quot;b1-duty.f02&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;Duty cycle 20 percent: the inductor has 12 V across it for 2 of every 10 microseconds and −3.0 V for the rest. The output voltage is 15.0 V and the inductor current 0.98 A with a ripple of 0.16 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;15.0 V&quot;],[&quot;Inductor current&quot;,&quot;0.98 A&quot;],[&quot;Current ripple&quot;,&quot;0.16 A&quot;]]},{&quot;frame&quot;:&quot;b1-duty.f03&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;Duty cycle 30 percent: the inductor has 12 V across it for 3 of every 10 microseconds and −5.1 V for the rest. The output voltage is 17.1 V and the inductor current 1.28 A with a ripple of 0.24 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;17.1 V&quot;],[&quot;Inductor current&quot;,&quot;1.28 A&quot;],[&quot;Current ripple&quot;,&quot;0.24 A&quot;]]},{&quot;frame&quot;:&quot;b1-duty.f04&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;Duty cycle 40 percent: the inductor has 12 V across it for 4 of every 10 microseconds and −8.0 V for the rest. The output voltage is 20.0 V and the inductor current 1.74 A with a ripple of 0.32 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;20.0 V&quot;],[&quot;Inductor current&quot;,&quot;1.74 A&quot;],[&quot;Current ripple&quot;,&quot;0.32 A&quot;]]},{&quot;frame&quot;:&quot;b1-duty&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;Duty cycle 50 percent: the inductor has 12 V across it for 5 of every 10 microseconds and −12.0 V for the rest. The output voltage is 24.0 V and the inductor current 2.50 A with a ripple of 0.40 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;24.0 V&quot;],[&quot;Inductor current&quot;,&quot;2.50 A&quot;],[&quot;Current ripple&quot;,&quot;0.40 A&quot;]]},{&quot;frame&quot;:&quot;b1-duty.f06&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;Duty cycle 60 percent: the inductor has 12 V across it for 6 of every 10 microseconds and −18.0 V for the rest. The output voltage is 30.0 V and the inductor current 3.91 A with a ripple of 0.48 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;30.0 V&quot;],[&quot;Inductor current&quot;,&quot;3.91 A&quot;],[&quot;Current ripple&quot;,&quot;0.48 A&quot;]]},{&quot;frame&quot;:&quot;b1-duty.f07&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;Duty cycle 70 percent: the inductor has 12 V across it for 7 of every 10 microseconds and −28.0 V for the rest. The output voltage is 40.0 V and the inductor current 6.94 A with a ripple of 0.56 A.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;40.0 V&quot;],[&quot;Inductor current&quot;,&quot;6.94 A&quot;],[&quot;Current ripple&quot;,&quot;0.56 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/b1-duty.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/b1-duty.svg" alt="Above, the inductor voltage: plus 12 V for half the period and minus 12 V for the other half, the two areas equal. Below, the inductor current as a small triangle around 2.5 A" loading="lazy"></picture></figure>

*Figure 2. Inductor voltage and current at a duty cycle of 50 %. On the AIPE website the duty cycle can be changed.*

While the switch is on, the switch node is at zero and the whole source voltage $$V_{in}$$ lies across the inductor. Its current rises, and the capacitor alone feeds the load. When the switch turns off, the inductor current has only the diode to go through: it flows into the output, against $$V_{out} - V_{in}$$, and falls.

In steady state the two areas of the inductor voltage cancel over the period $$T$$:

$$
V_{in}\,D\,T = (V_{out} - V_{in})\,(1 - D)\,T
$$

$$
\Rightarrow\quad V_{out} = \frac{V_{in}}{1 - D}
$$

The on-interval alone gives the ripple of the current, peak to peak:

$$
\Delta i_L = \frac{V_{in}\,D\,T}{L}
$$

## A ratio without a ceiling, and what it costs

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/b1-ratio.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/b1-ratio.svg" alt="A curve that starts at 1 for a duty cycle of zero, passes 2 at a duty cycle of 0.5 and climbs ever more steeply; a dashed straight line below it shows the buck converter" loading="lazy"></picture></figure>

*Figure 3. Conversion ratio of the ideal boost converter against the duty cycle of its switch; the dashed line is the buck converter, against the duty cycle of its own switch.*

The output equals the input when the switch never turns on, and on paper it grows without limit as $$D$$ approaches one. Power does not grow with it. The diode carries the inductor current for the share $$1 - D$$ of the period, and charge balance of the capacitor says that the diode's average current is the load current:

$$
I_L = \frac{I_{out}}{1 - D}
$$

A high ratio therefore means a large current in the inductor and from the source. With real components the loss of that current sets a ceiling, which [the lesson on the equivalent circuit](/academy/power-electronics/steady-state-equivalent-circuit-and-efficiency/) found for this cell.

## The output is fed in pulses

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/b1-pulses.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/b1-pulses.svg" alt="Above, the diode current: zero for half the period, then a pulse of about 2.5 A, with a dashed line at the load current. Below, the output voltage falling and rising by a few tens of millivolts" loading="lazy"></picture></figure>

*Figure 4. Diode current and ripple of the output voltage.*

In a buck converter the inductor stands at the output, and the capacitor sees only the small triangle of the ripple. Here the inductor stands at the input: the source current is smooth, and the output receives the diode current, which is chopped. While the switch is on, the capacitor supplies the whole load current. As long as the inductor current stays above the load current, the output voltage falls and rises by

$$
\Delta v_{out} = \frac{I_{out}\,D\,T}{C}
$$

The capacitor carries the difference between the diode current and the load current. At a duty cycle of 0.5 its RMS current is as large as the load current itself, and at a higher duty cycle it is larger. That current, not the ripple voltage, often decides which capacitor is needed.

## What the switch and the diode must stand

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/b1-stress.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/b1-stress.svg" alt="Above, the voltages of switch and diode as two rectangles that take turns between zero and 24 V. Below, their currents: each carries a piece of the inductor current in turn" loading="lazy"></picture></figure>

*Figure 5. Voltage across the switch and the diode, and current through each.*

The switch node is at zero while the switch conducts and at $$V_{out}$$ while the diode conducts. In continuous conduction, whichever of the two is off therefore has the output voltage across it. Each carries the whole inductor current in its turn, so both see the peak $$I_L + \Delta i_L/2$$.

Their averages are $$D\,I_L$$ for the switch and $$(1 - D)\,I_L$$, the load current, for the diode. Both parts are rated for the output voltage and for the input current: the larger voltage and the larger current of the converter.

## Light load: the current stops

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/b1-boundary.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/b1-boundary.svg" alt="Three triangles of inductor current: one riding at 2.5 A, one that just touches zero at the end of each period, and one that reaches zero early and stays there" loading="lazy"></picture></figure>

*Figure 6. Inductor current at three loads with the same duty cycle.*

A diode conducts one way only. When the average inductor current is less than $$\Delta i_L/2$$, the current reaches zero before the period ends and stays there: discontinuous conduction. The balance then has three intervals, and the output voltage lies above $$V_{in}/(1 - D)$$ and depends on the load.

With no load at all, every on-interval still adds energy to the capacitor, and the voltage rises until a part fails. A boost converter is therefore never run at a fixed duty cycle without a load.

## Worked example

The switching cell as a boost stage: 12 V in, a duty cycle of 0.5 at 100 kHz, 150 μH, 100 μF and a load of 19.2 Ω.

1. Output: 12 V/(1 − 0.5) = 24 V, so the load takes 1.25 A.
2. Inductor current: 1.25 A/(1 − 0.5) = 2.5 A. This is the current from the source.
3. Ripple of the inductor current: 12 V × 5 μs/150 μH = 0.4 A. Switch and diode see a peak of 2.7 A, and each blocks 24 V.
4. Ripple of the output voltage: 1.25 A × 5 μs/100 μF = 62.5 mV.
5. RMS current of the capacitor: 1.25 A. In the same cell read as a buck stage the capacitor carried 0.12 A.
6. At this duty cycle, conduction becomes discontinuous when the load resistance exceeds 240 Ω. With 500 Ω the output is 31.2 V.

A calculation on ideal elements, not a measurement.

## Try it

```sh
python labs/power-electronics/boost_converter.py
python labs/power-electronics/boost_converter.py --duty 0.75
python labs/power-electronics/boost_converter.py --load 500 --no-simulation
```

The script needs only Python. It checks itself against the switching-cell lab and against the periodic steady state of the switched circuit, found without either balance. With AIPE Electrical Design installed it also asks that tool for the inductance and the capacitance of this stage; without it, it says which part it skipped.

Predict first: at a duty cycle of 0.75 with the same load, is the inductor current twice as large as at 0.5, or more?

## Check yourself

1. A boost converter has 5 V in and a duty cycle of 0.6. What is its output voltage?
2. It delivers 0.4 A. What is the average current of its inductor?
3. It has 47 μH and switches at 500 kHz. What is the ripple of the inductor current?
4. Its output capacitor has 22 μF. What is the ripple of the output voltage?
5. The switch is held off. What is the output voltage, and can the converter disconnect the load from the source?

<details markdown="1"><summary>Answers</summary>

1. 5 V/(1 − 0.6) = 12.5 V.
2. 0.4 A/(1 − 0.6) = 1 A.
3. $$T$$ = 2 μs, so the switch is on for 1.2 μs: 5 V × 1.2 μs/47 μH = 0.13 A.
4. 0.4 A × 1.2 μs/22 μF = 22 mV.
5. The output is at the source voltage, 5 V, less the drop of the diode: inductor and diode form a direct path from source to load. The converter cannot disconnect the load, and it cannot limit the current into a short circuit at its output; that needs a further switch or a fuse.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/models.md) sizes a boost stage in continuous conduction: given the two ripples it returns the inductance and the capacitance. Installed from its release tag and run on this stage, it returns the 150 μH and 100 μF of the worked example. It assumes ideal parts and does not treat discontinuous conduction or the RMS current of the capacitor.

On the AIPE website, [Boost Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/boost-converter-from-zero-to-everything/) takes the same 12 V to 24 V stage from requirement to control loop and prototype.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapters on steady-state converter analysis and on the discontinuous conduction mode.
- J. G. Kassakian, D. J. Perreault, G. C. Verghese and M. F. Schlecht, *Principles of Power Electronics*, 2nd edition, Cambridge University Press, 2023: the chapters on DC-DC converters.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

This lesson builds on [Buck converter fundamentals](/academy/power-electronics/buck-converter-fundamentals/). Previous: [Capacitors in power converters](/academy/power-electronics/capacitors-in-power-converters/). Next: [Buck-boost converter fundamentals](/academy/power-electronics/buck-boost-converter-fundamentals/). On the AIPE website: [Boost Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/boost-converter-from-zero-to-everything/).
