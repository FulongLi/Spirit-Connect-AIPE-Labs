---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/isolated-and-resonant/llc-gain-curve-fundamentals.md
concept: llc-gain-curve-fundamentals
covers: []
domain: power-electronics
en_url: /academy/power-electronics/llc-gain-curve-fundamentals/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/llc_gain_curve.py
labs:
- labs/power-electronics/llc_gain_curve.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.resonant
next_links:
- title: From specification to design review
  url: /academy/power-electronics/converter-specification-to-design-review/
permalink: /academy/power-electronics/llc-gain-curve-fundamentals/
prerequisite_links:
- title: 'Soft switching: ZVS and ZCS'
  url: /academy/power-electronics/soft-switching-zvs-and-zcs/
render_with_liquid: false
source_path: curriculum/power-electronics/isolated-and-resonant/llc-gain-curve-fundamentals.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: a64515e121e9734b64ed7d1e1d867bf92df3196f63a432fa0ea0fc2bab55d685
title: LLC gain curve fundamentals
track: isolated-and-resonant
translation_status: original
translations:
  en: /academy/power-electronics/llc-gain-curve-fundamentals/
  zh: /academy/power-electronics/llc-gain-curve-fundamentals-zh/
zh_url: /academy/power-electronics/llc-gain-curve-fundamentals-zh/
---

> Module: `pe.resonant` · Resonant and soft-switched converters, lesson 2 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/llc_gain_curve.py`

An LLC converter has no duty cycle to turn. It sets its output voltage by moving its switching frequency along a curve, and that curve is the whole design.

## What you will be able to do

- Name the three elements of the LLC tank and say where its series resonance lies.
- Sketch the gain against frequency for a light and a heavy load, by the fundamental approximation.
- Place an operating point on the curve and say on which side of it the bridge switches softly.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/llc-gain/g1-circuit.narrow.svg"><img src="/assets/academy/power-electronics/llc-gain/g1-circuit.svg" alt="A circuit: a DC source and a leg of two switches; from the midpoint a capacitor and an inductor in series to the primary of a transformer, with a second inductor across that winding; a bridge of four diodes, a capacitor and a load on the secondary" loading="lazy"></picture></figure>

*Figure 1. Half-bridge LLC converter: series capacitor, series inductor and the magnetising inductance of the transformer.*

The leg, a half bridge, puts a square wave between zero and the input voltage $$V_{in}$$ on the tank. The tank is a capacitor $$C_r$$ and an inductor $$L_r$$ in series, followed by the magnetising inductance $$L_m$$ of the transformer, which lies across the primary winding. The names of the three give the converter its own: L, L, C.

The series capacitor blocks the average of the square wave, so the tank works with half of $$V_{in}$$. Near the resonance of $$C_r$$ and $$L_r$$ it passes little but the fundamental of the square wave. The fundamental approximation keeps only that sine wave, and treats everything behind the transformer as one resistor.

The output capacitor holds the voltage, and the rectifier applies it with the sign of the current. The fundamental of that square wave is in phase with the current, so to a sine wave the rectifier looks like a resistor. With the turns ratio $$n$$ of primary to secondary turns and the load resistance $$R$$, the tank sees

$$
R_{ac} = \frac{8\,n^2}{\pi^2}\,R
$$

The tank is now a divider of two impedances: the series branch above, and $$L_m$$ in parallel with $$R_{ac}$$ below. The gain $$M$$ is the share of the half-bridge voltage that reaches the lower one.

## The gain curve

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;g1-gain&quot;,&quot;id&quot;:&quot;load&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Load&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;g1-gain.f01&quot;,&quot;value&quot;:&quot;100 W&quot;,&quot;alt&quot;:&quot;Load of 100 W: quality factor 0.04; the gain peaks at 11.35 at 42 kHz.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.04&quot;],[&quot;Largest gain&quot;,&quot;11.35&quot;],[&quot;Frequency of the largest gain&quot;,&quot;42 kHz&quot;]]},{&quot;frame&quot;:&quot;g1-gain.f02&quot;,&quot;value&quot;:&quot;200 W&quot;,&quot;alt&quot;:&quot;Load of 200 W: quality factor 0.09; the gain peaks at 5.70 at 42 kHz.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.09&quot;],[&quot;Largest gain&quot;,&quot;5.70&quot;],[&quot;Frequency of the largest gain&quot;,&quot;42 kHz&quot;]]},{&quot;frame&quot;:&quot;g1-gain.f03&quot;,&quot;value&quot;:&quot;500 W&quot;,&quot;alt&quot;:&quot;Load of 500 W: quality factor 0.22; the gain peaks at 2.35 at 44 kHz.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.22&quot;],[&quot;Largest gain&quot;,&quot;2.35&quot;],[&quot;Frequency of the largest gain&quot;,&quot;44 kHz&quot;]]},{&quot;frame&quot;:&quot;g1-gain&quot;,&quot;value&quot;:&quot;1000 W&quot;,&quot;alt&quot;:&quot;Load of 1000 W: quality factor 0.43; the gain peaks at 1.31 at 53 kHz.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.43&quot;],[&quot;Largest gain&quot;,&quot;1.31&quot;],[&quot;Frequency of the largest gain&quot;,&quot;53 kHz&quot;]]},{&quot;frame&quot;:&quot;g1-gain.f05&quot;,&quot;value&quot;:&quot;1500 W&quot;,&quot;alt&quot;:&quot;Load of 1500 W: quality factor 0.65; the gain peaks at 1.08 at 72 kHz.&quot;,&quot;readouts&quot;:[[&quot;Quality factor&quot;,&quot;0.65&quot;],[&quot;Largest gain&quot;,&quot;1.08&quot;],[&quot;Frequency of the largest gain&quot;,&quot;72 kHz&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/llc-gain/g1-gain.narrow.svg"><img src="/assets/academy/power-electronics/llc-gain/g1-gain.svg" alt="Five curves of gain against frequency, each with a peak below the series resonance, tall and narrow at light load and low and broad at heavy load; all cross at a gain of one at the series resonance" loading="lazy"></picture></figure>

*Figure 2. Gain of the tank against the switching frequency for five loads. On the AIPE website the load can be changed.*

At the series resonance

$$
f_r = \frac{1}{2\pi\sqrt{L_r\,C_r}}
$$

the capacitor and the series inductor cancel each other. The series branch then drops nothing, and the gain is one at any load. With the frequency $$f_n$$ counted in units of $$f_r$$, the ratio $$L_n = L_m/L_r$$ and the quality factor $$Q = \sqrt{L_r/C_r}/R_{ac}$$, the gain is

$$
M = \frac{1}{\sqrt{\left(1 + \dfrac{1}{L_n} - \dfrac{1}{L_n\,f_n^2}\right)^2 + Q^2\left(f_n - \dfrac{1}{f_n}\right)^2}}, \qquad V_{out} = M\,\frac{V_{in}}{2\,n}
$$

Below the series resonance the gain rises to a peak, because $$L_m$$ joins the resonance. A light load has a small $$Q$$ and a tall peak; a heavy load flattens it. With no load at all, $$C_r$$ resonates with $$L_r$$ and $$L_m$$ together, at a lower frequency, and the peak moves from there towards $$f_r$$ as the load grows.

## Which side of the peak

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/llc-gain/g1-regions.narrow.svg"><img src="/assets/academy/power-electronics/llc-gain/g1-regions.svg" alt="The gain curve of the rated load with the region left of a boundary shaded, and three operating points on the falling part of the curve to the right of it" loading="lazy"></picture></figure>

*Figure 3. Gain at the rated load. In the shaded region the tank is capacitive.*

Right of a boundary a little above the peak, the tank looks inductive to the half bridge: its current lags the voltage. That is the direction [Soft switching: ZVS and ZCS](/academy/power-electronics/soft-switching-zvs-and-zcs/) asks for, and the half bridge can switch at zero voltage. Left of the boundary the current leads, the half bridge switches hard and the body diodes of its switches must recover.

A converter therefore works to the right of the boundary only, which is a part of the falling side. There a higher frequency always means a lower gain, which a control loop needs.

## Holding the output voltage

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/llc-gain/g1-frequency.narrow.svg"><img src="/assets/academy/power-electronics/llc-gain/g1-frequency.svg" alt="A rising line of switching frequency against input voltage through four markers, with a dashed line at the series resonance" loading="lazy"></picture></figure>

*Figure 4. Switching frequency that holds the output voltage at the rated load.*

When the input voltage falls, the controller lowers the frequency and climbs the curve. The turns ratio is chosen so that the rated input voltage needs a gain close to one. The converter then works near the series resonance, where the tank current is closest to a sine and the loss is lowest.

## How much gain there is

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/llc-gain/g1-peak.narrow.svg"><img src="/assets/academy/power-electronics/llc-gain/g1-peak.svg" alt="Five bars of the gain at the boundary of soft switching against the load, falling from light load to a load above the rated one, with a dashed line at the gain the lowest input voltage needs" loading="lazy"></picture></figure>

*Figure 5. Gain at the boundary of soft switching against the load, and the gain the lowest input voltage needs.*

The lowest input voltage at the heaviest load decides the design. The gain at the boundary of soft switching, a little less than the peak, must still lie above the gain needed there, with a margin. A smaller $$L_m$$ raises it, and pays for it with a larger magnetising current in the switches at every load.

## Worked example

A half bridge on 400 V for 48 V and 1 kW, with a turns ratio of 4 and a tank of 20 μH, 120 nF and 100 μH. The values are assumed and describe no product.

1. The series resonance lies at 103 kHz.
2. At 400 V the tank needs a gain of 0.96, which it has at 114 kHz.
3. At 360 V it needs 1.07, at 88 kHz.
4. By this approximation the tank turns capacitive below 60 kHz at the rated load, where the gain is 1.28: that is the gain that can be used.

These are calculations by the fundamental approximation, not a measurement; it is exact at the series resonance only. At the operating points of steps 2 and 3 it is a few per cent off, as a test that steps the circuit through time confirms. Towards the peak it is poor: a real converter has clearly more gain there, so step 4 is on the safe side.

## Try it

```sh
python labs/power-electronics/llc_gain_curve.py
python labs/power-electronics/llc_gain_curve.py --power 200
python labs/power-electronics/llc_gain_curve.py --lm 60e-6
```

The script needs only Python and uses no AIPE tool. It also prints the magnetising current at the switching instant at the series resonance, and the time that current needs to charge and discharge the output capacitances of the two switches, the dead time that zero-voltage switching needs.

Predict first: the load is 200 W instead of 1 kW. Does the frequency that holds the output voltage at the rated input voltage move much, and which way?

## Check yourself

1. A tank has 50 μH and 50 nF in series. Where is its series resonance?
2. What is its gain there at half load?
3. A load of 10 Ω stands behind a turns ratio of 3. Which resistance does the tank see?
4. A half-bridge LLC converter on 380 V has a turns ratio of 8. Which output voltage does it make at the series resonance?
5. Why must an LLC converter stay to the right of the peak of its gain curve, with a margin?

<details markdown="1"><summary>Answers</summary>

1. 1/(6.283 × √(50 μH × 50 nF)) = 101 kHz.
2. One: at the series resonance the gain does not depend on the load.
3. 8 × 9 × 10 Ω/9.87 = 73 Ω.
4. 380 V/(2 × 8) = 23.75 V.
5. The tank is inductive only to the right of the boundary, which lies on the falling side a little above the peak; only there does the half bridge switch at zero voltage. And only on the falling side does a higher frequency always lower the output, so that one control law holds.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/tree/v0.6.0) was read at release v0.6.0 for this lesson and not run; it holds no resonant converter. The lab uses no AIPE tool.

On the AIPE website, [LLC Resonant Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/llc-resonant-converter/) treats the same converter at length.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapter on resonant conversion.
- R. L. Steigerwald, "A comparison of half-bridge resonant converter topologies", *IEEE Transactions on Power Electronics*, vol. 3, no. 2, 1988: the fundamental approximation.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Soft switching: ZVS and ZCS](/academy/power-electronics/soft-switching-zvs-and-zcs/). Next: [From specification to design review](/academy/power-electronics/converter-specification-to-design-review/). On the AIPE website: [LLC Resonant Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/llc-resonant-converter/).
