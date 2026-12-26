---
academic_references:
- mit-6-002-2007
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/electronics/diodes-and-transistors-as-switches.md
concept: diodes-and-transistors-as-switches
covers: []
domain: foundations
en_url: /academy/foundations/diodes-and-transistors-as-switches/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/diodes_and_transistors.py
labs:
- labs/foundations/diodes_and_transistors.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: beginner
math: true
module: f.electronics
next_links:
- title: Measuring voltage, current and time
  url: /academy/foundations/measuring-voltage-current-and-time/
permalink: /academy/foundations/diodes-and-transistors-as-switches/
prerequisite_links:
- title: 'DC circuit fundamentals: voltage, current, power and the circuit laws'
  url: /academy/foundations/dc-circuit-fundamentals/
- title: Capacitors, inductors and RC/RL transients
  url: /academy/foundations/capacitors-inductors-and-rc-rl-transients/
render_with_liquid: false
source_path: curriculum/foundations/electronics/diodes-and-transistors-as-switches.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 98167bd0c0aa2283f43f9a3d536fd3a92fbec62aa831169859f1471300a4d917
title: Diodes and transistors as switches
track: electronics
translation_status: original
translations:
  en: /academy/foundations/diodes-and-transistors-as-switches/
  zh: /academy/foundations/diodes-and-transistors-as-switches-zh/
zh_url: /academy/foundations/diodes-and-transistors-as-switches-zh/
---

> Module: `f.electronics` · Basic electronic devices, lesson 1 · Level: beginner · Suggested time: 50 minutes · Lab: `labs/foundations/diodes_and_transistors.py`

A converter needs elements that conduct at one moment and block at the next. A diode and a transistor do that: this lesson shows how to tell which state one is in, and what conducting costs.

## What you will be able to do

- Replace the characteristic of a diode and of a transistor by a simple model.
- Decide whether a diode conducts: assume a state, solve, check.
- Compute the voltage drop and the conduction loss of a device that carries a rectangular current.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/diodes-and-transistors/e1-three-elements.narrow.svg"><img src="/assets/academy/foundations/diodes-and-transistors/e1-three-elements.svg" alt="Three plots of current against voltage: a resistor is one straight line through the origin, a diode carries no current until a knee and then rises steeply, a transistor is a steep line when its gate is at 10 V and a flat line at zero when its gate is below 2 V" loading="lazy"></picture></figure>

*Figure 1. Three elements in the plane of current against voltage. The device values of this lesson are assumed and describe no product.*

## A diode conducts one way

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/diodes-and-transistors/e1-diode.narrow.svg"><img src="/assets/academy/foundations/diodes-and-transistors/e1-diode.svg" alt="The diode current against its voltage: an exponential curve that stays at zero up to about half a volt and then rises steeply, and a straight-line model with a knee at 0.65 V; at 2.5 A the two are 0.01 V apart" loading="lazy"></picture></figure>

*Figure 2. A diode: an exponential model and the straight line that replaces it.*

A diode has two terminals, the anode and the cathode, and lets current pass from the first to the second only. Count the voltage $$v$$ positive at the anode and the current $$i$$ into it.

A common model is an exponential:

$$
i = I_S\left(e^{v/V_S} - 1\right)
$$

with an assumed scale current $$I_S$$ of 1 μA and voltage scale $$V_S$$ of 50 mV. Backwards the current is a negligible $$-I_S$$; forwards it multiplies by $$e$$ every 50 mV.

Engineers use two straight pieces instead: no current below a knee voltage $$V_0$$, and above it

$$
v = V_0 + r_D\,i
$$

with $$V_0$$ = 0.65 V and a small resistance $$r_D$$ = 0.04 Ω. At 2.5 A, the current of this course's small converter, the line gives 0.75 V and the exponential 0.74 V. It is set to fit there; at 5 A it reads 0.08 V high.

## Is it on or off?

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/diodes-and-transistors/e1-diode-load-line.narrow.svg"><img src="/assets/academy/foundations/diodes-and-transistors/e1-diode-load-line.svg" alt="A source, a resistor and a diode in one loop, and below it the diode characteristic with two load lines. With the source forward the load line crosses it at 0.84 V and 4.82 A; with the source reversed the crossing is at minus 24 V and zero current" loading="lazy"></picture></figure>

*Figure 3. The diode in series with a source of 24 V and a resistor of 4.8 Ω, with the source forward and reversed.*

The circuit decides which piece of the model holds: assume a state, solve, check.

- Assumed on, the diode is $$V_0$$ in series with $$r_D$$, and the current must come out positive.
- Assumed off, it is an open circuit, and its voltage must come out below $$V_0$$.

Source voltage $$V$$ forward, assumed on: $$i = (V - V_0)/(R + r_D)$$ = 4.82 A, positive, so the diode is on and takes 0.84 V. Source reversed, assumed on, the current would be negative: wrong. Assumed off, no current flows, the resistor $$R$$ takes no voltage and the diode holds −24 V, far below the knee.

Source and resistor allow only the points of the load line $$i = (V - v)/R$$, the diode only those of its characteristic. The circuit settles where they cross, at the operating point.

## A transistor is a switch with a control terminal

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/diodes-and-transistors/e1-transistor.narrow.svg"><img src="/assets/academy/foundations/diodes-and-transistors/e1-transistor.svg" alt="A family of transistor curves: each rises from the origin and becomes flat, higher for a higher gate voltage; at 10 V the curve is a steep straight line; below 2 V the current is zero" loading="lazy"></picture></figure>

*Figure 4. A transistor at gate voltages of 3 V, 3.5 V, 4 V and 10 V, and below its threshold of 2 V.*

The transistor of this course is the MOSFET. Its current flows between drain and source, and a third terminal, the gate, decides whether it may flow.

What counts is the gate-to-source voltage $$v_{GS}$$. Below a threshold $$V_{th}$$, here 2 V, no current flows. Above it each gate voltage gives one curve of an assumed square-law model: it rises from the origin, then flattens at a current set by the gate voltage.

At 10 V the flat part lies far above any current of the circuit, and what remains is almost a straight line through the origin: a small on-resistance $$R_{on}$$, here 0.05 Ω.

## Fully on, fully off, never in between

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;e1-load-line&quot;,&quot;id&quot;:&quot;gate-voltage&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Gate voltage&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;e1-load-line.f01&quot;,&quot;value&quot;:&quot;1.00 V&quot;,&quot;alt&quot;:&quot;Gate voltage 1.00 V: the transistor characteristic meets the load line at 24.00 V and 0.00 A, and the transistor dissipates 0.0 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;0.00 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;24.00 V&quot;],[&quot;Power in the transistor&quot;,&quot;0.0 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line.f02&quot;,&quot;value&quot;:&quot;2.50 V&quot;,&quot;alt&quot;:&quot;Gate voltage 2.50 V: the transistor characteristic meets the load line at 22.50 V and 0.31 A, and the transistor dissipates 7.0 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;0.31 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;22.50 V&quot;],[&quot;Power in the transistor&quot;,&quot;7.0 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line.f03&quot;,&quot;value&quot;:&quot;3.00 V&quot;,&quot;alt&quot;:&quot;Gate voltage 3.00 V: the transistor characteristic meets the load line at 18.00 V and 1.25 A, and the transistor dissipates 22.5 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;1.25 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;18.00 V&quot;],[&quot;Power in the transistor&quot;,&quot;22.5 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line&quot;,&quot;value&quot;:&quot;3.41 V&quot;,&quot;alt&quot;:&quot;Gate voltage 3.41 V: the transistor characteristic meets the load line at 12.00 V and 2.50 A, and the transistor dissipates 30.0 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;2.50 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;12.00 V&quot;],[&quot;Power in the transistor&quot;,&quot;30.0 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line.f05&quot;,&quot;value&quot;:&quot;3.75 V&quot;,&quot;alt&quot;:&quot;Gate voltage 3.75 V: the transistor characteristic meets the load line at 5.63 V and 3.83 A, and the transistor dissipates 21.5 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;3.83 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;5.63 V&quot;],[&quot;Power in the transistor&quot;,&quot;21.5 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line.f06&quot;,&quot;value&quot;:&quot;4.00 V&quot;,&quot;alt&quot;:&quot;Gate voltage 4.00 V: the transistor characteristic meets the load line at 1.50 V and 4.69 A, and the transistor dissipates 7.0 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;4.69 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;1.50 V&quot;],[&quot;Power in the transistor&quot;,&quot;7.0 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line.f07&quot;,&quot;value&quot;:&quot;5.00 V&quot;,&quot;alt&quot;:&quot;Gate voltage 5.00 V: the transistor characteristic meets the load line at 0.74 V and 4.85 A, and the transistor dissipates 3.6 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;4.85 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;0.74 V&quot;],[&quot;Power in the transistor&quot;,&quot;3.6 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line.f08&quot;,&quot;value&quot;:&quot;7.00 V&quot;,&quot;alt&quot;:&quot;Gate voltage 7.00 V: the transistor characteristic meets the load line at 0.41 V and 4.91 A, and the transistor dissipates 2.0 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;4.91 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;0.41 V&quot;],[&quot;Power in the transistor&quot;,&quot;2.0 W&quot;]]},{&quot;frame&quot;:&quot;e1-load-line.f09&quot;,&quot;value&quot;:&quot;10.00 V&quot;,&quot;alt&quot;:&quot;Gate voltage 10.00 V: the transistor characteristic meets the load line at 0.25 V and 4.95 A, and the transistor dissipates 1.2 W.&quot;,&quot;readouts&quot;:[[&quot;Current&quot;,&quot;4.95 A&quot;],[&quot;Voltage across the transistor&quot;,&quot;0.25 V&quot;],[&quot;Power in the transistor&quot;,&quot;1.2 W&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/diodes-and-transistors/e1-load-line.narrow.svg"><img src="/assets/academy/foundations/diodes-and-transistors/e1-load-line.svg" alt="The load line from 5 A at zero volts to zero at 24 V, crossed by the transistor curve for a gate voltage of 3.41 V at 12 V and 2.5 A; a shaded rectangle from the origin to that point shows the 30 W in the transistor" loading="lazy"></picture></figure>

*Figure 5. The transistor in series with 4.8 Ω at a source of 24 V, at the gate voltage of its largest dissipation. On the AIPE website the gate voltage can be changed.*

Put the transistor in the place of the diode and raise the gate voltage: the operating point climbs the load line, from 24 V without current to almost no voltage. The power turned to heat in the transistor is

$$
p = v\,i
$$

the area of the shaded rectangle. On the load line $$p = v\,(V - v)/R$$, which is largest at $$v = V/2$$.

Off, the power is zero; fully on, at 10 V, it is 0.25 V times 4.95 A, or 1.2 W, while the resistor receives 117.5 W. In between, at 3.41 V, the transistor takes 12 V at 2.5 A and dissipates 30 W.

This is why power electronics switches. A transistor held in between controls power by turning it to heat; one that is only fully on or fully off controls it by timing.

## What the on-state costs

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/diodes-and-transistors/e1-conduction.narrow.svg"><img src="/assets/academy/foundations/diodes-and-transistors/e1-conduction.svg" alt="Above, a current of 2.5 A that flows in the transistor for the first part of each period and in the diode for the rest. Below, the power lost in each while it conducts, 0.31 W and 1.88 W, with the averages 0.16 W and 0.94 W as dashed lines" loading="lazy"></picture></figure>

*Figure 6. Currents and conduction losses in the small converter at a duty cycle of 0.5.*

The small converter is another circuit than Figure 5: its inductor holds the current at 2.5 A, whichever device conducts. The transistor carries it while on, the diode for the rest of the period.

Each current is a rectangle, with the average $$I_{avg}$$ and the RMS value $$I_{rms}$$ of [the lesson on periodic waveforms](/academy/foundations/periodic-waveforms-average-rms-and-harmonics/).

A knee voltage costs power in proportion to the average current, a resistance in proportion to the square of the RMS current:

$$
P_D = V_0\,I_{avg} + r_D\,I_{rms}^2 \qquad P_T = R_{on}\,I_{rms}^2
$$

At a duty cycle of 0.5 each device carries 1.25 A average and 1.77 A RMS. The diode loses 0.94 W and the transistor 0.16 W: the knee voltage makes the diode expensive.

A transistor and a diode together form the switching cell of the next lesson. Changing state also costs energy; later lessons treat that switching loss.

## Worked example

Assumed device values that describe no product; steps 1, 2, 4 and 5 at the 2.5 A of the small converter, step 3 on the load line of Figure 5.

1. Diode drop from the exponential model: 0.74 V. From the straight line: 0.65 V + 0.04 Ω × 2.5 A = 0.75 V.
2. Transistor fully on: 0.05 Ω × 2.5 A = 0.125 V, and 0.125 V × 2.5 A = 0.31 W.
3. The worst point of that load line: 12 V at 2.5 A, so 30 W in the transistor.
4. At a duty cycle of 0.5: 1.25 A average and 1.77 A RMS in each device.
5. Conduction loss: diode $$V_0 I_{avg} + r_D I_{rms}^2$$ = 0.94 W, transistor $$R_{on} I_{rms}^2$$ = 0.16 W.

A calculation on assumed static models, not a measurement.

## Try it

```sh
python labs/foundations/diodes_and_transistors.py
python labs/foundations/diodes_and_transistors.py --duty 0.25
python labs/foundations/diodes_and_transistors.py --on-resistance 0.1
```

The script needs only Python; this lesson's numbers stand in `diode`, `diode_circuit`, `worst_point` and `on_state` of its output.

Predict first: at a duty cycle of 0.25, which device loses more and which less?

## Check yourself

1. A diode with a knee voltage of 0.8 V and a resistance of 0.02 Ω carries a constant 10 A. What is its voltage, and what power does it turn to heat?
2. A source of 12 V, a resistor of 100 Ω and a diode with a knee voltage of 0.65 V and negligible resistance are in series, the diode forward. Find the current, and the current when the diode is turned round.
3. A source of 3 V charges a battery of 2.6 V through 10 Ω and a diode with a knee voltage of 0.65 V, the diode forward. Does the diode conduct? Use the method of this lesson.
4. A transistor with an on-resistance of 0.02 Ω carries 10 A for 30 % of each period and nothing otherwise. What is its conduction loss?
5. A source of 48 V feeds a load of 12 Ω through a transistor. What is the most the transistor can dissipate when its gate voltage is held in between, and what does it dissipate fully on with 0.02 Ω?

<details markdown="1"><summary>Answers</summary>

1. $$v = V_0 + r_D\,i$$ = 0.8 V + 0.02 Ω × 10 A = 1.0 V, and $$p = v\,i$$ = 10 W.
2. Assume on: (12 V − 0.65 V)/100 Ω = 113.5 mA, which is positive, so the diode is on. Turned round it is off: no current, and it holds the full 12 V in reverse.
3. Assume on: (3 V − 2.6 V − 0.65 V)/10 Ω = −25 mA, which is negative, so the assumption is wrong. Assume off: no current, and 3 V − 2.6 V = 0.4 V across the diode, below the knee. It does not conduct.
4. $$I_{rms}$$ = 10 A × $$\sqrt{0.3}$$ = 5.48 A, so $$P = R_{on}\,I_{rms}^2$$ = 0.02 Ω × 30 A² = 0.6 W.
5. Most where the transistor takes 24 V and the load the other 24 V: 2 A, so 48 W. Fully on, the current is 48 V/12.02 Ω = 3.99 A and the loss 0.02 Ω × (3.99 A)² = 0.32 W.

</details>

## Where AIPE uses this

[The switching cell](/academy/power-electronics/switching-cells-and-steady-state-balance/) puts two such switches into one circuit, and [The ideal switch and the devices that approximate it](/academy/power-electronics/the-ideal-switch-and-real-devices/) compares device classes with the two models met here, writing $$R_{DS(on)}$$ for the on-resistance.

Real device data are kept in the [AIPE Semiconductor Database](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/tree/v3.6.0), which the later device lessons use; this lesson uses assumed values and no data from it. No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. Agarwal and J. H. Lang, *Foundations of Analog and Digital Electronic Circuits*, Morgan Kaufmann, 2005: the chapters on nonlinear elements and on the MOSFET as a switch.
- A. S. Sedra and K. C. Smith, *Microelectronic Circuits*, 7th edition, Oxford University Press, 2015: the chapters on diodes and on MOS field-effect transistors.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the overview of power semiconductor switches.
- MIT 6.002 — Circuits and Electronics (Spring 2007), https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Electric and magnetic fields, flux and induction](/academy/foundations/fields-flux-and-induction/). Next: [Measuring voltage, current and time](/academy/foundations/measuring-voltage-current-and-time/).
