---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/isolated-and-resonant/flyback-converter-fundamentals.md
concept: flyback-converter-fundamentals
covers: []
domain: power-electronics
en_url: /academy/power-electronics/flyback-converter-fundamentals/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/flyback_converter.py
labs:
- labs/power-electronics/flyback_converter.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.isolated
next_links:
- title: Dual active bridge fundamentals
  url: /academy/power-electronics/dual-active-bridge-fundamentals/
permalink: /academy/power-electronics/flyback-converter-fundamentals/
prerequisite_links:
- title: 'The transformer in a converter: model and design'
  url: /academy/power-electronics/transformer-design-for-converters/
render_with_liquid: false
source_path: curriculum/power-electronics/isolated-and-resonant/flyback-converter-fundamentals.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: d10334d704fd5b54396179dfbd0d94e3f9d49ad226080be080a0f490247cc550
title: Flyback converter fundamentals
track: isolated-and-resonant
translation_status: original
translations:
  en: /academy/power-electronics/flyback-converter-fundamentals/
  zh: /academy/power-electronics/flyback-converter-fundamentals-zh/
zh_url: /academy/power-electronics/flyback-converter-fundamentals-zh/
---

> Module: `pe.isolated` · Isolated converters, lesson 2 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/flyback_converter.py`

Give an inductor a second winding, and the energy it stores from the input can leave on the other side of an isolation barrier, with no conducting path between input and output. That is the whole flyback converter: one switch, one diode, one magnetic part.

## What you will be able to do

- Explain how the two windings of a flyback converter take turns in carrying the current of one core.
- Compute the output voltage, the magnetising current and the voltages the switch and the diode must block.
- Say what the leakage inductance does at turn-off and what a clamp costs.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/flyback/y1-circuit.narrow.svg"><img src="/assets/academy/power-electronics/flyback/y1-circuit.svg" alt="A circuit in two parts joined only by a transformer: a DC source, the primary winding and a transistor on the left; the secondary winding, a diode, a capacitor and a load on the right" loading="lazy"></picture></figure>

*Figure 1. The flyback converter. The dots mark the winding ends that are positive at the same time; the two secondary wires cross without touching.*

The part in the middle is drawn like the transformer of [the lesson before](/academy/power-electronics/transformer-design-for-converters/), but it works as an inductor with two windings. Its magnetising inductance $$L_m$$ stores energy, so its core has an air gap, as in [Inductor design, step by step](/academy/power-electronics/inductor-design-step-by-step/).

The secondary winding is connected the other way round. While the switch is on, the diode therefore blocks, and the capacitor alone feeds the load.

## Two windings take turns

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;y1-waveforms&quot;,&quot;id&quot;:&quot;load-current&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Load current&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;y1-waveforms.f01&quot;,&quot;value&quot;:&quot;0.1 A&quot;,&quot;alt&quot;:&quot;Load current of 0.1 A: discontinuous conduction with a duty cycle of 0.25; the primary current peaks at 0.40 A and the secondary current at 0.80 A.&quot;,&quot;readouts&quot;:[[&quot;Duty cycle&quot;,&quot;0.25&quot;],[&quot;Primary peak&quot;,&quot;0.40 A&quot;],[&quot;Secondary peak&quot;,&quot;0.80 A&quot;]]},{&quot;frame&quot;:&quot;y1-waveforms.f02&quot;,&quot;value&quot;:&quot;0.2 A&quot;,&quot;alt&quot;:&quot;Load current of 0.2 A: discontinuous conduction with a duty cycle of 0.35; the primary current peaks at 0.57 A and the secondary current at 1.13 A.&quot;,&quot;readouts&quot;:[[&quot;Duty cycle&quot;,&quot;0.35&quot;],[&quot;Primary peak&quot;,&quot;0.57 A&quot;],[&quot;Secondary peak&quot;,&quot;1.13 A&quot;]]},{&quot;frame&quot;:&quot;y1-waveforms.f03&quot;,&quot;value&quot;:&quot;0.4 A&quot;,&quot;alt&quot;:&quot;Load current of 0.4 A: continuous conduction with a duty cycle of 0.50; the primary current peaks at 0.80 A and the secondary current at 1.60 A.&quot;,&quot;readouts&quot;:[[&quot;Duty cycle&quot;,&quot;0.50&quot;],[&quot;Primary peak&quot;,&quot;0.80 A&quot;],[&quot;Secondary peak&quot;,&quot;1.60 A&quot;]]},{&quot;frame&quot;:&quot;y1-waveforms.f04&quot;,&quot;value&quot;:&quot;0.8 A&quot;,&quot;alt&quot;:&quot;Load current of 0.8 A: continuous conduction with a duty cycle of 0.50; the primary current peaks at 1.20 A and the secondary current at 2.40 A.&quot;,&quot;readouts&quot;:[[&quot;Duty cycle&quot;,&quot;0.50&quot;],[&quot;Primary peak&quot;,&quot;1.20 A&quot;],[&quot;Secondary peak&quot;,&quot;2.40 A&quot;]]},{&quot;frame&quot;:&quot;y1-waveforms.f05&quot;,&quot;value&quot;:&quot;1.5 A&quot;,&quot;alt&quot;:&quot;Load current of 1.5 A: continuous conduction with a duty cycle of 0.50; the primary current peaks at 1.90 A and the secondary current at 3.80 A.&quot;,&quot;readouts&quot;:[[&quot;Duty cycle&quot;,&quot;0.50&quot;],[&quot;Primary peak&quot;,&quot;1.90 A&quot;],[&quot;Secondary peak&quot;,&quot;3.80 A&quot;]]},{&quot;frame&quot;:&quot;y1-waveforms&quot;,&quot;value&quot;:&quot;2.5 A&quot;,&quot;alt&quot;:&quot;Load current of 2.5 A: continuous conduction with a duty cycle of 0.50; the primary current peaks at 2.90 A and the secondary current at 5.80 A.&quot;,&quot;readouts&quot;:[[&quot;Duty cycle&quot;,&quot;0.50&quot;],[&quot;Primary peak&quot;,&quot;2.90 A&quot;],[&quot;Secondary peak&quot;,&quot;5.80 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/flyback/y1-waveforms.narrow.svg"><img src="/assets/academy/power-electronics/flyback/y1-waveforms.svg" alt="Two currents over two periods: the primary current rises while the switch is on and is zero afterwards; the secondary current starts at its peak when the switch turns off and falls" loading="lazy"></picture></figure>

*Figure 2. Currents of the two windings. On the AIPE website the load current can be changed.*

While the switch is on, the input voltage $$V_{in}$$ lies across the primary winding and the current in $$L_m$$ rises. When the switch turns off, the flux in the core cannot stop. The current goes on in the secondary winding, multiplied by the turns ratio $$n$$ of primary to secondary turns, and falls against the output voltage.

Seen from the primary, the output voltage is $$n\,V_{out}$$, the reflected output voltage. No energy passes straight from input to output: all of it rests in the core in between.

## The conversion ratio

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/flyback/y1-ratio.narrow.svg"><img src="/assets/academy/power-electronics/flyback/y1-ratio.svg" alt="Three curves of output voltage against duty cycle that rise ever more steeply, one for each turns ratio, with a dashed line at the output voltage of the lesson" loading="lazy"></picture></figure>

*Figure 3. Output voltage against the duty cycle for three turns ratios.*

In the steady state the voltage across $$L_m$$ averages to zero: $$V_{in}$$ for the duty cycle $$D$$ of the period, $$-n\,V_{out}$$ for the rest. That gives

$$
V_{out} = \frac{V_{in}}{n}\,\frac{D}{1-D}
$$

as long as the current never rests at zero: continuous conduction. The turns ratio is a free choice that puts the duty cycle where the designer wants it. Seen in the primary winding, with the load current $$I_{out}$$ and the switching frequency $$f_{sw}$$, the magnetising current then has the average and the ripple

$$
I_m = \frac{I_{out}}{n\,(1-D)}, \qquad \Delta I_m = \frac{V_{in}\,D}{L_m\,f_{sw}}
$$

At a light load the current reaches zero before the period ends: discontinuous conduction. The output voltage then depends on the load as well, and the control must shorten the on-time.

## What switch and diode must block

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/flyback/y1-stress.narrow.svg"><img src="/assets/academy/power-electronics/flyback/y1-stress.svg" alt="Three pairs of bars for three turns ratios: the voltage across the switch rises with the turns ratio, the reverse voltage across the diode falls" loading="lazy"></picture></figure>

*Figure 4. Voltage across the switch and across the diode, without the leakage spike.*

While the diode conducts, the primary winding carries the reflected output voltage, which adds to the input voltage across the switch. While the switch conducts, the secondary winding carries $$V_{in}/n$$, which adds to the output voltage across the diode:

$$
V_{sw} = V_{in} + n\,V_{out}, \qquad V_D = V_{out} + \frac{V_{in}}{n}
$$

A larger turns ratio shifts the burden from the diode to the switch.

## Leakage and the clamp

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/flyback/y1-clamp.narrow.svg"><img src="/assets/academy/power-electronics/flyback/y1-clamp.svg" alt="A falling curve of clamp power against the voltage the switch sees, steep where the switch voltage nears its plateau and nearly level far from it, with a marker at the design point" loading="lazy"></picture></figure>

*Figure 5. Power taken by the clamp against the voltage across the switch.*

A small part of the primary flux does not link the secondary winding; it acts as a leakage inductance $$L_k$$ in series with the primary. Its current cannot move to the secondary at once, and drives the voltage across the switch up until a clamp takes it. The clamp, a diode with a capacitor and a resistor across the primary winding that Figure 1 leaves out, holds the winding at $$V_{cl}$$, higher than the reflected voltage; the switch then sees $$V_{in} + V_{cl}$$.

While the leakage current falls from its peak $$\hat{I}$$, it flows through the clamp instead of the secondary, and the core feeds it. The clamp therefore takes energy from the core on top of the leakage energy:

$$
P_{cl} = \tfrac{1}{2}\,L_k\,\hat{I}^2\,f_{sw}\,\frac{V_{cl}}{V_{cl} - n\,V_{out}}
$$

A clamp voltage close to $$n\,V_{out}$$ spares the switch and wastes power. One far above it does the opposite.

## Worked example

The cell of the earlier lessons, now isolated: 24 V in, 12 V out, 150 μH, 100 kHz and a load of 2.5 A, with an assumed turns ratio of 2. Leakage and clamp are assumed too; the values describe no product.

1. Duty cycle: 0.50.
2. Magnetising current: 2.5 A on average with a ripple of 0.8 A, so it peaks at 2.9 A.
3. The switch blocks 48 V and the diode 24 V.
4. A leakage of 1.5 μH with a clamp that holds the winding at 36 V: the switch sees 60 V, and the clamp takes 1.9 W.
5. Below a load of 0.4 A the current rests at zero for part of the period.

These are calculations on ideal elements, not a measurement.

## Try it

```sh
python labs/power-electronics/flyback_converter.py
python labs/power-electronics/flyback_converter.py --load-current 0.2
python labs/power-electronics/flyback_converter.py --turns-ratio 1
```

The script needs only Python and uses no AIPE tool. A test steps the circuit through time and compares the output voltage, the peak current and the clamp power with the formulas.

Predict first: the turns ratio is 1 instead of 2. What happens to the duty cycle, to the voltage across the switch and to the peak of the primary current?

## Check yourself

1. A flyback converter makes 5 V from 48 V with a turns ratio of 8. What is its duty cycle?
2. What does its switch block, without the leakage spike?
3. What does its diode block?
4. It delivers 3 A. What is its average magnetising current?
5. Why does the core of a flyback converter have an air gap, while that of a transformer needs none?

<details markdown="1"><summary>Answers</summary>

1. The reflected output voltage is 8 × 5 V = 40 V, so the duty cycle is 40/(48 + 40) = 0.45.
2. 48 V + 40 V = 88 V.
3. 5 V + 48 V/8 = 11 V.
4. 3 A × 88 V/(8 × 48 V) = 0.69 A.
5. The core of a flyback converter stores the energy of every period between the two steps, and that energy sits almost entirely in the gap. A transformer passes energy on at once and should store as little as possible.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/tree/v0.6.0) at release v0.6.0 and [AIPE Magnetics Design](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/tree/v0.8.0) at release v0.8.0 were read for this lesson and not run. Neither holds a model of the flyback converter.

The lab uses no AIPE tool. On the AIPE website, [Flyback Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/flyback-converter-from-zero-to-everything/) treats the same converter at length.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapter on converter circuits, transformer isolation.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on switching DC power supplies.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [The transformer in a converter: model and design](/academy/power-electronics/transformer-design-for-converters/). Next: [Dual active bridge fundamentals](/academy/power-electronics/dual-active-bridge-fundamentals/).
