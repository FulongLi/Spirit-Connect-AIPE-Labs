---
academic_references:
- mit-6-002-2007
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/circuits/rlc-circuits-and-resonance.md
concept: rlc-circuits-and-resonance
covers: []
domain: foundations
en_url: /academy/foundations/rlc-circuits-and-resonance/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/rlc_resonance.py
labs:
- labs/foundations/rlc_resonance.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: f.dynamics
next_links:
- title: 'Periodic waveforms: average, RMS and harmonics'
  url: /academy/foundations/periodic-waveforms-average-rms-and-harmonics/
permalink: /academy/foundations/rlc-circuits-and-resonance/
prerequisite_links:
- title: Capacitors, inductors and RC/RL transients
  url: /academy/foundations/capacitors-inductors-and-rc-rl-transients/
render_with_liquid: false
source_path: curriculum/foundations/circuits/rlc-circuits-and-resonance.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 6816648fca9e4d7a219ecb8134c0307e53289f68578e07d7d9d1e79a95ec8e9c
title: RLC circuits and resonance
track: circuits
translation_status: original
translations:
  en: /academy/foundations/rlc-circuits-and-resonance/
  zh: /academy/foundations/rlc-circuits-and-resonance-zh/
zh_url: /academy/foundations/rlc-circuits-and-resonance-zh/
---

> Module: `f.dynamics` · Energy storage dynamics, lesson 2 · Level: undergraduate · Suggested time: 55 minutes · Lab: `labs/foundations/rlc_resonance.py`

One storage element settles; two of them can swing. This lesson shows why an inductor and a capacitor ring at a frequency of their own, what stops them, and what happens when they are driven at it.

## What you will be able to do

- Find the natural frequency and the characteristic impedance of an inductor and a capacitor.
- Tell from the quality factor whether a step response rings, how high it overshoots and how long it lasts.
- Explain why a circuit driven at its natural frequency swings further than its drive.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/rlc-and-resonance/r1-energy.narrow.svg"><img src="/assets/academy/foundations/rlc-and-resonance/r1-energy.svg" alt="Two curves over time: the energy of the capacitor and the energy of the inductor rise and fall in turn, each full when the other is empty, and their sum is a constant line" loading="lazy"></picture></figure>

*Figure 1. A capacitor of 100 μF, charged to 12 V, connected to an inductor of 150 μH. Nothing is lost.*

## The swing has its own frequency

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/rlc-and-resonance/r1-swing.narrow.svg"><img src="/assets/academy/foundations/rlc-and-resonance/r1-swing.svg" alt="The capacitor voltage as a cosine and the inductor current as a sine over two periods; the current is at its peak whenever the voltage passes zero" loading="lazy"></picture></figure>

*Figure 2. Voltage and current of the loop of Figure 1.*

The charged capacitor drives a current through the inductor. When the capacitor is empty the current is at its largest, and an inductor does not let its current stop: it charges the capacitor the other way round.

Count the current $$i$$ out of the capacitor. The two storage laws of the previous lesson then read $$C\,\mathrm{d}v/\mathrm{d}t = -i$$ and $$L\,\mathrm{d}i/\mathrm{d}t = v$$. Take the slope of the first and put in the second:

$$
\frac{\mathrm{d}^2 v}{\mathrm{d}t^2} = -\frac{v}{LC}
$$

The slope of the slope is the voltage itself, reversed and scaled. A cosine $$\cos\omega_0 t$$ does exactly that, with the factor $$\omega_0^2$$, so

$$
\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{\omega_0}{2\pi}
$$

$$\omega_0$$ is the natural frequency in radians per second and $$f_0$$ the same in hertz; one cycle is $$2\pi$$ radians. Formulas use $$\omega_0$$ and instruments show $$f_0$$, so check which one a number is.

## The characteristic impedance

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/rlc-and-resonance/r1-impedance.narrow.svg"><img src="/assets/academy/foundations/rlc-and-resonance/r1-impedance.svg" alt="Two sine curves of the same period: a large inductor current for the first pair of inductor and capacitor, and a current a quarter as large for the second pair" loading="lazy"></picture></figure>

*Figure 3. The inductor current of two loops with the same natural frequency, both started from 12 V.*

When the voltage passes zero, the whole energy is in the inductor: $$\tfrac12 L\,\hat{\imath}^2 = \tfrac12 C\,\hat{v}^2$$, with $$\hat{v}$$ and $$\hat{\imath}$$ the peak values. Their ratio is the characteristic impedance, in ohms:

$$
Z_0 = \sqrt{\frac{L}{C}} = \frac{\hat{v}}{\hat{\imath}}
$$

For the loop of Figure 1 it is 1.22 Ω, so 12 V swing against 9.80 A. With 600 μH and 25 μF the frequency is the same, but $$Z_0$$ is 4.90 Ω and the current only 2.45 A. $$Z_0$$ makes no heat: it is the yardstick against which a resistor is large or small.

## A resistor takes the energy out

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/rlc-and-resonance/r1-circuit.narrow.svg"><img src="/assets/academy/foundations/rlc-and-resonance/r1-circuit.svg" alt="Two circuits. In the first, a source that steps to 12 V feeds an inductor in series, and behind it a capacitor and a highlighted load resistor stand side by side across the output. In the second, the same resistor lies in series with the inductor and only the capacitor stands across the output" loading="lazy"></picture></figure>

*Figure 4. First circuit: the output filter of the small converter, a source that steps to 12 V, the inductor, the capacitor and a load of 4.8 Ω across it. Second circuit: the same resistor in series.*

A resistor turns some of the energy into heat in every cycle. Here the load $$R$$ lies across the capacitor, a source $$V$$ feeds the inductor, and $$i$$ is now counted towards the capacitor, so $$L\,\mathrm{d}i/\mathrm{d}t = V - v$$ and $$C\,\mathrm{d}v/\mathrm{d}t = i - v/R$$. How strongly the load damps the swing is told by the quality factor $$Q$$, or by the damping ratio $$\zeta$$:

$$
Q = \frac{R}{Z_0}, \qquad \zeta = \frac{1}{2Q}
$$

A high $$Q$$ means little damping: a light load, a large resistance, takes little energy. This form belongs to a resistor across the capacitor. A resistor in series with the inductor, without a load, gives the reciprocal, $$Q = Z_0/R$$.

The same 4.8 Ω gives 3.92 across the capacitor and 0.26 in series. Before using a formula for $$Q$$, look where the resistor is.

## Three ways to settle

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/rlc-and-resonance/r1-cases.narrow.svg"><img src="/assets/academy/foundations/rlc-and-resonance/r1-cases.svg" alt="Three step responses that end at the same voltage: one overshoots and rings, one rises quickly without crossing the end value, one rises slowly" loading="lazy"></picture></figure>

*Figure 5. The capacitor voltage after the step, for loads of 4.8 Ω, 0.61 Ω and 0.31 Ω.*

All three end at 12 V, because at rest the inductor is a wire. How they get there depends on $$\zeta$$. Below 1 the circuit is underdamped: the voltage overshoots and rings, as with 4.8 Ω.

At $$\zeta = 1$$ it is critically damped, the fastest approach that does not cross the end value. That needs $$R = Z_0/2$$, here 0.61 Ω. Above 1 it is overdamped: no crossing either, but slower, as with 0.31 Ω.

Here strong damping means a heavy load, a small resistance, so a converter's filter rings most at light load.

## Reading a ringing response

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;r1-load&quot;,&quot;id&quot;:&quot;load&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Load resistance&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;r1-load.f01&quot;,&quot;value&quot;:&quot;0.31 Ω&quot;,&quot;alt&quot;:&quot;Load 0.31 Ω, quality factor 0.25, overdamped: the voltage rises to 12 V without crossing it and without ringing.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.25&quot;],[&quot;Overshoot&quot;,&quot;0 %&quot;],[&quot;Ringing frequency&quot;,&quot;no ringing&quot;]]},{&quot;frame&quot;:&quot;r1-load.f02&quot;,&quot;value&quot;:&quot;0.61 Ω&quot;,&quot;alt&quot;:&quot;Load 0.61 Ω, quality factor 0.50, critically damped: the voltage rises to 12 V without crossing it and without ringing.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.50&quot;],[&quot;Overshoot&quot;,&quot;0 %&quot;],[&quot;Ringing frequency&quot;,&quot;no ringing&quot;]]},{&quot;frame&quot;:&quot;r1-load.f03&quot;,&quot;value&quot;:&quot;1.2 Ω&quot;,&quot;alt&quot;:&quot;Load 1.2 Ω, quality factor 0.98: the voltage overshoots 12 V by 16 %, to 13.9 V, and rings at 1118 Hz inside an envelope that closes in on 12 V.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.98&quot;],[&quot;Overshoot&quot;,&quot;16 %&quot;],[&quot;Ringing frequency&quot;,&quot;1118 Hz&quot;]]},{&quot;frame&quot;:&quot;r1-load.f04&quot;,&quot;value&quot;:&quot;2.4 Ω&quot;,&quot;alt&quot;:&quot;Load 2.4 Ω, quality factor 1.96: the voltage overshoots 12 V by 44 %, to 17.2 V, and rings at 1256 Hz inside an envelope that closes in on 12 V.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;1.96&quot;],[&quot;Overshoot&quot;,&quot;44 %&quot;],[&quot;Ringing frequency&quot;,&quot;1256 Hz&quot;]]},{&quot;frame&quot;:&quot;r1-load&quot;,&quot;value&quot;:&quot;4.8 Ω&quot;,&quot;alt&quot;:&quot;Load 4.8 Ω, quality factor 3.92: the voltage overshoots 12 V by 67 %, to 20.0 V, and rings at 1289 Hz inside an envelope that closes in on 12 V.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;3.92&quot;],[&quot;Overshoot&quot;,&quot;67 %&quot;],[&quot;Ringing frequency&quot;,&quot;1289 Hz&quot;]]},{&quot;frame&quot;:&quot;r1-load.f06&quot;,&quot;value&quot;:&quot;9.6 Ω&quot;,&quot;alt&quot;:&quot;Load 9.6 Ω, quality factor 7.84: the voltage overshoots 12 V by 82 %, to 21.8 V, and rings at 1297 Hz inside an envelope that closes in on 12 V.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;7.84&quot;],[&quot;Overshoot&quot;,&quot;82 %&quot;],[&quot;Ringing frequency&quot;,&quot;1297 Hz&quot;]]},{&quot;frame&quot;:&quot;r1-load.f07&quot;,&quot;value&quot;:&quot;19.2 Ω&quot;,&quot;alt&quot;:&quot;Load 19.2 Ω, quality factor 15.68: the voltage overshoots 12 V by 90 %, to 22.9 V, and rings at 1299 Hz inside an envelope that closes in on 12 V.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;15.68&quot;],[&quot;Overshoot&quot;,&quot;90 %&quot;],[&quot;Ringing frequency&quot;,&quot;1299 Hz&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/rlc-and-resonance/r1-load.narrow.svg"><img src="/assets/academy/foundations/rlc-and-resonance/r1-load.svg" alt="A step response that overshoots and rings, with two dashed curves that close in on the end value and pass through its peaks and troughs" loading="lazy"></picture></figure>

*Figure 6. The step response for a load of 4.8 Ω, with its envelope; on the AIPE website the load can be changed.*

The peaks and troughs of an underdamped response lie on an envelope that closes in on the end value as $$e^{-\zeta\omega_0 t}$$, and the ringing is a little slower than the natural frequency:

$$
\omega_\mathrm{d} = \omega_0\sqrt{1 - \zeta^2}
$$

The first peak rises above the end value by the overshoot, a share of the step that depends on $$\zeta$$ alone:

$$
\text{overshoot} = e^{-\pi\zeta/\sqrt{1 - \zeta^2}}
$$

With 4.8 Ω it is 67 %: a step to 12 V first reaches 20.0 V.

## Driven at its own frequency

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/rlc-and-resonance/r1-build-up.narrow.svg"><img src="/assets/academy/foundations/rlc-and-resonance/r1-build-up.svg" alt="A small sine as the source and a capacitor voltage that swings further in every period until it levels off at several times the source" loading="lazy"></picture></figure>

*Figure 7. A sine of 1 V peak at the natural frequency, 1299 Hz, switched on to the first circuit of Figure 4.*

Push a swing at its own rhythm and each push adds to the last. Here the source feeds in more energy per cycle than the resistor removes, so the swing grows.

It stops growing when the heat per cycle equals the energy fed in. In this circuit that is at $$Q$$ times the drive: 3.92 V from 1 V. This is resonance.

The small converter switches at 100 kHz, far above the 1299 Hz of its filter, so its switching never pushes the filter at its own rhythm; a disturbance near 1299 Hz would. Resonant converters, the subject of [Soft switching: ZVS and ZCS](/academy/power-electronics/soft-switching-zvs-and-zcs/), use resonance on purpose. Other frequencies are left to the lesson on [transfer functions and Bode plots](/academy/foundations/transfer-functions-and-bode-plots/).

## Worked example

The output filter of the small converter: 150 μH, 100 μF, a load of 4.8 Ω across the capacitor, and a step of 12 V.

1. Natural frequency: $$\omega_0 = 1/\sqrt{LC}$$ = 8165 rad/s, so $$f_0 = \omega_0/(2\pi)$$ = 1299 Hz.
2. Characteristic impedance: $$Z_0 = \sqrt{L/C}$$ = 1.22 Ω.
3. Damping: $$Q = R/Z_0$$ = 3.92 and $$\zeta = 1/(2Q)$$ = 0.128. Below 1: the filter rings.
4. Ringing frequency: $$f_0\sqrt{1 - \zeta^2}$$ = 1289 Hz.
5. Overshoot: 67 % of the step, so the first peak is at 20.0 V.
6. Envelope: its time constant is $$1/(\zeta\omega_0) = 2RC$$ = 0.96 ms, and it has fallen to 1 % after 4.42 ms.
7. Resonance: a disturbance of 1 V on the source at 1299 Hz would grow to 3.92 V.

A calculation on ideal elements, not a measurement.

## Try it

```sh
python labs/foundations/rlc_resonance.py
python labs/foundations/rlc_resonance.py --resistance 48
python labs/foundations/rlc_resonance.py --resistance 0.3
```

The script needs only Python. Its long output carries the curves; this lesson's numbers stand in `natural`, `damping` and `driven`.

It also steps the two circuit equations and stops if a stepped curve leaves its closed form or the energy balance fails. Predict first: with ten times the load resistance, does the overshoot rise or fall?

## Check yourself

1. An inductor of 10 μH and a capacitor of 1 μF form a loop. What are its natural frequency in hertz and its characteristic impedance?
2. The capacitor of that loop is charged to 5 V before it is connected. How large does the current become?
3. A load of 10 Ω is put across that capacitor. Does a step ring? Which load would damp it critically?
4. The filter of this lesson has no load, but its inductor has a winding resistance of 0.1 Ω in series (assumed, describes no product). What is its quality factor?
5. The load of the converter rises from 4.8 Ω to 48 Ω. What becomes of a disturbance of 1 V at the natural frequency, and what follows for the design?

<details markdown="1"><summary>Answers</summary>

1. $$\omega_0 = 1/\sqrt{LC}$$ = 316228 rad/s, so $$f_0 = \omega_0/(2\pi)$$ = 50.3 kHz. $$Z_0 = \sqrt{L/C}$$ = 3.16 Ω.
2. $$\hat{\imath} = \hat{v}/Z_0$$ = 5 V/3.16 Ω = 1.58 A.
3. $$Q = R/Z_0$$ = 3.16 and $$\zeta = 1/(2Q)$$ = 0.158. That is below 1, so it rings. Critical damping needs $$R = Z_0/2$$ = 1.58 Ω.
4. The resistor is in series, so the reciprocal form holds: $$Q = Z_0/R$$ = 1.22 Ω/0.1 Ω = 12.2.
5. $$Q = R/Z_0$$ = 39.2, so 1 V would grow to 39.2 V. The filter is least damped at light load: nothing may excite it near $$f_0$$ there, or damping is added that does not depend on the load.

</details>

## Where AIPE uses this

This inductor and capacitor are the output filter of [the switching cell](/academy/power-electronics/switching-cells-and-steady-state-balance/), which finds their ripple from the two balances. In [the buck converter](/academy/power-electronics/buck-converter-fundamentals/) a start-up without soft start peaks at 20.0 V, the peak computed here, and that lesson names the ringing of parasitic inductance and capacitance at the switch node as a loss. No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. Agarwal and J. H. Lang, *Foundations of Analog and Digital Electronic Circuits*, Morgan Kaufmann, 2005: the chapters on transients in second-order circuits and on resonance.
- J. W. Nilsson and S. A. Riedel, *Electric Circuits*, 11th edition, Pearson, 2019: the chapters on the natural and step responses of RLC circuits.
- MIT 6.002 — Circuits and Electronics (Spring 2007), https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Capacitors, inductors and RC/RL transients](/academy/foundations/capacitors-inductors-and-rc-rl-transients/). Next: [Periodic waveforms: average, RMS and harmonics](/academy/foundations/periodic-waveforms-average-rms-and-harmonics/).
