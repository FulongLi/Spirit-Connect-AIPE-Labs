---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/practical-design/conducted-emi-and-filter-design.md
concept: conducted-emi-and-filter-design
covers: []
domain: power-electronics
en_url: /academy/power-electronics/conducted-emi-and-filter-design/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/emi_conducted.py
labs:
- labs/power-electronics/emi_conducted.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.emi-pcb
next_links:
- title: Grounding and shielding
  url: /academy/power-electronics/grounding-and-shielding/
permalink: /academy/power-electronics/conducted-emi-and-filter-design/
prerequisite_links:
- title: Switching loops and PCB layout
  url: /academy/power-electronics/switching-loops-and-pcb-layout/
render_with_liquid: false
source_path: curriculum/power-electronics/practical-design/conducted-emi-and-filter-design.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 95395f27293c666f03803f7e2264ad469500b98b2fe6b42e7341ebd6d12b9808
title: Conducted EMI and filter design
track: practical-design
translation_status: original
translations:
  en: /academy/power-electronics/conducted-emi-and-filter-design/
  zh: /academy/power-electronics/conducted-emi-and-filter-design-zh/
zh_url: /academy/power-electronics/conducted-emi-and-filter-design-zh/
---

<p class="academy-lesson-position">Lesson 2 of 3 · EMI and PCB design</p>

A converter that works can still disturb everything else on its supply, through the two wires that feed it. This lesson estimates that noise and sizes a first filter against it; it prepares for the laboratory and does not replace it.

## What you will be able to do

- Separate conducted noise into differential mode and common mode and name their sources.
- Estimate the level of a harmonic on a supply line.
- Size an L-C filter for a required attenuation and say where parasitics end its effect.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e2-paths.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e2-paths.svg" alt="A schematic: two supply lines run to a converter; from each line a resistor of 50 ohms goes to a chassis conductor, and a dashed stray capacitance joins the converter to the chassis. Arrows show the differential-mode current going out on one line and back on the other, and the common-mode current going out on both lines and back along the chassis through the stray capacitance" loading="lazy"></picture></figure>

*Figure 1. The two noise paths: differential mode between the supply lines, common mode through the chassis and the stray capacitance.*

Conducted noise is read as a voltage across a defined measuring impedance on each supply line. Real set-ups and limits are defined by EMC standards such as CISPR, and none is reproduced here: this model assumes 50 Ω from each line to chassis.

Differential-mode current returns on the other line: the two impedances in series, 100 Ω. Common-mode current returns through the chassis: the two in parallel, 25 Ω.

## The differential-mode source

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e2-dm-source.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e2-dm-source.svg" alt="Above, a pulse train: during 5 microseconds of every 10 the current rises from 2.3 to 2.7 A, otherwise it is zero. Below, its harmonics from 100 kHz to 20 MHz under an envelope that falls by 20 dB per decade, then by 40 dB per decade" loading="lazy"></picture></figure>

*Figure 2. The current of the upper switch and its harmonics, with the envelope that bounds them; a calculation.*

The running design is the [switching cell](/academy/power-electronics/switching-cells-and-steady-state-balance/): 24 V to 12 V, 2.5 A, 100 kHz. Its input current is that of the upper switch: a train of pulses, and so a sum of harmonics, as the lesson on [periodic waveforms](/academy/foundations/periodic-waveforms-average-rms-and-harmonics/) showed.

Take a pulse of largest value $$I$$, in A, that lasts $$t_{on}$$ of the period $$T$$ with edges of duration $$t_e$$, all in s. The amplitude $$\hat{I}$$ of its harmonic at the frequency $$f$$, in Hz, stays below

$$
\hat{I}(f)
$$

$$
{} \le 2 I\,\frac{t_{on}}{T}\,\min\!\left(1, \frac{1}{\pi f t_{on}}\right)
$$

$$
{} \times \min\!\left(1, \frac{1}{\pi f t_e}\right)
$$

With an assumed edge of 40 ns this envelope is flat, falls by 20 dB per decade above 63.7 kHz and by 40 dB per decade above 7.96 MHz.

The input capacitor, assumed 10 μF with 50 mΩ in series, takes almost all of this current. What each harmonic leaves across it drives the lines, and each measuring impedance reads half.

## The common-mode source

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e2-cm-source.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e2-cm-source.svg" alt="Above, the switch-node voltage rises from 0 to 24 V in 40 ns, and during that time 12 mA flow through the stray capacitance. Below, the odd harmonics of that current: all close to 192 microamperes up to 7.96 MHz, then falling" loading="lazy"></picture></figure>

*Figure 3. One edge of the switch node, the current it drives through the stray capacitance, and the harmonics of that current; a calculation.*

The switch node jumps by the input voltage at every edge. A stray capacitance $$C_s$$, in F, from that node to chassis then carries the common-mode current

$$
i_{CM} = C_s\,\frac{\mathrm{d}v_{sw}}{\mathrm{d}t}
$$

where $$v_{sw}$$ is the switch-node voltage, in V. With an assumed 20 pF that is 12 mA during each edge. Below the edge corner its harmonics do not fall: the voltage harmonics do, but the capacitance passes more as the frequency rises.

## Noise against a limit

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e2-limit.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e2-limit.svg" alt="Level on a supply line against frequency from 100 kHz to 20 MHz: the differential mode falls from 99 dB above a microvolt, the common mode stays near 71; the dashed limit lies at 52 from 250 kHz to 20 MHz, and at 300 kHz arrows show the attenuation each mode needs" loading="lazy"></picture></figure>

*Figure 4. Both modes without a filter against the assumed limit; the arrows show the attenuation needed at the lowest harmonic inside the range of the limit.*

A level $$N$$ is the RMS voltage $$V$$ of one harmonic in decibels above one microvolt:

$$
N = 20\log_{10}\frac{V}{1\ \mathrm{\mu V}}\ \ \mathrm{dB\mu V}
$$

The limit $$N_{lim}$$ of this lesson is assumed and taken from no standard: 52 dBμV, flat, from 250 kHz to 20 MHz. A filter must attenuate a harmonic by

$$
A = N - N_{lim} + M
$$

The margin $$M$$ is 6 dB here, because two equal contributions in phase add up to 6 dB more than one.

## A filter for the attenuation

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;e2-filter&quot;,&quot;id&quot;:&quot;dm-inductance&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Inductance of the differential-mode filter&quot;,&quot;default&quot;:6,&quot;steps&quot;:[{&quot;frame&quot;:&quot;e2-filter.f01&quot;,&quot;value&quot;:&quot;1 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 1 μH: corner at 107.3 kHz, attenuation at 300 kHz with parasitics 16.8 dB, below the assumed limit by −13.9 dB: above the assumed limit.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;16.8 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;−13.9 dB&quot;],[&quot;Verdict&quot;,&quot;above the assumed limit&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f02&quot;,&quot;value&quot;:&quot;1.5 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 1.5 μH: corner at 87.6 kHz, attenuation at 300 kHz with parasitics 20.8 dB, below the assumed limit by −9.9 dB: above the assumed limit.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;20.8 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;−9.9 dB&quot;],[&quot;Verdict&quot;,&quot;above the assumed limit&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f03&quot;,&quot;value&quot;:&quot;2.2 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 2.2 μH: corner at 72.3 kHz, attenuation at 300 kHz with parasitics 24.4 dB, below the assumed limit by −6.3 dB: above the assumed limit.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;24.4 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;−6.3 dB&quot;],[&quot;Verdict&quot;,&quot;above the assumed limit&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f04&quot;,&quot;value&quot;:&quot;3.3 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 3.3 μH: corner at 59.1 kHz, attenuation at 300 kHz with parasitics 28.2 dB, below the assumed limit by −2.6 dB: above the assumed limit.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;28.2 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;−2.6 dB&quot;],[&quot;Verdict&quot;,&quot;above the assumed limit&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f05&quot;,&quot;value&quot;:&quot;4.7 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 4.7 μH: corner at 49.5 kHz, attenuation at 300 kHz with parasitics 31.4 dB, below the assumed limit by 0.6 dB: limit met, margin not.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;31.4 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;0.6 dB&quot;],[&quot;Verdict&quot;,&quot;limit met, margin not&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f06&quot;,&quot;value&quot;:&quot;6.8 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 6.8 μH: corner at 41.1 kHz, attenuation at 300 kHz with parasitics 34.7 dB, below the assumed limit by 3.9 dB: limit met, margin not.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;34.7 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;3.9 dB&quot;],[&quot;Verdict&quot;,&quot;limit met, margin not&quot;]]},{&quot;frame&quot;:&quot;e2-filter&quot;,&quot;value&quot;:&quot;10 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 10 μH: corner at 33.9 kHz, attenuation at 300 kHz with parasitics 38.1 dB, below the assumed limit by 7.3 dB: limit and margin met.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;38.1 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;7.3 dB&quot;],[&quot;Verdict&quot;,&quot;limit and margin met&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f08&quot;,&quot;value&quot;:&quot;15 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 15 μH: corner at 27.7 kHz, attenuation at 300 kHz with parasitics 41.6 dB, below the assumed limit by 10.9 dB: limit and margin met.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;41.6 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;10.9 dB&quot;],[&quot;Verdict&quot;,&quot;limit and margin met&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f09&quot;,&quot;value&quot;:&quot;22 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 22 μH: corner at 22.9 kHz, attenuation at 300 kHz with parasitics 45.0 dB, below the assumed limit by 14.3 dB: limit and margin met.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;45.0 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;14.3 dB&quot;],[&quot;Verdict&quot;,&quot;limit and margin met&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f10&quot;,&quot;value&quot;:&quot;33 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 33 μH: corner at 18.7 kHz, attenuation at 300 kHz with parasitics 48.5 dB, below the assumed limit by 17.8 dB: limit and margin met.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;48.5 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;17.8 dB&quot;],[&quot;Verdict&quot;,&quot;limit and margin met&quot;]]},{&quot;frame&quot;:&quot;e2-filter.f11&quot;,&quot;value&quot;:&quot;47 μH&quot;,&quot;alt&quot;:&quot;Differential-mode filter with 47 μH: corner at 15.7 kHz, attenuation at 300 kHz with parasitics 51.6 dB, below the assumed limit by 20.9 dB: limit and margin met.&quot;,&quot;readouts&quot;:[[&quot;Attenuation at 300 kHz&quot;,&quot;51.6 dB&quot;],[&quot;Below the assumed limit&quot;,&quot;20.9 dB&quot;],[&quot;Verdict&quot;,&quot;limit and margin met&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e2-filter.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e2-filter.svg" alt="Attenuation of the differential-mode filter against frequency from 10 kHz to 20 MHz: with ideal parts it dips below zero at the corner and then rises by 40 dB per decade; with parasitics it stops rising near 1 MHz and stays around 70 dB" loading="lazy"></picture></figure>

*Figure 5. Attenuation of the differential-mode filter with ideal parts and with assumed parasitics. On the AIPE website the inductance can be changed.*

An inductor $$L_f$$ in series and a capacitor $$C_f$$ across the lines divide the noise voltage. Above their corner frequency $$f_c$$ the attenuation rises by 40 dB per decade:

$$
f_c = \frac{1}{2\pi\sqrt{L_f C_f}}
$$

$$
A(f) \approx 40\log_{10}\frac{f}{f_c}\ \mathrm{dB}
$$

A harmonic at $$f_h$$ that needs $$A$$ asks for $$f_c \le f_h / 10^{A/40}$$. Noise falls with frequency while attenuation rises, so the lowest harmonic inside the range decides.

For the common mode the inductor is a choke and the capacitors go from each line to chassis. They must stay small: in mains-fed equipment the mains voltage drives a current through them, which safety standards limit. At 24 V the cap is an allowance of the equipment the converter is built into, here 2.4 nF in all (assumed, taken from no standard).

A real inductor has stray capacitance and a real capacitor stray inductance: above their self-resonance each acts as the other, and the attenuation stops rising. The lab assumes 10 pF across each inductor and 5 nH in series with each capacitor; its `ASSUMED` list holds the loss terms. At its corner an undamped filter amplifies and can disturb the control loop, which [Input filter design and its interaction with the control loop](/academy/power-electronics/input-filter-design-and-loop-interaction/) treats.

## Before and after

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e2-after.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e2-after.svg" alt="Level on a supply line against frequency, without and with the two filters: without them both modes lie above the limit of 52 at 300 kHz; with them the differential mode is 7.3 dB and the common mode 9.4 dB below it there, and both fall further towards 20 MHz" loading="lazy"></picture></figure>

*Figure 6. Both modes before and after filtering, with the assumed parasitics, against the assumed limit; a model.*

With both filters every harmonic inside the range lies below the assumed limit. At 20 MHz the common-mode filter attenuates by 46.9 dB where ideal parts would give 100.4 dB.

This is a model for sizing a first filter, not a prediction of a measured spectrum and not compliance guidance. A real spectrum is measured in an EMC laboratory, and the layout of the [previous lesson](/academy/power-electronics/switching-loops-and-pcb-layout/) decides much of it.

## Worked example

The running design with the lab's assumed values, which describe no product.

1. Differential mode: the third harmonic, at 300 kHz, is the lowest inside the range. Its 0.375 A RMS across the 72.9 mΩ of the input capacitor leave 82.7 dBμV on a line.
2. Common mode: 136 μA RMS through 25 Ω give 70.6 dBμV there.
3. To lie below the limit by the margin, the two modes need 36.7 dB and 24.6 dB.
4. Differential-mode filter: with an assumed 2.2 μF the smallest available inductor that gives 36.7 dB is 10 μH, a corner of 33.9 kHz.
5. Common-mode filter: the assumed allowance permits 1 nF from each line to chassis, and the two act in parallel. Sized the same way, the choke is 3.3 mH.
6. With the lab's assumed parasitics the modes stay 7.3 dB and 9.4 dB below the limit at 300 kHz.

A model with assumed values, not a measurement and not compliance guidance.

## Try it

```sh
python labs/power-electronics/emi_conducted.py
python labs/power-electronics/emi_conducted.py --edge-time 10e-9
python labs/power-electronics/emi_conducted.py --dm-inductance 2.2e-6 --no-sweep
```

The script needs only Python. It checks its Fourier series against a sampled waveform and its pulse train against the switching-cell lab, and reports the comparison with an AIPE tool as skipped: none models conducted noise.

Predict first: the second command makes the edges four times faster. Which harmonics rise, and must a filter change?

## Check yourself

1. Why does the differential-mode current meet 100 Ω in the model and the common-mode current 25 Ω?
2. A harmonic has 2 mV RMS on a supply line. What is its level?
3. A pulse train has an on-time of 2 μs and edges of 25 ns. Where are the two corners of its envelope?
4. A harmonic at 450 kHz needs 30 dB of attenuation. Where must the corner of an L-C filter lie, and which inductance goes with 1 μF?
5. Assume the equipment allows 2.4 nF from the supply lines to chassis in all, and capacitors come as 0.68 nF, 1 nF and 1.5 nF. Which pair fits, and which inductance puts the corner at 60 kHz?

<details markdown="1"><summary>Answers</summary>

1. The differential-mode current goes out through one measuring impedance and back through the other: two of 50 Ω in series. The common-mode current divides between the two lines and returns through the chassis: two of 50 Ω in parallel.
2. $$20\log_{10}(2\ \mathrm{mV}/1\ \mathrm{\mu V})$$ = 66.0 dBμV.
3. $$1/(\pi t_{on})$$ = 159 kHz and $$1/(\pi t_e)$$ = 12.7 MHz.
4. At or below 450 kHz/10^(30/40) = 80.0 kHz. Then $$L_f = 1/((2\pi f_c)^2 C_f)$$ = 3.96 μH, and the next larger available value is taken.
5. Two of 1 nF, 2 nF in all; two of 1.5 nF would exceed the allowance. Then $$L = 1/((2\pi f_c)^2 C)$$ = 3.52 mH. The capacitance cannot grow, so a low corner needs millihenries where the differential-mode filter needs microhenries.

</details>

## Where AIPE uses this

No AIPE tool models conducted noise or sizes an EMI filter yet. The [AIPE PCB Agent](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/scope-and-limits.md) lists EMC among what it does not check; its [buck simulation](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/automation/simulation/buck_stage.py) holds an L-C input filter but computes no noise spectrum.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- H. W. Ott, *Electromagnetic Compatibility Engineering*, Wiley, 2009: conducted emissions of switched-mode power supplies, differential-mode and common-mode filters.
- C. R. Paul, *Introduction to Electromagnetic Compatibility*, 2nd edition, Wiley, 2006: spectra of trapezoidal waveforms and conducted emissions.
- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapter on input filter design.

Previous: [Switching loops and PCB layout](/academy/power-electronics/switching-loops-and-pcb-layout/). Next: [Grounding and shielding](/academy/power-electronics/grounding-and-shielding/).
