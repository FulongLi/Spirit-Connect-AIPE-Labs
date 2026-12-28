---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/dc-dc-conversion/buck-boost-converter-fundamentals.md
concept: buck-boost-converter-fundamentals
covers: []
domain: power-electronics
en_url: /academy/power-electronics/buck-boost-converter-fundamentals/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/buck_boost_converter.py
labs:
- labs/power-electronics/buck_boost_converter.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.boost
next_links:
- title: What a gate driver must do
  url: /academy/power-electronics/gate-drive-requirements/
permalink: /academy/power-electronics/buck-boost-converter-fundamentals/
prerequisite_links:
- title: 'The boost converter: a higher voltage from a lower one'
  url: /academy/power-electronics/boost-converter-fundamentals/
render_with_liquid: false
source_path: curriculum/power-electronics/dc-dc-conversion/buck-boost-converter-fundamentals.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 313f611aacef8853603e90dc3c67f0b46f9ea3e8d5c8e276efc4363475375324
title: Buck-boost converter fundamentals
track: dc-dc-conversion
translation_status: original
translations:
  en: /academy/power-electronics/buck-boost-converter-fundamentals/
  zh: /academy/power-electronics/buck-boost-converter-fundamentals-zh/
zh_url: /academy/power-electronics/buck-boost-converter-fundamentals-zh/
---

> Module: `pe.boost` · Boost and buck-boost converters, lesson 2 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/power-electronics/buck_boost_converter.py`

The buck converter can only lower a voltage and the boost converter can only raise it. Move the three parts once more, and one converter does both, at a price.

## What you will be able to do

- Derive the output voltage of the buck-boost converter from the volt-second balance of its inductor.
- Find the inductor current and what the switch and the diode must block.
- Compare it with the buck and the boost converter and say what its wider range costs.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/buck-boost/u1-circuit.narrow.svg"><img src="/assets/academy/power-electronics/buck-boost/u1-circuit.svg" alt="A circuit: a voltage source, a transistor in the upper line, an inductor from the switch node down to the common line, a diode that points back towards the switch node, and a capacitor and a load across the output" loading="lazy"></picture></figure>

*Figure 1. The buck-boost converter. The output is negative against the common line.*

The same three parts as before, in the third possible order: the switch at the input, the diode at the output and the inductor between the switch node and the common line. While the switch is on, the input charges the inductor and the diode blocks. When it turns off, the inductor current goes on through the diode and pulls the output below the common line.

The inductor is never connected to the input and the output at once. All the energy rests in it on the way, which happens in neither of the other two converters.

## The two balances

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;u1-waveforms&quot;,&quot;id&quot;:&quot;duty-cycle&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Duty cycle&quot;,&quot;default&quot;:1,&quot;steps&quot;:[{&quot;frame&quot;:&quot;u1-waveforms.f01&quot;,&quot;value&quot;:&quot;0.2&quot;,&quot;alt&quot;:&quot;Duty cycle of 0.2: the output is −6.0 V, the inductor carries 3.12 A on average, and switch and diode block 30.0 V.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;−6.0 V&quot;],[&quot;Inductor current, average&quot;,&quot;3.12 A&quot;],[&quot;Switch and diode block&quot;,&quot;30.0 V&quot;]]},{&quot;frame&quot;:&quot;u1-waveforms&quot;,&quot;value&quot;:&quot;0.3&quot;,&quot;alt&quot;:&quot;Duty cycle of 0.3: the output is −10.3 V, the inductor carries 3.57 A on average, and switch and diode block 34.3 V.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;−10.3 V&quot;],[&quot;Inductor current, average&quot;,&quot;3.57 A&quot;],[&quot;Switch and diode block&quot;,&quot;34.3 V&quot;]]},{&quot;frame&quot;:&quot;u1-waveforms.f03&quot;,&quot;value&quot;:&quot;0.4&quot;,&quot;alt&quot;:&quot;Duty cycle of 0.4: the output is −16.0 V, the inductor carries 4.17 A on average, and switch and diode block 40.0 V.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;−16.0 V&quot;],[&quot;Inductor current, average&quot;,&quot;4.17 A&quot;],[&quot;Switch and diode block&quot;,&quot;40.0 V&quot;]]},{&quot;frame&quot;:&quot;u1-waveforms.f04&quot;,&quot;value&quot;:&quot;0.5&quot;,&quot;alt&quot;:&quot;Duty cycle of 0.5: the output is −24.0 V, the inductor carries 5.00 A on average, and switch and diode block 48.0 V.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;−24.0 V&quot;],[&quot;Inductor current, average&quot;,&quot;5.00 A&quot;],[&quot;Switch and diode block&quot;,&quot;48.0 V&quot;]]},{&quot;frame&quot;:&quot;u1-waveforms.f05&quot;,&quot;value&quot;:&quot;0.6&quot;,&quot;alt&quot;:&quot;Duty cycle of 0.6: the output is −36.0 V, the inductor carries 6.25 A on average, and switch and diode block 60.0 V.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;−36.0 V&quot;],[&quot;Inductor current, average&quot;,&quot;6.25 A&quot;],[&quot;Switch and diode block&quot;,&quot;60.0 V&quot;]]},{&quot;frame&quot;:&quot;u1-waveforms.f06&quot;,&quot;value&quot;:&quot;0.7&quot;,&quot;alt&quot;:&quot;Duty cycle of 0.7: the output is −56.0 V, the inductor carries 8.33 A on average, and switch and diode block 80.0 V.&quot;,&quot;readouts&quot;:[[&quot;Output voltage&quot;,&quot;−56.0 V&quot;],[&quot;Inductor current, average&quot;,&quot;8.33 A&quot;],[&quot;Switch and diode block&quot;,&quot;80.0 V&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/buck-boost/u1-waveforms.narrow.svg"><img src="/assets/academy/power-electronics/buck-boost/u1-waveforms.svg" alt="The inductor current over two periods: a rising piece while the switch is on and a falling piece while the diode conducts" loading="lazy"></picture></figure>

*Figure 2. Inductor current at the load current of the lesson, drawn for a duty cycle a little below that of the worked example. On the AIPE website the duty cycle can be changed.*

In the steady state, and in continuous conduction, the inductor voltage averages to zero, as [Switching cells and the two balances](/academy/power-electronics/switching-cells-and-steady-state-balance/) showed. Across the inductor lies the input voltage $$V_{in}$$ for the share $$D$$ of the period, the duty cycle, and the output voltage in the opposite direction for the rest; $$V_{out}$$ is its magnitude:

$$
V_{in}\,D = V_{out}\,(1-D)
$$

$$
\Rightarrow\quad V_{out} = V_{in}\,\frac{D}{1-D}
$$

The capacitor receives the inductor current only while the diode conducts. With the load current $$I_{out}$$, the inductance $$L$$ and the switching frequency $$f_{sw}$$, the charge balance of the capacitor gives the average inductor current $$I_L$$, and the input voltage across the inductor during the on-time gives its ripple $$\Delta I_L$$, peak to peak:

$$
I_L = \frac{I_{out}}{1-D}, \qquad \Delta I_L = \frac{V_{in}\,D}{L\,f_{sw}}
$$

## Below and above the input

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/buck-boost/u1-ratio.narrow.svg"><img src="/assets/academy/power-electronics/buck-boost/u1-ratio.svg" alt="Three curves against the duty cycle: a straight line for the buck converter, a curve from one upwards for the boost converter, and a curve from zero through one upwards for the buck-boost converter" loading="lazy"></picture></figure>

*Figure 3. Output voltage over input voltage of the three converters, ideal and in continuous conduction.*

At a duty cycle of one half the output equals the input. Below it the converter lowers the voltage, above it the converter raises it, and nothing in the circuit has to be switched over between the two. This is what a battery needs whose voltage falls from above to below the voltage of its load while it discharges, where the inverted output is acceptable.

## What it costs

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/buck-boost/u1-compare.narrow.svg"><img src="/assets/academy/power-electronics/buck-boost/u1-compare.svg" alt="Three pairs of bars for the buck and the buck-boost converter doing the same task: inductor current, blocking voltage and RMS current of the switch, each larger for the buck-boost converter" loading="lazy"></picture></figure>

*Figure 4. The same task done by a buck converter and by a buck-boost converter.*

Switch and diode each block the sum of the input and the output voltage:

$$
V_{sw} = V_D = V_{in} + V_{out}
$$

A buck converter that makes the same output carries the load current in its inductor and blocks the input voltage only. The buck-boost converter needs a larger inductor current and devices for a higher voltage. Its input and its output current are both pulsed, so both sides need a capacitor that takes the ripple.

## The price of a high ratio

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/buck-boost/u1-price.narrow.svg"><img src="/assets/academy/power-electronics/buck-boost/u1-price.svg" alt="A curve that starts at one and rises ever more steeply with the duty cycle, with a marker at the design point" loading="lazy"></picture></figure>

*Figure 5. Inductor current over load current, and blocking voltage over input voltage, against the duty cycle.*

Both ratios of Figure 5 are $$1/(1-D)$$. Near a duty cycle of one they grow without bound, and with them the loss in every part. A real converter therefore stops gaining voltage well before that, as [The DC equivalent circuit and efficiency](/academy/power-electronics/steady-state-equivalent-circuit-and-efficiency/) showed for the boost converter.

## Worked example

The cell of the earlier lessons as a buck-boost converter: 24 V in, an output of 12 V in magnitude, 150 μH, 100 μF, 100 kHz and a load of 2.5 A. The values describe no product.

1. Duty cycle: 0.33.
2. Inductor current: 3.75 A on average with a ripple of 0.53 A, so it peaks at 4.02 A.
3. Switch and diode block 36 V.
4. Output ripple: 83 mV.
5. The buck converter makes the same voltage, not inverted, with a duty cycle of 0.50, 2.5 A in the inductor and 24 V across its devices.
6. Below a load of 0.18 A the inductor current rests at zero for part of the period: continuous conduction ends.

These are calculations on ideal elements, not a measurement.

## Try it

```sh
python labs/power-electronics/buck_boost_converter.py
python labs/power-electronics/buck_boost_converter.py --v-out 48
python labs/power-electronics/buck_boost_converter.py --load-current 0.1
```

The script needs only Python and uses no AIPE tool. A test steps the circuit through time and compares the output voltage, its ripple and the peak current with the formulas.

Predict first: the output is 48 V instead of 12 V. What happens to the duty cycle, to the inductor current and to the voltage the devices block?

## Check yourself

1. A buck-boost converter makes 15 V from 5 V. What is its duty cycle?
2. It delivers 1 A. What is its average inductor current?
3. What do its switch and its diode block?
4. Which duty cycle makes the output equal to the input?
5. Why must the inductor of a buck-boost converter carry more current and store more energy than that of a buck converter for the same output?

<details markdown="1"><summary>Answers</summary>

1. 15 V/(5 V + 15 V) = 0.75.
2. 1 A/(1 − 0.75) = 4 A.
3. 5 V + 15 V = 20 V.
4. One half.
5. The inductor feeds the output only while the diode conducts, so it must carry more than the load current to deliver it on average. It must also store all the energy of each period, where the inductor of a buck converter passes part of it straight on.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/tree/v0.6.0) was read at release v0.6.0 for this lesson and not run. As read there, its sizing of DC-DC stages in continuous conduction covers the buck-boost converter beside the buck, the boost, the SEPIC and the Cuk converter. The lab uses no AIPE tool.

On the AIPE website, [Buck–Boost Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/buck-boost-converter-from-zero-to-everything/) treats the same converter at length.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapters on steady-state converter analysis and on converter circuits.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on DC-DC switch-mode converters.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Boost converter fundamentals](/academy/power-electronics/boost-converter-fundamentals/). Next: [What a gate driver must do](/academy/power-electronics/gate-drive-requirements/). On the AIPE website: [Buck–Boost Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/buck-boost-converter-from-zero-to-everything/).
