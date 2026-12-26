---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/ac-dc-and-dc-ac/single-phase-inverter-and-pwm.md
concept: single-phase-inverter-and-pwm
covers: []
domain: power-electronics
en_url: /academy/power-electronics/single-phase-inverter-and-pwm/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/single_phase_inverter.py
labs:
- labs/power-electronics/single_phase_inverter.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.inverters
next_links:
- title: 'Output filters: L, LC and LCL'
  url: /academy/power-electronics/output-filters-l-lc-lcl/
permalink: /academy/power-electronics/single-phase-inverter-and-pwm/
prerequisite_links:
- title: Sine-triangle PWM
  url: /academy/power-electronics/sine-triangle-pwm/
render_with_liquid: false
source_path: curriculum/power-electronics/ac-dc-and-dc-ac/single-phase-inverter-and-pwm.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 73ce73be992002b237955b9dab92ba8d083041edd0108e350839a48b2c528cd3
title: Single-phase half- and full-bridge inverter
track: ac-dc-and-dc-ac
translation_status: original
translations:
  en: /academy/power-electronics/single-phase-inverter-and-pwm/
  zh: /academy/power-electronics/single-phase-inverter-and-pwm-zh/
zh_url: /academy/power-electronics/single-phase-inverter-and-pwm-zh/
---

> Module: `pe.inverters` · Inverters and filters, lesson 1 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/power-electronics/single_phase_inverter.py`

One leg of the three-phase bridge is already an inverter. A second leg on the same DC link makes a better one, if the two are switched the right way.

## What you will be able to do

- Say what a half bridge and a full bridge can put out, and what their switches must block.
- Explain bipolar and unipolar PWM of a full bridge.
- Compare the spectra of the two, and the ripple current they drive through the same inductor.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/v2-bridges.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/v2-bridges.svg" alt="Two circuits: a half bridge with one leg and a split DC link, and a full bridge with two legs on one DC link, each with an inductor in series with the load" loading="lazy"></picture></figure>

*Figure 1. Half bridge and full bridge, each with an inductor in series with the load.*

A half bridge is one leg: its output is the top or the bottom of the DC link, measured against the midpoint of the link. With a link of $$V_{dc}$$ that is plus or minus half of it. A full bridge puts the load between two legs, so that the whole link voltage appears across it, in either direction, or zero when the outputs of both legs are at the same rail.

For the same output voltage the full bridge needs half the link voltage of the half bridge, and its switches block half as much.

## Bipolar and unipolar PWM

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/v2-waveforms.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/v2-waveforms.svg" alt="Three panels over four carrier periods: a triangular carrier with a reference and its inverse; the bipolar output, which jumps between plus and minus once per carrier period; the unipolar output, with two pulses between zero and plus per carrier period" loading="lazy"></picture></figure>

*Figure 2. Reference, carrier and output voltage of the full bridge near the crest of the reference.*

Each leg is switched by comparing a reference with a triangular carrier, as in [Sine-triangle PWM](/academy/power-electronics/sine-triangle-pwm/). With bipolar PWM the second leg does the opposite of the first, and the output jumps between $$+V_{dc}$$ and $$-V_{dc}$$. With unipolar PWM the second leg follows the inverted reference on the same carrier.

The two legs then switch at different instants. Between them both are at the same rail and the output is zero. Either way the fundamental has the peak

$$
\hat{V}_1 = M\,V_{dc}
$$

with the modulation index $$M$$. One leg alone gives $$M\,V_{dc}/2$$ against the midpoint of the link, and the full bridge takes the difference of two legs.

## Where the harmonics go

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/v2-spectra.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/v2-spectra.svg" alt="Two line spectra: with bipolar PWM a tall line at the switching frequency and further groups at its multiples; with unipolar PWM nothing at the switching frequency and a smaller first group at twice that frequency" loading="lazy"></picture></figure>

*Figure 3. Harmonics of the output voltage with bipolar and with unipolar PWM.*

With bipolar PWM the output is the voltage of one leg, doubled, and its harmonics sit around the switching frequency. With unipolar PWM the harmonics that both legs have in common cancel in the difference. Those around the switching frequency are among them.

The first group that remains lies at twice the switching frequency, although no switch works faster than before.

## Ripple in the inductor

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;v2-ripple&quot;,&quot;id&quot;:&quot;modulation&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Modulation index&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;v2-ripple.f01&quot;,&quot;value&quot;:&quot;0.20&quot;,&quot;alt&quot;:&quot;Modulation index 0.20: the ripple current is 7.96 A peak to peak with bipolar PWM and 1.27 A with unipolar PWM, whose largest harmonic is 76 V.&quot;,&quot;readouts&quot;:[[&quot;Ripple, bipolar&quot;,&quot;7.96 A&quot;],[&quot;Ripple, unipolar&quot;,&quot;1.27 A&quot;],[&quot;Largest harmonic, unipolar&quot;,&quot;76 V&quot;]]},{&quot;frame&quot;:&quot;v2-ripple.f02&quot;,&quot;value&quot;:&quot;0.40&quot;,&quot;alt&quot;:&quot;Modulation index 0.40: the ripple current is 7.96 A peak to peak with bipolar PWM and 1.91 A with unipolar PWM, whose largest harmonic is 130 V.&quot;,&quot;readouts&quot;:[[&quot;Ripple, bipolar&quot;,&quot;7.96 A&quot;],[&quot;Ripple, unipolar&quot;,&quot;1.91 A&quot;],[&quot;Largest harmonic, unipolar&quot;,&quot;130 V&quot;]]},{&quot;frame&quot;:&quot;v2-ripple.f03&quot;,&quot;value&quot;:&quot;0.60&quot;,&quot;alt&quot;:&quot;Modulation index 0.60: the ripple current is 7.96 A peak to peak with bipolar PWM and 1.99 A with unipolar PWM, whose largest harmonic is 148 V.&quot;,&quot;readouts&quot;:[[&quot;Ripple, bipolar&quot;,&quot;7.96 A&quot;],[&quot;Ripple, unipolar&quot;,&quot;1.99 A&quot;],[&quot;Largest harmonic, unipolar&quot;,&quot;148 V&quot;]]},{&quot;frame&quot;:&quot;v2-ripple&quot;,&quot;value&quot;:&quot;0.82&quot;,&quot;alt&quot;:&quot;Modulation index 0.82: the ripple current is 7.96 A peak to peak with bipolar PWM and 1.99 A with unipolar PWM, whose largest harmonic is 122 V.&quot;,&quot;readouts&quot;:[[&quot;Ripple, bipolar&quot;,&quot;7.96 A&quot;],[&quot;Ripple, unipolar&quot;,&quot;1.99 A&quot;],[&quot;Largest harmonic, unipolar&quot;,&quot;122 V&quot;]]},{&quot;frame&quot;:&quot;v2-ripple.f05&quot;,&quot;value&quot;:&quot;0.95&quot;,&quot;alt&quot;:&quot;Modulation index 0.95: the ripple current is 7.96 A peak to peak with bipolar PWM and 1.99 A with unipolar PWM, whose largest harmonic is 88 V.&quot;,&quot;readouts&quot;:[[&quot;Ripple, bipolar&quot;,&quot;7.96 A&quot;],[&quot;Ripple, unipolar&quot;,&quot;1.99 A&quot;],[&quot;Largest harmonic, unipolar&quot;,&quot;88 V&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/v2-ripple.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/v2-ripple.svg" alt="Two curves of ripple current against the modulation index: a high, nearly level one for bipolar PWM and a much lower one for unipolar PWM, each with a marker" loading="lazy"></picture></figure>

*Figure 4. Largest peak-to-peak ripple current in the inductor. On the AIPE website the modulation index can be changed.*

An inductor $$L$$ turns a voltage harmonic of frequency $$f_n$$ and peak $$\hat{V}_n$$ into a current of

$$
\hat{I}_n = \frac{\hat{V}_n}{2\pi\,f_n\,L}
$$

All harmonics together give a ripple whose largest peak-to-peak value is $$V_{dc}/(2\,L\,f_{sw})$$ with bipolar PWM, and $$V_{dc}/(8\,L\,f_{sw})$$ with unipolar PWM once $$M$$ is above one half. Unipolar PWM gains twice: its voltage steps are half as high, and they come twice as often.

The price lies in the average of the two output terminals, measured against the DC link. Bipolar PWM holds it still, because the terminals are always at opposite rails. Unipolar PWM makes it jump at the switching frequency, which matters where the DC side has a large capacitance to earth.

## What the switches see

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/v2-compare.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/v2-compare.svg" alt="Three pairs of bars for the half bridge and for the full bridge with bipolar and with unipolar PWM: the voltage a switch blocks and the step of the output voltage" loading="lazy"></picture></figure>

*Figure 5. Blocking voltage and output step of the three ways to make the same output.*

Every switch of a leg blocks the link voltage of that leg. The half bridge therefore asks for switches of the full link voltage and for a link with a midpoint, whose two capacitors carry the load current. The full bridge takes twice the switches at half the voltage.

## Worked example

A full bridge on a link of 400 V makes 231 V RMS at 50 Hz and switches at 10.05 kHz. That is the phase voltage of the three-phase inverter of the earlier lessons, and the inductor is their 2.5 mH. The values are assumed; ideal switches, no dead time.

1. Modulation index: 0.82, for a fundamental with a peak of 327 V. The three-phase lessons need slightly more, because there the bridge also supplies the voltage across the inductor.
2. Bipolar PWM: the output steps by 800 V, and its largest harmonic is 320 V.
3. Unipolar PWM: the largest harmonic is 122 V, in a pair at 20.05 kHz and 20.15 kHz.
4. Ripple current, peak to peak: 7.96 A with bipolar PWM and 1.99 A with unipolar PWM.

These are calculations on ideal switches, not a measurement; they describe no product.

## Try it

```sh
python labs/power-electronics/single_phase_inverter.py
python labs/power-electronics/single_phase_inverter.py --pulses 51
python labs/power-electronics/single_phase_inverter.py --v-out 150
```

The script needs only Python and uses no AIPE tool. It finds every switching instant, and checks its carrier harmonic against the closed form with a Bessel function.

Predict first: the carrier has 51 periods per output period instead of 201. Where does the first group of harmonics of unipolar PWM lie now, and what happens to the ripple current?

## Check yourself

1. A full bridge stands on a link of 350 V. What is the largest RMS value of a sinusoidal output it can make with this modulation?
2. Which link voltage does a half bridge need for the same output?
3. A full bridge switches at 16 kHz with unipolar PWM. Around which frequency does its first group of harmonics lie?
4. A harmonic of 100 V peak at 32 kHz meets an inductor of 1 mH. What current does it drive?
5. Why do the harmonics around the switching frequency vanish with unipolar PWM?

<details markdown="1"><summary>Answers</summary>

1. At a modulation index of one the peak equals the link voltage: 350 V/1.414 = 247 V.
2. Twice as much: 700 V.
3. Around twice the switching frequency: 32 kHz.
4. 100 V/(6.283 × 32 kHz × 1 mH) = 0.50 A peak.
5. Both legs use the same carrier, and their references are equal and opposite. The harmonics around the switching frequency come out the same in both legs, so they cancel in the difference of the two leg voltages, which is the output.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) models the three-phase two-level inverter with sine-triangle PWM, and the earlier inverter lessons compare their labs with it. Release v0.6.0 has no single-phase bridge and no unipolar PWM; it was read for this lesson and not run. The lab of this lesson takes its switching instants from the same shared code as those lessons and uses no AIPE tool.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on switch-mode DC-AC inverters.
- D. G. Holmes and T. A. Lipo, *Pulse Width Modulation for Power Converters: Principles and Practice*, Wiley-IEEE Press, 2003: modulation of single-phase bridges.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [What the switches and the DC link carry](/academy/power-electronics/inverter-device-and-dc-link-currents/). Next: [Output filters: L, LC and LCL](/academy/power-electronics/output-filters-l-lc-lcl/).
