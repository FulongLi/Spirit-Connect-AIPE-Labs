---
academic_references:
- mit-6-003-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/signals/transfer-functions-and-bode-plots.md
concept: transfer-functions-and-bode-plots
covers: []
domain: foundations
en_url: /academy/foundations/transfer-functions-and-bode-plots/
estimated_time: 60
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/transfer_functions.py
labs:
- labs/foundations/transfer_functions.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: f.signals
next_links:
- title: Feedback, loop gain and stability margins
  url: /academy/foundations/feedback-loop-gain-and-stability-margins/
permalink: /academy/foundations/transfer-functions-and-bode-plots/
prerequisite_links:
- title: Phasors, impedance and AC power
  url: /academy/foundations/phasors-impedance-and-ac-power/
- title: RLC circuits and resonance
  url: /academy/foundations/rlc-circuits-and-resonance/
render_with_liquid: false
source_path: curriculum/foundations/signals/transfer-functions-and-bode-plots.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 204729714b297771a870c452ff5cd8d2658a1a9bf0d1f9a3125876159d17facd
title: Transfer functions and Bode plots
track: signals-and-control
translation_status: original
translations:
  en: /academy/foundations/transfer-functions-and-bode-plots/
  zh: /academy/foundations/transfer-functions-and-bode-plots-zh/
zh_url: /academy/foundations/transfer-functions-and-bode-plots-zh/
---

> Module: `f.signals` · Signals and feedback, lesson 1 · Level: undergraduate · Suggested time: 60 minutes · Lab: `labs/foundations/transfer_functions.py`

Put a sine into a circuit of resistors, capacitors and inductors, and a sine of the same frequency comes out. A transfer function says, for every frequency at once, how much smaller and how much later.

## What you will be able to do

- Write the transfer function of a simple circuit with the variable $$s$$, and find its poles and zeros.
- Sketch gain in decibels and phase in degrees against frequency from corner frequencies, slopes and a quality factor.
- Say how much of a given frequency an LC filter lets through.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-sine.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-sine.svg" alt="Two sine curves of the same frequency over two periods: the input with a peak of 1 V, and the output, smaller and shifted to the right" loading="lazy"></picture></figure>

*Figure 1. An RC low-pass of 4.8 Ω and 100 μF at 332 Hz. For 1 V at the input the output is 0.71 V, and it comes 45° later.*

## From jω to s

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-pole.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-pole.svg" alt="Left: two crosses on the negative real axis of a plane. Right: two decaying exponential curves, the faster one belonging to the cross farther left" loading="lazy"></picture></figure>

*Figure 2. The pole of the RC low-pass for two resistances, and the decay it stands for.*

The lesson on phasors gave a capacitor the impedance $$1/(j\omega C)$$, with $$\omega = 2\pi f$$ the angular frequency in rad/s. Write $$s$$ for $$j\omega$$. The RC low-pass is a voltage divider, and the ratio of its output to its input is its transfer function:

$$
H(s) = \frac{1/(sC)}{R + 1/(sC)} = \frac{1}{1 + sRC}
$$

The capacitor law $$i = C\,\mathrm{d}v/\mathrm{d}t$$ holds for any waveform, and taking a derivative becomes a multiplication by $$s$$: $$H(s)$$ is the differential equation of the circuit written as algebra. For a sine put $$s = j\omega$$, and the size of $$H$$ is the ratio of the amplitudes and its angle the phase shift.

In general $$s$$ may be any complex number, and the signal it stands for is $$e^{st}$$: a steady sine for $$s = j\omega$$ on the imaginary axis, a decaying exponential for $$s$$ on the negative real axis. A value of $$s$$ that makes the denominator zero is a pole. Here it lies at $$s = -1/(RC)$$, and the step response of the lesson on transients decays as $$e^{-t/RC}$$: a pole is the decay rate of the circuit's own transient.

## Decibels and logarithmic axes

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-decibels.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-decibels.svg" alt="The same gain curve twice: on linear axes it hugs the two axes, on logarithmic axes in decibels it is flat and then falls in a straight line" loading="lazy"></picture></figure>

*Figure 3. The gain of the same RC low-pass, drawn twice.*

Gains and frequencies span many powers of ten, which linear axes squeeze into a corner. So the frequency axis is made logarithmic, with equal steps for equal ratios; a factor of ten is called a decade. The gain is given in decibels:

$$
G_{\mathrm{dB}} = 20\,\log_{10}\lvert H \rvert
$$

The factor 20 belongs to ratios of voltages or currents. Worth knowing: a ratio of 10 is 20 dB, 100 is 40 dB, 2 is 6.0 dB, and $$1/\sqrt{2}$$ is −3.0 dB. Multiplying gains adds their decibels; a gain below 1 is negative.

## The Bode plot of one pole

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;s1-corner&quot;,&quot;id&quot;:&quot;resistance&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Resistance&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;s1-corner.f01&quot;,&quot;value&quot;:&quot;1.2 Ω&quot;,&quot;alt&quot;:&quot;With 1.2 ohms the time constant is 0.12 milliseconds and the corner stands at 1326 hertz: the gain is flat below it and falls by 20 decibels per decade above it; the phase is minus 45 degrees there.&quot;,&quot;readouts&quot;:[[&quot;Time constant&quot;,&quot;0.12 ms&quot;],[&quot;Corner frequency&quot;,&quot;1326 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner.f02&quot;,&quot;value&quot;:&quot;2.4 Ω&quot;,&quot;alt&quot;:&quot;With 2.4 ohms the time constant is 0.24 milliseconds and the corner stands at 663 hertz: the gain is flat below it and falls by 20 decibels per decade above it; the phase is minus 45 degrees there.&quot;,&quot;readouts&quot;:[[&quot;Time constant&quot;,&quot;0.24 ms&quot;],[&quot;Corner frequency&quot;,&quot;663 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner&quot;,&quot;value&quot;:&quot;4.8 Ω&quot;,&quot;alt&quot;:&quot;With 4.8 ohms the time constant is 0.48 milliseconds and the corner stands at 332 hertz: the gain is flat below it and falls by 20 decibels per decade above it; the phase is minus 45 degrees there.&quot;,&quot;readouts&quot;:[[&quot;Time constant&quot;,&quot;0.48 ms&quot;],[&quot;Corner frequency&quot;,&quot;332 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner.f04&quot;,&quot;value&quot;:&quot;9.6 Ω&quot;,&quot;alt&quot;:&quot;With 9.6 ohms the time constant is 0.96 milliseconds and the corner stands at 166 hertz: the gain is flat below it and falls by 20 decibels per decade above it; the phase is minus 45 degrees there.&quot;,&quot;readouts&quot;:[[&quot;Time constant&quot;,&quot;0.96 ms&quot;],[&quot;Corner frequency&quot;,&quot;166 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner.f05&quot;,&quot;value&quot;:&quot;19.2 Ω&quot;,&quot;alt&quot;:&quot;With 19.2 ohms the time constant is 1.92 milliseconds and the corner stands at 83 hertz: the gain is flat below it and falls by 20 decibels per decade above it; the phase is minus 45 degrees there.&quot;,&quot;readouts&quot;:[[&quot;Time constant&quot;,&quot;1.92 ms&quot;],[&quot;Corner frequency&quot;,&quot;83 Hz&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-corner.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-corner.svg" alt="Gain and phase of an RC low-pass over a logarithmic frequency axis, each with its straight-line asymptotes dashed and a dot at the corner frequency" loading="lazy"></picture></figure>

*Figure 4. Gain and phase of the RC low-pass; on the AIPE website the resistance can be changed.*

Gain and phase drawn this way are a Bode plot. The size of $$1/(1 + j\omega RC)$$ is close to 1 while $$\omega RC$$ is small and close to $$1/(\omega RC)$$ once it is large: flat, then falling by 20 dB per decade. The two straight lines meet at the corner frequency

$$
f_c = \frac{1}{2\pi RC}
$$

which is 332 Hz here. At the corner the exact curve lies 3.0 dB below the lines, its largest distance from them. The phase goes from 0° to −90° and is −45° at the corner; a straight line from $$f_c/10$$ to $$10 f_c$$ is never more than 5.7° away from it.

## Two poles

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;s1-damping&quot;,&quot;id&quot;:&quot;load&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Load resistance&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;s1-damping.f01&quot;,&quot;value&quot;:&quot;0.6 Ω&quot;,&quot;alt&quot;:&quot;With a load of 0.6 ohms the quality factor is 0.49: the filter is so heavily damped that the gain has no peak and never rises above 0 decibels; at the resonant frequency it is −6.2 decibels.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.49&quot;],[&quot;Gain at resonance&quot;,&quot;−6.2 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f02&quot;,&quot;value&quot;:&quot;1.2 Ω&quot;,&quot;alt&quot;:&quot;With a load of 1.2 ohms the quality factor is 0.98: at the resonant frequency the gain is −0.2 decibels, close to the top of a peak, before it falls by 40 decibels per decade.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.98&quot;],[&quot;Gain at resonance&quot;,&quot;−0.2 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f03&quot;,&quot;value&quot;:&quot;2.4 Ω&quot;,&quot;alt&quot;:&quot;With a load of 2.4 ohms the quality factor is 1.96: at the resonant frequency the gain is 5.8 decibels, close to the top of a peak, before it falls by 40 decibels per decade.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;1.96&quot;],[&quot;Gain at resonance&quot;,&quot;5.8 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping&quot;,&quot;value&quot;:&quot;4.8 Ω&quot;,&quot;alt&quot;:&quot;With a load of 4.8 ohms the quality factor is 3.92: at the resonant frequency the gain is 11.9 decibels, close to the top of a peak, before it falls by 40 decibels per decade.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;3.92&quot;],[&quot;Gain at resonance&quot;,&quot;11.9 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f05&quot;,&quot;value&quot;:&quot;9.6 Ω&quot;,&quot;alt&quot;:&quot;With a load of 9.6 ohms the quality factor is 7.84: at the resonant frequency the gain is 17.9 decibels, close to the top of a peak, before it falls by 40 decibels per decade.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;7.84&quot;],[&quot;Gain at resonance&quot;,&quot;17.9 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f06&quot;,&quot;value&quot;:&quot;19.2 Ω&quot;,&quot;alt&quot;:&quot;With a load of 19.2 ohms the quality factor is 15.68: at the resonant frequency the gain is 23.9 decibels, close to the top of a peak, before it falls by 40 decibels per decade.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;15.68&quot;],[&quot;Gain at resonance&quot;,&quot;23.9 dB&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-damping.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-damping.svg" alt="Gain and phase of an LC filter with its load: a peak near 1.3 kHz with a dot at the resonant frequency, then a straight fall along a dashed line, and a phase that turns from 0 to minus 180 degrees" loading="lazy"></picture></figure>

*Figure 5. The output filter of the small converter, 150 μH and 100 μF, with a load of 4.8 Ω; on the AIPE website the load can be changed.*

The output filter of the small converter is again a voltage divider, with $$sL$$ above and the capacitor in parallel with the load $$R$$ below:

$$
H(s) = \frac{1}{1 + s\,\dfrac{L}{R} + s^2 LC}
$$

The denominator is zero for two values of $$s$$: two poles. Far above them the term with $$s^2$$ rules, so the gain falls by 40 dB per decade and the phase ends at −180°. In between stands the resonance of the lesson [RLC circuits and resonance](/academy/foundations/rlc-circuits-and-resonance/), with its natural frequency $$f_0$$, here called the resonant frequency, and its quality factor:

$$
f_0 = \frac{1}{2\pi\sqrt{LC}}, \qquad Q = R\,\sqrt{\frac{C}{L}}
$$

At $$f_0$$ the gain is exactly $$Q$$. The peak lies slightly below $$f_0$$ and slightly above $$Q$$; for $$Q$$ below $$1/\sqrt{2}$$ there is none. A light load means little damping and a high peak.

## A zero does the opposite of a pole

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-zero.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-zero.svg" alt="Gain and phase of the LC filter with an ideal capacitor and with a series resistance: above about 80 kHz the second gain curve falls half as steeply and its phase climbs back to minus 90 degrees" loading="lazy"></picture></figure>

*Figure 6. The same filter with an ideal capacitor, and with 20 mΩ in series with it (assumed, describes no product).*

A real capacitor has a small resistance $$r$$ in series, its equivalent series resistance. Its impedance becomes $$r + 1/(sC)$$, and the numerator of $$H(s)$$ gains the factor $$1 + s\,rC$$, while the denominator hardly changes. A value of $$s$$ that makes the numerator zero is a zero, and its corner frequency is

$$
f_z = \frac{1}{2\pi rC}
$$

Above it this factor rises by 20 dB per decade and adds up to 90° of phase: it undoes one of the two poles. A transfer function is a product of such factors, so their decibels and their degrees add, and each corner bends the slope by 20 dB per decade.

## Worked example

The output filter of the small converter: 150 μH, 100 μF and a load of 4.8 Ω. Its input is a rectangle of 24 V at 100 kHz with a duty cycle of 0.5.

1. Resonant frequency: $$f_0 = 1/(2\pi\sqrt{LC})$$ = 1.30 kHz.
2. Quality factor: $$Q = R\sqrt{C/L}$$ = 3.92. That is the gain at $$f_0$$, 11.9 dB.
3. The rectangle holds a sine at the switching frequency, its fundamental. For a high level $$V$$ and a duty cycle $$D$$ its peak is $$(2V/\pi)\sin(\pi D)$$ = 15.28 V.
4. At 100 kHz the gain of the filter is −75.4 dB. Of the fundamental, a peak of 2.58 mV is left at the output.
5. With 20 mΩ in series with the capacitor the zero stands at 79.6 kHz. The gain at 100 kHz rises to −71.4 dB, and a peak of 4.13 mV is left.

Stepped in time by the lab, the same circuits give the same amplitudes and phases. A calculation on ideal elements, not a measurement.

## Try it

```sh
python labs/foundations/transfer_functions.py
python labs/foundations/transfer_functions.py --resistance 9.6
python labs/foundations/transfer_functions.py --esr 0.05
```

The numbers of this lesson stand under `one_pole`, `two_poles`, `zero` and `switching`, the comparison with the stepped circuits under `time_domain`.

Predict first, then run the second command: what does twice the load resistance do to the resonant frequency, the quality factor and the gain at 100 kHz?

## Check yourself

1. A gain is 0.05. What is it in decibels?
2. An RC low-pass has 1 kΩ and 10 nF. Where is its corner frequency? What are its gain and phase at ten times that frequency?
3. A filter has 10 μH and 47 μF and a load of 1 Ω. What are its resonant frequency and its quality factor?
4. By how much does that filter attenuate 500 kHz, read from the asymptote?
5. Why does the series resistance of the capacitor make an LC filter worse at high frequencies?

<details markdown="1"><summary>Answers</summary>

1. $$20\log_{10} 0.05$$ = −26.0 dB.
2. $$f_c = 1/(2\pi RC)$$ = 15.9 kHz. At 159 kHz the asymptote gives −20 dB and the phase is close to −90° (exactly −84.3°).
3. $$f_0 = 1/(2\pi\sqrt{LC})$$ = 7.34 kHz and $$Q = R\sqrt{C/L}$$ = 2.17.
4. Above $$f_0$$ the gain falls by 40 dB per decade: $$-40\log_{10}(500/7.34)$$ = −73.3 dB.
5. Above the zero the capacitor looks like its resistance, which no longer falls with frequency. Only the inductor still acts, so the gain falls by 20 dB per decade instead of 40 and more of the switching frequency gets through.

</details>

## Where AIPE uses this

The next lesson reads the stability of a loop from the same plot. [The dq frame and the current loop](/academy/power-electronics/dq-frame-and-current-loop/) writes the inductor of the inverter as the one-pole transfer function $$1/(R + sL)$$ and gives its controller a zero that sits on that pole.

Two lessons build on this one: [Averaging and the small-signal model of the buck converter](/academy/power-electronics/averaging-and-the-buck-small-signal-model/) and [Voltage-mode control and compensator design](/academy/power-electronics/voltage-mode-control-and-compensator-design/). No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. V. Oppenheim and A. S. Willsky with S. H. Nawab, *Signals and Systems*, 2nd edition, Prentice Hall, 1997: the chapters on the Laplace transform and on frequency response.
- A. Agarwal and J. H. Lang, *Foundations of Analog and Digital Electronic Circuits*, Morgan Kaufmann, 2005: the chapters on the sinusoidal steady state, impedance and frequency response, and on resonance.
- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapter on converter transfer functions.
- MIT 6.003 — Signals and Systems (Fall 2011), https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Vectors, matrices and state space](/academy/foundations/vectors-matrices-and-state-space/). Next: [Feedback, loop gain and stability margins](/academy/foundations/feedback-loop-gain-and-stability-margins/).
