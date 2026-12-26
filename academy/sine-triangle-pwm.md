---
academic_references:
- mit-6-622-2023
- mit-6-334-2007
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/ac-dc-and-dc-ac/sine-triangle-pwm.md
concept: sine-triangle-pwm
covers: []
domain: power-electronics
en_url: /academy/power-electronics/sine-triangle-pwm/
estimated_time: 40
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/inverter_spwm.py
labs:
- labs/power-electronics/inverter_spwm.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.inverters
next_links:
- title: 'More from the same DC bus: third-harmonic injection and space-vector modulation'
  url: /academy/power-electronics/third-harmonic-injection-and-svm/
permalink: /academy/power-electronics/sine-triangle-pwm/
prerequisite_links:
- title: 'From DC to three-phase AC: the two-level bridge'
  url: /academy/power-electronics/two-level-inverter-switching-states/
render_with_liquid: false
source_path: curriculum/power-electronics/ac-dc-and-dc-ac/sine-triangle-pwm.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: f43de1fd2c314c5da0e5abfd6d2252b6100f47d2fb6d0ac0674656cc4ae7cae3
title: Sine-triangle PWM
track: ac-dc-and-dc-ac
translation_status: original
translations:
  en: /academy/power-electronics/sine-triangle-pwm/
  zh: /academy/power-electronics/sine-triangle-pwm-zh/
zh_url: /academy/power-electronics/sine-triangle-pwm-zh/
---

<p class="academy-lesson-position">Lesson 2 of 4 · Three-phase inverter and modulation</p>

The bridge can only switch between two levels, yet the load should see a sine wave. Comparing a sine with a triangle is the simplest way to get there.

## What you will be able to do

- Find the modulation index an operating point needs and the fundamental voltage it gives.
- Say where the linear range ends and what that costs against six-step operation.
- Predict at which frequencies the harmonics appear and which of them reach the load.

## The key picture

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;l2-carrier-reference&quot;,&quot;id&quot;:&quot;modulation-index&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Modulation index M&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;l2-carrier-reference.f01&quot;,&quot;value&quot;:&quot;M = 0.20&quot;,&quot;alt&quot;:&quot;Modulation index 0.20: the fundamental of the pole voltage has a peak of 80 V and that of the line voltage is 98 V RMS. The duty cycle of the upper switch runs from 40 % to 60 %.&quot;,&quot;readouts&quot;:[[&quot;Pole voltage, fundamental peak&quot;,&quot;80 V&quot;],[&quot;Line voltage, fundamental RMS&quot;,&quot;98 V&quot;],[&quot;Duty cycle of the upper switch&quot;,&quot;40 % to 60 %&quot;]]},{&quot;frame&quot;:&quot;l2-carrier-reference.f02&quot;,&quot;value&quot;:&quot;M = 0.40&quot;,&quot;alt&quot;:&quot;Modulation index 0.40: the fundamental of the pole voltage has a peak of 160 V and that of the line voltage is 196 V RMS. The duty cycle of the upper switch runs from 30 % to 70 %.&quot;,&quot;readouts&quot;:[[&quot;Pole voltage, fundamental peak&quot;,&quot;160 V&quot;],[&quot;Line voltage, fundamental RMS&quot;,&quot;196 V&quot;],[&quot;Duty cycle of the upper switch&quot;,&quot;30 % to 70 %&quot;]]},{&quot;frame&quot;:&quot;l2-carrier-reference.f03&quot;,&quot;value&quot;:&quot;M = 0.60&quot;,&quot;alt&quot;:&quot;Modulation index 0.60: the fundamental of the pole voltage has a peak of 240 V and that of the line voltage is 294 V RMS. The duty cycle of the upper switch runs from 20 % to 80 %.&quot;,&quot;readouts&quot;:[[&quot;Pole voltage, fundamental peak&quot;,&quot;240 V&quot;],[&quot;Line voltage, fundamental RMS&quot;,&quot;294 V&quot;],[&quot;Duty cycle of the upper switch&quot;,&quot;20 % to 80 %&quot;]]},{&quot;frame&quot;:&quot;l2-carrier-reference&quot;,&quot;value&quot;:&quot;M = 0.84&quot;,&quot;alt&quot;:&quot;Modulation index 0.84: the fundamental of the pole voltage has a peak of 335 V and that of the line voltage is 410 V RMS. The duty cycle of the upper switch runs from 8 % to 92 %.&quot;,&quot;readouts&quot;:[[&quot;Pole voltage, fundamental peak&quot;,&quot;335 V&quot;],[&quot;Line voltage, fundamental RMS&quot;,&quot;410 V&quot;],[&quot;Duty cycle of the upper switch&quot;,&quot;8 % to 92 %&quot;]]},{&quot;frame&quot;:&quot;l2-carrier-reference.f05&quot;,&quot;value&quot;:&quot;M = 1.00&quot;,&quot;alt&quot;:&quot;Modulation index 1.00: the fundamental of the pole voltage has a peak of 400 V and that of the line voltage is 490 V RMS. The duty cycle of the upper switch runs from 0 % to 100 %.&quot;,&quot;readouts&quot;:[[&quot;Pole voltage, fundamental peak&quot;,&quot;400 V&quot;],[&quot;Line voltage, fundamental RMS&quot;,&quot;490 V&quot;],[&quot;Duty cycle of the upper switch&quot;,&quot;0 % to 100 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l2-carrier-reference.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l2-carrier-reference.svg" alt="A sinusoidal reference and a triangular carrier on top; below, the two-level pole voltage whose local average follows the reference" loading="lazy"></picture></figure>

*Figure 1. Each leg compares its reference with a common triangular carrier: upper switch on while the reference is above the carrier. On the AIPE website the modulation index can be changed.*

## The duty cycle follows the reference

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l2-duty-cycle.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l2-duty-cycle.svg" alt="One carrier period with a constant reference of 0.4: the upper switch is on for 70 percent of the period" loading="lazy"></picture></figure>

*Figure 2. Inside one carrier period the reference is almost constant.*

Let the reference $$m$$ lie between −1 and +1, the carrier's range. The upper switch is then on for the fraction

$$
d = \frac{1 + m}{2}
$$

of the carrier period $$T_{sw}$$. The pole voltage averaged over that period is $$(2d - 1)V_{dc}/2 = m\,V_{dc}/2$$. So the reference is a scaled copy of the voltage we want, and the bridge reproduces it on average.

## Modulation index and fundamental

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l2-linear-range.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l2-linear-range.svg" alt="The fundamental line-to-line RMS voltage rises linearly with the modulation index up to M = 1 and 490 V for an 800 V DC link" loading="lazy"></picture></figure>

*Figure 3. Fundamental line voltage against modulation index for $$V_{dc}$$ = 800 V.*

With a reference $$m_a = M\cos\omega t$$ the fundamental of the phase voltage has the peak value $$M\,V_{dc}/2$$. This defines the **modulation index** $$M$$ used in this module. In line-to-line RMS terms:

$$
V_{ll,1} = \frac{\sqrt 3}{2\sqrt 2}\,M\,V_{dc} \approx 0.612\,M\,V_{dc}
$$

The relation is linear only while the reference stays inside the carrier, $$M \le 1$$. At $$M = 1$$ the bridge delivers $$\pi/4$$ = 78.5 % of the six-step fundamental from lesson 1. Check which definition a text uses before comparing numbers: some refer $$M$$ to the six-step value, and peak, RMS, phase and line values differ by $$\sqrt 2$$ and $$\sqrt 3$$.

## Where the harmonics go

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l2-spectrum.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l2-spectrum.svg" alt="Spectrum of the line voltage: the fundamental, then nothing until sideband groups around 201 and 402 times the fundamental frequency" loading="lazy"></picture></figure>

*Figure 4. Harmonics for 201 carrier periods per fundamental period (10.05 kHz at 50 Hz).*

The switching adds harmonics, but not near the fundamental. They sit in groups around multiples of the switching frequency: at $$f_{sw} \pm 2f$$, at $$2f_{sw} \pm f$$, and so on.

The component exactly at $$f_{sw}$$ is the largest harmonic in the pole voltage. It is identical in all three legs because they share one carrier, so it cancels in the line voltage. The same holds for sidebands offset by a multiple of $$3f$$, such as $$2f_{sw} \pm 3f$$; without a neutral connection none of them drives a current.

## Why the current is smooth

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l2-current-ripple.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l2-current-ripple.svg" alt="The phase current over one period: a sinusoid with a small switching ripple" loading="lazy"></picture></figure>

*Figure 5. Phase current at the worked-example point.*

The line voltage is still a train of pulses; here its total harmonic distortion is 87 % of the fundamental. The load inductance decides what becomes of it: its impedance $$2\pi f L$$ is about 200 times larger at the switching frequency than at 50 Hz.

The ripple current is therefore small and falls with $$1/(L\,f_{sw})$$. This is the trade the designer makes: a higher switching frequency or a larger inductor for less ripple.

## Worked example

A bridge with $$V_{dc}$$ = 800 V feeds 10 kW at power factor 0.9 lagging into a 400 V, 50 Hz three-phase source through 2.5 mH per phase, switching at 10.05 kHz. The current is counted out of the bridge and lags the source voltage.

1. Source phase voltage, peak: $$E = \sqrt 2 \times 400/\sqrt 3$$ = 326.6 V.
2. Phase current, peak, from $$P = \tfrac32 E\,\hat I\cos\varphi$$: $$\hat I$$ = 22.68 A.
3. Inductor: its voltage $$\omega L\,\hat I$$ is 17.8 V peak, a quarter of the fundamental period ahead of the current.
4. Bridge voltage, as a phasor sum: $$\hat U = \lvert E + j\omega L\,\hat I\,e^{-j\varphi}\rvert$$ = 334.7 V.
5. Modulation index: $$M = \hat U/(V_{dc}/2)$$ = 334.7/400 = 0.837.
6. Margin: at $$M = 1$$ this DC link reaches a fundamental of 489.9 V line-to-line RMS.

The lab generates the switching instants and reads back the same phase fundamental. It also prints the harmonic groups around the carrier frequency and its multiples, and the current ripple, 0.74 A RMS.

Model results with ideal switches and no dead time, not measurements.

## Try it

```sh
python labs/power-electronics/inverter_spwm.py
python labs/power-electronics/inverter_spwm.py --v-dc 700
python labs/power-electronics/inverter_spwm.py --pulses 99
```

Standard-library Python. If AIPE Electrical Design is installed, the script also compares its result with that package and prints the differences; if not, it says that this part was skipped. Predict first: what happens to $$M$$ at 700 V, and to the ripple at 99 pulses?

## Check yourself

1. $$V_{dc}$$ = 600 V and $$M$$ = 0.9. What is the fundamental line-to-line RMS voltage?
2. The reference is +0.5 during a carrier period. For what fraction is the upper switch on, and what is the average pole voltage for $$V_{dc}$$ = 800 V?
3. Switching at 10.05 kHz with a 50 Hz output: at which frequencies are the largest line-voltage harmonics?
4. Why does the harmonic at exactly the switching frequency not appear in the phase current?
5. The switching frequency is doubled and nothing else changes. What happens to the fundamental and to the ripple current?

<details markdown="1"><summary>Answers</summary>

1. 0.6124 × 0.9 × 600 = 331 V.
2. $$d$$ = (1 + 0.5)/2 = 0.75; average 0.5 × 400 = +200 V.
3. Around the switching frequency at 10.05 kHz ± 100 Hz (9.95 and 10.15 kHz), and around twice the switching frequency at 20.1 kHz ± 50 Hz.
4. It has the same magnitude and phase in all three legs. It is a common-mode voltage: it cancels in the line voltages, and without a neutral connection it cannot drive a current.
5. The fundamental does not change; it depends on $$M$$ and $$V_{dc}$$ only. The ripple is roughly halved.

</details>

## Where AIPE uses this

The three-phase inverter unit of [AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) does exactly this calculation: from DC-link voltage, source voltage, power, power factor and inductance it finds the modulation index, refuses $$M > 1$$ and solves the switched circuit. Its 10 kW reference point is the worked example above, and its command `aipe-electrical inverter-sim crosscheck --point 10kw --out DIR` runs the same circuit in ngspice.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- D. G. Holmes and T. A. Lipo, *Pulse Width Modulation for Power Converters: Principles and Practice*, Wiley-IEEE Press, 2003: the harmonic analysis of naturally sampled PWM.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/
- MIT 6.334 — Power Electronics (Spring 2007), https://ocw.mit.edu/courses/6-334-power-electronics-spring-2007/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [The two-level bridge](/academy/power-electronics/two-level-inverter-switching-states/). Next: [Third-harmonic injection and space-vector modulation](/academy/power-electronics/third-harmonic-injection-and-svm/).
