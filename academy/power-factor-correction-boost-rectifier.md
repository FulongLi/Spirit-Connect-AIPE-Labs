---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/ac-dc-and-dc-ac/power-factor-correction-boost-rectifier.md
concept: power-factor-correction-boost-rectifier
covers: []
domain: power-electronics
en_url: /academy/power-electronics/power-factor-correction-boost-rectifier/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/pfc_boost.py
labs:
- labs/power-electronics/pfc_boost.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.rectifiers
next_links:
- title: 'From DC to three-phase AC: the two-level bridge'
  url: /academy/power-electronics/two-level-inverter-switching-states/
permalink: /academy/power-electronics/power-factor-correction-boost-rectifier/
prerequisite_links:
- title: Diode rectifiers, single- and three-phase
  url: /academy/power-electronics/diode-rectifiers-single-and-three-phase/
- title: 'The boost converter: a higher voltage from a lower one'
  url: /academy/power-electronics/boost-converter-fundamentals/
render_with_liquid: false
source_path: curriculum/power-electronics/ac-dc-and-dc-ac/power-factor-correction-boost-rectifier.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: f09f7bbdaa0a92a93c8c4c4d61e16859a34131753c93d18d730ab43162a800c6
title: Power factor correction with a boost rectifier
track: ac-dc-and-dc-ac
translation_status: original
translations:
  en: /academy/power-electronics/power-factor-correction-boost-rectifier/
  zh: /academy/power-electronics/power-factor-correction-boost-rectifier-zh/
zh_url: /academy/power-electronics/power-factor-correction-boost-rectifier-zh/
---

> Module: `pe.rectifiers` · Rectifiers and power factor correction, lesson 2 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/pfc_boost.py`

A diode bridge with a capacitor draws its current in pulses. Put a boost converter between the bridge and the capacitor, and the same load draws a sine.

## What you will be able to do

- Explain how the duty cycle of a boost stage makes the line current follow the line voltage.
- Find the ripple of the inductor current over the line period and the ripple of the output voltage at twice the line frequency.
- Name what keeps the power factor of such a stage below one, and when each cause matters.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/p2-circuit.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/p2-circuit.svg" alt="A circuit: line, filter capacitor and diode bridge, followed by a boost stage of inductor, switch, diode and output capacitor; the control is not drawn" loading="lazy"></picture></figure>

*Figure 1. Boost rectifier. The control is not drawn: a fast loop shapes the inductor current and a slow loop holds the output voltage.*

Behind the bridge stands no capacitor, only the inductor of a boost converter. The inductor current is the line current, rectified. A controller that makes this current proportional to the rectified line voltage makes the whole stage look like a resistor to the grid.

A boost stage can do that at every instant of the line period, because its input voltage may be anything below its output voltage, down to zero. A second, slow loop sets the size of the current so that the output voltage stays at its value. A small capacitor in front of the bridge keeps the switching ripple from the line.

## The duty cycle follows the line

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/p2-line.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/p2-line.svg" alt="Two panels over a half line period: the rectified line voltage and the inductor current as half sines in phase, below the output voltage; and the duty cycle, which is one at the zero crossings and lowest at the crest" loading="lazy"></picture></figure>

*Figure 2. Line voltage, average inductor current and duty cycle over a half line period.*

[The boost converter](/academy/power-electronics/boost-converter-fundamentals/) keeps the balance $$v_{in} = (1-d)\,V_{out}$$. The line voltage changes so slowly against the switching period that the balance holds at every instant:

$$
d(t) = 1 - \frac{\hat{V}\,\lvert\sin\omega t\rvert}{V_{out}}
$$

The current loop finds this duty cycle by itself: it compares the inductor current with a reference in the shape of the rectified sine and corrects the duty cycle until they agree. The output voltage must lie above the peak of the line voltage.

## Ripple on top of the sine

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;p2-ripple&quot;,&quot;id&quot;:&quot;power&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Load&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;p2-ripple.f01&quot;,&quot;value&quot;:&quot;100 W&quot;,&quot;alt&quot;:&quot;Load of 100 W: the sine of the inductor current peaks at 0.61 A, the current is discontinuous for 95 per cent of the period, and the power factor with the filter capacitor is 0.986.&quot;,&quot;readouts&quot;:[[&quot;Peak of the sine&quot;,&quot;0.61 A&quot;],[&quot;Discontinuous&quot;,&quot;95 %&quot;],[&quot;Power factor&quot;,&quot;0.986&quot;]]},{&quot;frame&quot;:&quot;p2-ripple.f02&quot;,&quot;value&quot;:&quot;200 W&quot;,&quot;alt&quot;:&quot;Load of 200 W: the sine of the inductor current peaks at 1.23 A, the current is discontinuous for 55 per cent of the period, and the power factor with the filter capacitor is 0.997.&quot;,&quot;readouts&quot;:[[&quot;Peak of the sine&quot;,&quot;1.23 A&quot;],[&quot;Discontinuous&quot;,&quot;55 %&quot;],[&quot;Power factor&quot;,&quot;0.997&quot;]]},{&quot;frame&quot;:&quot;p2-ripple.f03&quot;,&quot;value&quot;:&quot;300 W&quot;,&quot;alt&quot;:&quot;Load of 300 W: the sine of the inductor current peaks at 1.84 A, the current is discontinuous for 36 per cent of the period, and the power factor with the filter capacitor is 0.998.&quot;,&quot;readouts&quot;:[[&quot;Peak of the sine&quot;,&quot;1.84 A&quot;],[&quot;Discontinuous&quot;,&quot;36 %&quot;],[&quot;Power factor&quot;,&quot;0.998&quot;]]},{&quot;frame&quot;:&quot;p2-ripple.f04&quot;,&quot;value&quot;:&quot;500 W&quot;,&quot;alt&quot;:&quot;Load of 500 W: the sine of the inductor current peaks at 3.07 A, the current is discontinuous for 4 per cent of the period, and the power factor with the filter capacitor is 0.999.&quot;,&quot;readouts&quot;:[[&quot;Peak of the sine&quot;,&quot;3.07 A&quot;],[&quot;Discontinuous&quot;,&quot;4 %&quot;],[&quot;Power factor&quot;,&quot;0.999&quot;]]},{&quot;frame&quot;:&quot;p2-ripple.f05&quot;,&quot;value&quot;:&quot;750 W&quot;,&quot;alt&quot;:&quot;Load of 750 W: the sine of the inductor current peaks at 4.61 A, the current is discontinuous for 0 per cent of the period, and the power factor with the filter capacitor is 1.000.&quot;,&quot;readouts&quot;:[[&quot;Peak of the sine&quot;,&quot;4.61 A&quot;],[&quot;Discontinuous&quot;,&quot;0 %&quot;],[&quot;Power factor&quot;,&quot;1.000&quot;]]},{&quot;frame&quot;:&quot;p2-ripple&quot;,&quot;value&quot;:&quot;1000 W&quot;,&quot;alt&quot;:&quot;Load of 1000 W: the sine of the inductor current peaks at 6.15 A, the current is discontinuous for 0 per cent of the period, and the power factor with the filter capacitor is 1.000.&quot;,&quot;readouts&quot;:[[&quot;Peak of the sine&quot;,&quot;6.15 A&quot;],[&quot;Discontinuous&quot;,&quot;0 %&quot;],[&quot;Power factor&quot;,&quot;1.000&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/p2-ripple.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/p2-ripple.svg" alt="A half sine inside a shaded band: the average inductor current and the range of the current within a switching period, widest at about two fifths of the way to the crest" loading="lazy"></picture></figure>

*Figure 3. Inductor current and its ripple band over a half line period. On the AIPE website the load can be changed.*

Within each switching period the inductor current rises and falls, as in any boost converter. With the inductance $$L$$ and the switching frequency $$f_{sw}$$ its ripple is

$$
\Delta i_L = \frac{v_{in}\,d}{L\,f_{sw}}, \qquad \Delta i_{L,max} = \frac{V_{out}}{4\,L\,f_{sw}}
$$

The largest value occurs where the line voltage is half the output voltage, if its peak reaches that far. At light load the sine is smaller than the ripple near the zero crossings, and the current becomes discontinuous there. It stays continuous everywhere only while the peak of the sine is at least $$\hat{V}/(2\,L\,f_{sw})$$.

## Power comes in pulses

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/p2-power.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/p2-power.svg" alt="Two panels over a half line period: the power from the line swings between zero and twice the load power around the constant load power; the output voltage deviates from its average by one full sine" loading="lazy"></picture></figure>

*Figure 4. Power from the line, power of the load and the ripple of the output voltage.*

A sinusoidal current in phase with a sinusoidal voltage delivers the power

$$
p(t) = 2\,P\,\sin^2\omega t
$$

which swings at twice the line frequency between zero and twice its average. The load takes its power evenly. The output capacitor $$C$$ holds the difference, and its voltage swings by

$$
\Delta V_{out} = \frac{P}{\omega\,C\,V_{out}}
$$

from its lowest to its highest value. This is the reason for the large capacitor of every single-phase rectifier, and no control can remove it.

## What keeps the power factor below one

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/p2-limits.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/p2-limits.svg" alt="Two curves against the load: the power factor with the filter capacitor, close to one and falling at light load, and the share of the period in which the current is discontinuous, zero above about half load" loading="lazy"></picture></figure>

*Figure 5. Power factor with the filter capacitor alone, and the share of the period with discontinuous current.*

Four things stand between this stage and a power factor of one. The capacitor of the input filter, 1 μF in the lab, draws a small current that leads the voltage; it does not shrink with the load. The switching ripple must be kept from the line by that filter.

At light load the current is discontinuous for part of the period, where a simple controller no longer shapes it well. And the voltage loop must be slow: if it follows the ripple of Figure 4, it distorts the reference of the current with a third harmonic.

## Worked example

A boost rectifier on 230 V for 400 V and 1 kW, with 500 μH, 470 μF and 100 kHz. The values are assumed and describe no product.

1. Line current: 4.35 A RMS with a peak of 6.15 A.
2. Duty cycle at the crest of the line voltage: 0.19.
3. Inductor ripple: at most 2.0 A, where the line voltage is 200 V.
4. Output: the diode delivers 2.5 A on average, and the output voltage has a ripple of 16.9 V at 100 Hz.
5. Light load: below 529 W the current is discontinuous near the zero crossings.

These are calculations on ideal elements with an ideal current loop, not a measurement.

## Try it

```sh
python labs/power-electronics/pfc_boost.py
python labs/power-electronics/pfc_boost.py --power 300
python labs/power-electronics/pfc_boost.py --capacitance 220e-6
```

The script needs only Python and uses no AIPE tool. It steps the inductor current through every switching period of a half line period and checks that its average follows the sine and that the capacitor shows the ripple of the formula.

Predict first: the load is 300 W instead of 1 kW. Does the largest ripple of the inductor current change, and does the ripple of the output voltage?

## Check yourself

1. A boost rectifier on 120 V regulates 200 V. What is its duty cycle at the crest of the line voltage?
2. It delivers 600 W. What are the RMS value and the peak of its line current?
3. Its inductor has 300 μH and it switches at 100 kHz. What is the largest ripple of the inductor current?
4. The line frequency is 60 Hz and the output capacitor 680 μF. What is the ripple of the output voltage?
5. Why can a faster voltage loop not remove this ripple?

<details markdown="1"><summary>Answers</summary>

1. The peak is 1.414 × 120 V = 170 V, so the duty cycle is 1 − 170/200 = 0.15.
2. 600 W/120 V = 5.0 A RMS, and 1.414 × 5.0 A = 7.07 A at the peak.
3. 200 V/(4 × 300 μH × 100 kHz) = 1.67 A.
4. 600 W/(377 rad/s × 680 μF × 200 V) = 11.7 V.
5. The ripple is the energy that the line delivers unevenly and the load takes evenly; it must be stored somewhere. A loop that held the output voltage still would have to draw constant power from the line, and then the line current would not be a sine.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/tree/v0.6.0) sizes the inductor and the capacitor of a boost stage from a constant input voltage; the [lesson on the boost converter](/academy/power-electronics/boost-converter-fundamentals/) compares its lab with that function. Release v0.6.0 has no model of a boost stage on a rectified line: no line period, no current loop and no power factor. It was read for this lesson and not run, and no other AIPE tool computes a power-factor-correction stage today.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapter on pulse-width modulated rectifiers.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on utility interface and harmonics.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Diode rectifiers, single- and three-phase](/academy/power-electronics/diode-rectifiers-single-and-three-phase/). Next: [From DC to three-phase AC: the two-level bridge](/academy/power-electronics/two-level-inverter-switching-states/).
