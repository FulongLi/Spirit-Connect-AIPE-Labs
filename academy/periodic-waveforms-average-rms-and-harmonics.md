---
academic_references:
- mit-6-002-2007
- mit-6-003-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/circuits/periodic-waveforms-average-rms-and-harmonics.md
concept: periodic-waveforms-average-rms-and-harmonics
covers: []
domain: foundations
en_url: /academy/foundations/periodic-waveforms-average-rms-and-harmonics/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/periodic_waveforms.py
labs:
- labs/foundations/periodic_waveforms.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: beginner
math: true
module: f.ac
next_links:
- title: Complex numbers for AC circuits
  url: /academy/foundations/complex-numbers-for-ac-circuits/
permalink: /academy/foundations/periodic-waveforms-average-rms-and-harmonics/
prerequisite_links:
- title: Capacitors, inductors and RC/RL transients
  url: /academy/foundations/capacitors-inductors-and-rc-rl-transients/
render_with_liquid: false
source_path: curriculum/foundations/circuits/periodic-waveforms-average-rms-and-harmonics.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 03a9cdaa663362bf0b8d6423b056f1bf9db6b74d42788764aed6dd12398be8ad
title: 'Periodic waveforms: average, RMS and harmonics'
track: circuits
translation_status: original
translations:
  en: /academy/foundations/periodic-waveforms-average-rms-and-harmonics/
  zh: /academy/foundations/periodic-waveforms-average-rms-and-harmonics-zh/
zh_url: /academy/foundations/periodic-waveforms-average-rms-and-harmonics-zh/
---

<p class="academy-lesson-position">Lesson 1 of 3 · Waveforms and AC</p>

A converter makes its voltages by switching, so its waveforms are rectangles and triangles that repeat. Its average, its RMS value and the sines it is made of say what such a waveform does to a circuit.

## What you will be able to do

- Compute the average and the RMS value of rectangular, triangular and sinusoidal waveforms.
- Say which of the two numbers a filter, a resistor and a fuse respond to.
- Read a spectrum: which sinusoids a repeating waveform is made of.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a3-three-numbers.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a3-three-numbers.svg" alt="A voltage that is 24 V for half of each period and zero otherwise, with its average at 12 V and its RMS value at 16.97 V drawn as two horizontal lines" loading="lazy"></picture></figure>

*Figure 1. One waveform and two of its numbers. They answer different questions.*

## The average: what a filter keeps

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a3-average.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a3-average.svg" alt="The rectangular voltage with its average: the area above the average in each pulse equals the area missing below it between the pulses" loading="lazy"></picture></figure>

*Figure 2. The average as the level that makes the areas equal.*

A waveform repeats with the period $$T$$; its frequency is $$f = 1/T$$. The average is the area under one period divided by the period:

$$
\bar{x} = \frac{1}{T}\int_0^{T} x\,\mathrm{d}t
$$

A rectangle that is at $$V$$ for the share $$D$$ of the period, its duty cycle, and at zero otherwise has the average $$D\,V$$. The average is what a low-pass filter lets through, and what carries power from a DC source.

## The RMS value: what heats

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a3-rms.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a3-rms.svg" alt="Above, the rectangular voltage; below, its square with a dashed line at the average of the square, whose root is 16.97 V" loading="lazy"></picture></figure>

*Figure 3. Square, average, root.*

The power in a resistor is $$v^2/R$$ at every instant, so its average follows the average of the square. The RMS value (root mean square) is the constant value that would heat the resistor equally:

$$
X_{rms} = \sqrt{\frac{1}{T}\int_0^{T} x^2\,\mathrm{d}t}
$$

For the rectangle it is $$V\sqrt{D}$$, above the average $$D\,V$$ because $$\sqrt{D}$$ is larger than $$D$$. For a sine it is the peak divided by $$\sqrt 2$$. Conductors, windings and fuses are sized by RMS current.

## Ripple and chopping

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a3-ripple.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a3-ripple.svg" alt="Above, a current of 2.5 A with a small triangular ripple. Below, the same current flowing only during the first half of each period, with its average of 1.25 A and its RMS value of 1.77 A" loading="lazy"></picture></figure>

*Figure 4. The inductor current of a converter, and the part of it that one switch carries.*

A waveform is its average plus an alternating part. The square of the average and the square of the RMS value of the alternating part add:

$$
X_{rms}^2 = \bar{x}^2 + X_{ac,rms}^2
$$

A triangle of peak-to-peak value $$\Delta$$ has the RMS value $$\Delta/(2\sqrt 3)$$, so a small ripple adds almost nothing. Chopping does: a steady current $$I$$ that flows only for the share $$D$$ of the time has the average $$D\,I$$ but the RMS value $$\sqrt{D}\,I$$.

## A waveform is a sum of sines

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a3-harmonic-sum.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a3-harmonic-sum.svg" alt="One period of a square wave between plus and minus 12 V, and three curves that approach it: one sine, then with the third harmonic, then with the fifth" loading="lazy"></picture></figure>

*Figure 5. Building a square wave from its first harmonics.*

Any repeating waveform is its average plus sines at the frequency $$f$$ and its whole multiples. The sine at $$f$$ is the fundamental; the others are the harmonics. For a symmetrical square wave of amplitude $$A$$ only the odd ones exist, with the peak values

$$
\hat{X}_n = \frac{4A}{n\pi}, \qquad n = 1, 3, 5, \dots
$$

Sharp edges need high harmonics. That is why a switched voltage disturbs circuits far above its switching frequency.

## Reading a spectrum

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;a3-spectrum&quot;,&quot;id&quot;:&quot;duty&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Duty cycle of the rectangle&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;a3-spectrum.f01&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;Duty cycle 10 percent: the bar of the average is 2.4 V high, the fundamental 4.72 V and the second harmonic 4.49 V. The harmonic of order 10 is missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;2.4 V&quot;],[&quot;Fundamental&quot;,&quot;4.72 V&quot;],[&quot;2nd harmonic&quot;,&quot;4.49 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum.f02&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;Duty cycle 20 percent: the bar of the average is 4.8 V high, the fundamental 8.98 V and the second harmonic 7.27 V. The harmonics of order 5, 10 and 15 are missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;4.8 V&quot;],[&quot;Fundamental&quot;,&quot;8.98 V&quot;],[&quot;2nd harmonic&quot;,&quot;7.27 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum.f03&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;Duty cycle 30 percent: the bar of the average is 7.2 V high, the fundamental 12.36 V and the second harmonic 7.27 V. The harmonic of order 10 is missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;7.2 V&quot;],[&quot;Fundamental&quot;,&quot;12.36 V&quot;],[&quot;2nd harmonic&quot;,&quot;7.27 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum.f04&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;Duty cycle 40 percent: the bar of the average is 9.6 V high, the fundamental 14.53 V and the second harmonic 4.49 V. The harmonics of order 5, 10 and 15 are missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;9.6 V&quot;],[&quot;Fundamental&quot;,&quot;14.53 V&quot;],[&quot;2nd harmonic&quot;,&quot;4.49 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;Duty cycle 50 percent: the bar of the average is 12.0 V high, the fundamental 15.28 V and the second harmonic 0.00 V. The even multiples are missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;12.0 V&quot;],[&quot;Fundamental&quot;,&quot;15.28 V&quot;],[&quot;2nd harmonic&quot;,&quot;0.00 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum.f06&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;Duty cycle 60 percent: the bar of the average is 14.4 V high, the fundamental 14.53 V and the second harmonic 4.49 V. The harmonics of order 5, 10 and 15 are missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;14.4 V&quot;],[&quot;Fundamental&quot;,&quot;14.53 V&quot;],[&quot;2nd harmonic&quot;,&quot;4.49 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum.f07&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;Duty cycle 70 percent: the bar of the average is 16.8 V high, the fundamental 12.36 V and the second harmonic 7.27 V. The harmonic of order 10 is missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;16.8 V&quot;],[&quot;Fundamental&quot;,&quot;12.36 V&quot;],[&quot;2nd harmonic&quot;,&quot;7.27 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum.f08&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;Duty cycle 80 percent: the bar of the average is 19.2 V high, the fundamental 8.98 V and the second harmonic 7.27 V. The harmonics of order 5, 10 and 15 are missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;19.2 V&quot;],[&quot;Fundamental&quot;,&quot;8.98 V&quot;],[&quot;2nd harmonic&quot;,&quot;7.27 V&quot;]]},{&quot;frame&quot;:&quot;a3-spectrum.f09&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;Duty cycle 90 percent: the bar of the average is 21.6 V high, the fundamental 4.72 V and the second harmonic 4.49 V. The harmonic of order 10 is missing.&quot;,&quot;readouts&quot;:[[&quot;Average&quot;,&quot;21.6 V&quot;],[&quot;Fundamental&quot;,&quot;4.72 V&quot;],[&quot;2nd harmonic&quot;,&quot;4.49 V&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a3-spectrum.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a3-spectrum.svg" alt="A bar chart of the 24 V rectangle: 12 V at zero frequency, 15.3 V at the fundamental, then smaller bars at the odd multiples" loading="lazy"></picture></figure>

*Figure 6. The rectangle of Figure 1 as a spectrum. On the AIPE website the duty cycle can be changed.*

A spectrum draws one bar per component: the average at zero frequency, then the harmonics. An inductor or a filter treats each bar separately, because it reacts differently at each frequency.

Figure 6 draws peak values. A harmonic's RMS value is its peak divided by $$\sqrt 2$$; the squares of these RMS values and of the average add up to the square of the RMS value of the waveform.

## Worked example

A voltage that is 24 V for half of every 10 μs, and a current of 2.5 A with a triangular ripple of 0.4 A peak to peak.

1. Average voltage: 24 V × 0.5 = 12 V.
2. RMS voltage: 24 V × $$\sqrt{0.5}$$ = 16.97 V. Its alternating part alone has 12 V RMS.
3. Ripple: 0.4 A/$$(2\sqrt 3)$$ = 0.115 A RMS. With the average, the current has 2.503 A RMS.
4. The same current through a switch that conducts during the 24 V part only: average 1.25 A, RMS value 1.77 A.
5. Fundamental of the voltage, at 100 kHz: 4 × 12 V/π = 15.28 V peak. Third harmonic: 5.09 V.

A calculation on ideal shapes, not a measurement.

## Try it

```sh
python labs/foundations/periodic_waveforms.py
python labs/foundations/periodic_waveforms.py --duty 0.25
python labs/foundations/periodic_waveforms.py --ripple 2.0
```

The script needs only Python. It samples each waveform, computes the average, the RMS value and the harmonics from the samples, and stops with an error if they disagree with the closed forms.

Predict first: at a duty cycle of 0.25 the rectangle is no longer symmetrical. Which harmonics appear that were absent at 0.5? With a ripple of 2 A, the switch current is no longer steady while it flows: is its RMS value still $$\sqrt{D}\,I$$?

## Check yourself

1. A voltage is 48 V for 30 % of the period and zero otherwise. What are its average and its RMS value?
2. A sine has an RMS value of 230 V. What is its peak, and what is its average over a period?
3. A current of 10 A carries a triangular ripple of 3 A peak to peak. What is its RMS value?
4. A switch carries 10 A for 20 % of the time. What are the average and the RMS value of its current?
5. A square wave of ±100 V at 20 kHz: at which frequencies are its first three components, and how large are they?

<details markdown="1"><summary>Answers</summary>

1. Average: 0.3 × 48 V = 14.4 V. RMS: 48 V × $$\sqrt{0.3}$$ = 26.3 V.
2. Peak: 230 V × $$\sqrt 2$$ = 325 V. The average over a full period is zero.
3. Ripple: 3 A/$$(2\sqrt 3)$$ = 0.87 A RMS. Total: $$\sqrt{10^2 + 0.87^2}$$ = 10.04 A.
4. Average: 0.2 × 10 A = 2 A. RMS: $$\sqrt{0.2}$$ × 10 A = 4.47 A.
5. At 20 kHz, 60 kHz and 100 kHz, with peaks of 4 × 100 V/π = 127 V, 42 V and 25 V.

</details>

## Where AIPE uses this

The switch-node voltage and the inductor current of [the switching cell](/academy/power-electronics/switching-cells-and-steady-state-balance/) are the rectangle and the triangle of this lesson. Average and RMS currents of each switch position are what [AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/component-stress.md) reports as component stress, and the spectrum returns in [Sine-triangle PWM](/academy/power-electronics/sine-triangle-pwm/). The lab of this lesson uses no AIPE tool.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. Agarwal and J. H. Lang, *Foundations of Analog and Digital Electronic Circuits*, Morgan Kaufmann, 2005: the chapter on sinusoidal steady state and power.
- A. V. Oppenheim and A. S. Willsky, *Signals and Systems*, 2nd edition, Prentice Hall, 1997: the chapter on Fourier series of periodic signals.
- MIT 6.002 — Circuits and Electronics (Spring 2007), https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/
- MIT 6.003 — Signals and Systems (Fall 2011), https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [RLC circuits and resonance](/academy/foundations/rlc-circuits-and-resonance/). Next: [Complex numbers for AC circuits](/academy/foundations/complex-numbers-for-ac-circuits/).
