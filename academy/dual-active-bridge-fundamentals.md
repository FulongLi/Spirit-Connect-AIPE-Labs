---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/isolated-and-resonant/dual-active-bridge-fundamentals.md
concept: dual-active-bridge-fundamentals
covers: []
domain: power-electronics
en_url: /academy/power-electronics/dual-active-bridge-fundamentals/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/dual_active_bridge.py
labs:
- labs/power-electronics/dual_active_bridge.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.isolated
next_links:
- title: 'Soft switching: ZVS and ZCS'
  url: /academy/power-electronics/soft-switching-zvs-and-zcs/
permalink: /academy/power-electronics/dual-active-bridge-fundamentals/
prerequisite_links:
- title: Flyback converter fundamentals
  url: /academy/power-electronics/flyback-converter-fundamentals/
render_with_liquid: false
source_path: curriculum/power-electronics/isolated-and-resonant/dual-active-bridge-fundamentals.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: d9850a4ac426d2603c877652971fa6af4d4ba140c6263f4ceef2b32d3d8cf4fb
title: Dual active bridge fundamentals
track: isolated-and-resonant
translation_status: original
translations:
  en: /academy/power-electronics/dual-active-bridge-fundamentals/
  zh: /academy/power-electronics/dual-active-bridge-fundamentals-zh/
zh_url: /academy/power-electronics/dual-active-bridge-fundamentals-zh/
---

> Module: `pe.isolated` · Isolated converters, lesson 3 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/dual_active_bridge.py`

Two bridges, one on each side of a transformer, and an inductor between them: this converter carries power in either direction, and it is steered by nothing but the delay of one bridge against the other.

## What you will be able to do

- Explain how the phase shift between two bridges sets the power that the series inductance carries.
- Compute the power, the largest power and the inductor current at the instants the bridges switch.
- Say when the current has the direction that zero-voltage switching needs, and why that alone is not enough.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dual-active-bridge/x1-circuit.narrow.svg"><img src="/assets/academy/power-electronics/dual-active-bridge/x1-circuit.svg" alt="A circuit: a DC capacitor and a full bridge of four switches, an inductor in series with the primary of a transformer between the midpoints of its legs, and a second full bridge with its DC capacitor on the secondary" loading="lazy"></picture></figure>

*Figure 1. The dual active bridge: two full bridges, a transformer and the series inductance between them.*

Each bridge puts a square wave on its side of the transformer: the full DC voltage, positive for half the period and negative for the other half. The transformer of [the lesson before](/academy/power-electronics/transformer-design-for-converters/) brings the two voltages to the same scale and isolates the ports. With the turns ratio $$n$$ of primary to secondary turns, the second voltage seen from the primary is $$V_2' = n\,V_2$$.

The inductor $$L$$ stands between the two square waves. It is the leakage inductance of the transformer, with an inductor added where that is too small.

## The second bridge switches later

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;x1-waveforms&quot;,&quot;id&quot;:&quot;phase-shift&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Phase shift&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;x1-waveforms.f01&quot;,&quot;value&quot;:&quot;5°&quot;,&quot;alt&quot;:&quot;Phase shift of 5 degrees: the converter carries 2.5 kW with an inductor current of 3.1 A RMS, and the current is −3.2 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;2.5 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;3.1 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−3.2 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms.f02&quot;,&quot;value&quot;:&quot;10°&quot;,&quot;alt&quot;:&quot;Phase shift of 10 degrees: the converter carries 4.8 kW with an inductor current of 6.2 A RMS, and the current is −6.3 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;4.8 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;6.2 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−6.3 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms.f03&quot;,&quot;value&quot;:&quot;15°&quot;,&quot;alt&quot;:&quot;Phase shift of 15 degrees: the converter carries 7.0 kW with an inductor current of 9.3 A RMS, and the current is −9.5 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;7.0 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;9.3 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−9.5 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms&quot;,&quot;value&quot;:&quot;22.5°&quot;,&quot;alt&quot;:&quot;Phase shift of 22.5 degrees: the converter carries 10.0 kW with an inductor current of 13.7 A RMS, and the current is −14.3 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;10.0 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;13.7 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−14.3 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms.f05&quot;,&quot;value&quot;:&quot;30°&quot;,&quot;alt&quot;:&quot;Phase shift of 30 degrees: the converter carries 12.7 kW with an inductor current of 18.0 A RMS, and the current is −19.0 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;12.7 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;18.0 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−19.0 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms.f06&quot;,&quot;value&quot;:&quot;45°&quot;,&quot;alt&quot;:&quot;Phase shift of 45 degrees: the converter carries 17.1 kW with an inductor current of 26.1 A RMS, and the current is −28.6 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;17.1 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;26.1 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−28.6 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms.f07&quot;,&quot;value&quot;:&quot;60°&quot;,&quot;alt&quot;:&quot;Phase shift of 60 degrees: the converter carries 20.3 kW with an inductor current of 33.6 A RMS, and the current is −38.1 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;20.3 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;33.6 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−38.1 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms.f08&quot;,&quot;value&quot;:&quot;75°&quot;,&quot;alt&quot;:&quot;Phase shift of 75 degrees: the converter carries 22.2 kW with an inductor current of 40.5 A RMS, and the current is −47.6 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;22.2 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;40.5 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−47.6 A&quot;]]},{&quot;frame&quot;:&quot;x1-waveforms.f09&quot;,&quot;value&quot;:&quot;90°&quot;,&quot;alt&quot;:&quot;Phase shift of 90 degrees: the converter carries 22.9 kW with an inductor current of 46.7 A RMS, and the current is −57.1 A when bridge 1 switches.&quot;,&quot;readouts&quot;:[[&quot;Power&quot;,&quot;22.9 kW&quot;],[&quot;Inductor current, RMS&quot;,&quot;46.7 A&quot;],[&quot;Current when bridge 1 switches&quot;,&quot;−57.1 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dual-active-bridge/x1-waveforms.narrow.svg"><img src="/assets/academy/power-electronics/dual-active-bridge/x1-waveforms.svg" alt="Two panels over one period: two square waves of equal height, the second shifted to the right, and the inductor current, which rises steeply while the voltages differ and stays level while they are equal" loading="lazy"></picture></figure>

*Figure 2. Bridge voltages and inductor current over one switching period. On the AIPE website the phase shift can be changed.*

The second bridge repeats what the first does, later by the phase shift $$\varphi$$, measured as an angle of which a whole period has 360 degrees. While the two voltages have opposite signs, the inductor sees their sum and its current changes fast. While they have the same sign, it sees their difference, which is zero when $$V_2' = V_1$$.

On average, power then flows from the bridge that leads to the bridge that lags. A negative phase shift reverses it.

## Power against phase shift

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dual-active-bridge/x1-power.narrow.svg"><img src="/assets/academy/power-electronics/dual-active-bridge/x1-power.svg" alt="A curve of power against phase shift that rises ever more slowly up to a quarter of the period, with a marker at the design point" loading="lazy"></picture></figure>

*Figure 3. Power against the phase shift.*

With ideal switches and stiff DC voltages the power is

$$
P = \frac{V_1\,V_2'\,\varphi\,(\pi-\varphi)}{2\pi^2\,f_{sw}\,L}
$$

with the phase shift in radians and the switching frequency $$f_{sw}$$. It is largest at a quarter of the period:

$$
P_{max} = \frac{V_1\,V_2'}{8\,f_{sw}\,L}
$$

A smaller inductance carries more power at the same phase shift. Beyond a quarter of the period the power falls again, so a design keeps its rated power on the rising part of the curve.

## Current that carries no power

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dual-active-bridge/x1-current.narrow.svg"><img src="/assets/academy/power-electronics/dual-active-bridge/x1-current.svg" alt="Three curves of inductor current against power: for the matched voltage a nearly straight line from zero, for a lower and a higher voltage curves that start well above zero" loading="lazy"></picture></figure>

*Figure 4. RMS current of the inductor against the power, for three voltages at port 2.*

When $$V_2'$$ differs from $$V_1$$, the inductor sees a voltage even while both bridge voltages have the same sign. A current then flows at no power at all, back and forth between the ports; the penalty is largest at light load. It heats the switches and the windings, so the turns ratio is chosen to match the two voltages where the converter works most of the time.

## Where soft switching is lost

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dual-active-bridge/x1-soft.narrow.svg"><img src="/assets/academy/power-electronics/dual-active-bridge/x1-soft.svg" alt="Five bars against the voltage at port 2: zero at the matched voltage and rising on both sides of it" loading="lazy"></picture></figure>

*Figure 5. Power below which the current has the wrong direction at one bridge when it switches.*

A switch turns on softly if the voltage across it is already zero: zero-voltage switching, which the next lesson treats. The inductor current must first empty the output capacitance of that switch. Counted from bridge 1 to bridge 2, it must still be negative when the voltage of bridge 1 steps positive, and already positive when that of bridge 2 does: the two dots in Figure 2. In the direction that counts these two currents are

$$
I_1 = \frac{\pi V_1 + (2\varphi-\pi)\,V_2'}{4\pi\,f_{sw}\,L}, \qquad I_2 = \frac{\pi V_2' + (2\varphi-\pi)\,V_1}{4\pi\,f_{sw}\,L}
$$

Both must be positive. With matched voltages they are, at any phase shift above zero; with unequal voltages one of them changes sign at light load. The direction is only a necessary condition: the inductor must also hold the energy that [Soft switching: ZVS and ZCS](/academy/power-electronics/soft-switching-zvs-and-zcs/) asks for.

## Worked example

Port 1 at 800 V, port 2 at 400 V, a turns ratio of 2, a switching frequency of 100 kHz and a series inductance of 35 μH. These are the values of the example of AIPE Electrical Design; they describe no product.

1. A phase shift of 22.5 degrees carries 10.0 kW. The largest power is 22.9 kW.
2. The inductor current is 14.3 A when either bridge switches, and 13.7 A RMS.
3. With 360 V at port 2, the second bridge needs a phase shift of more than 9 degrees for the right direction, which is 3.9 kW.
4. Energy: both legs of the first bridge switch while the inductor works against the second bridge. It then needs 3.9 A at the switching instant, which the matched converter has above 3.0 kW.

These are calculations on ideal elements, not a measurement. Step 4 uses the output charge of the representative MOSFET of the next lesson, whose figures are assumed.

## Try it

```sh
python labs/power-electronics/dual_active_bridge.py
python labs/power-electronics/dual_active_bridge.py --phase-shift 45
python labs/power-electronics/dual_active_bridge.py --v2 360
```

The script needs only Python. Where AIPE Electrical Design is installed, it compares its power and its currents with that tool and prints the differences; without it, it says that it skipped the comparison.

Predict first: the phase shift is 45 degrees instead of 22.5 degrees. Does the power double, and does the current?

## Check yourself

1. Two bridges on 400 V each, with a turns ratio of one, 50 kHz and 40 μH. What is the largest power?
2. At which phase shift is it reached?
3. Which power does the same converter carry at a phase shift of 30 degrees?
4. What is the inductor current when the bridges switch, at that phase shift?
5. Why does a converter with unequal voltages lose zero-voltage switching at light load, while a matched one keeps the right direction?

<details markdown="1"><summary>Answers</summary>

1. 400 V × 400 V/(8 × 50 kHz × 40 μH) = 10 kW.
2. At a quarter of the period, 90 degrees.
3. The phase shift is a sixth of π: the power is 10 kW × 4 × (1/6) × (5/6) = 5.6 kW.
4. With matched voltages the current is $$V_1\varphi/(2\pi f_{sw} L)$$ = 400 V × 0.524/(6.283 × 50 kHz × 40 μH) = 16.7 A.
5. With unequal voltages a current flows that carries no power and has, at one bridge, the wrong direction. Only above a certain phase shift does the current of the power transfer outweigh it. With matched voltages there is no such current.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/tree/v0.6.0) holds this model of the dual active bridge with a single phase shift. Release v0.6.0 was installed and run for this lesson: for the worked example it returns the power, the RMS current, the peak current (here the current at the switching instants) and the largest power of the lab, to within rounding. The tool also simulates the circuit with ngspice and designs a control loop; those parts were read and not run.

As read in its documentation, the tool reports the direction of the current at each bridge and calls it a necessary condition only. Step 4 above is not from the tool: it uses the lab of the next lesson. On the AIPE website, [The DAB Isolation Stage: From Switching Waveforms to Closed-Loop Control](https://aipel.co.uk/resources/blog/dab-converter-from-principles-to-control/) goes on from here.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. De Doncker, D. M. Divan and M. H. Kheraluwala, "A three-phase soft-switched high-power-density DC/DC converter for high-power applications", *IEEE Transactions on Industry Applications*, vol. 27, no. 1, 1991.
- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapters on transformer-isolated converters and soft switching.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Flyback converter fundamentals](/academy/power-electronics/flyback-converter-fundamentals/). Next: [Soft switching: ZVS and ZCS](/academy/power-electronics/soft-switching-zvs-and-zcs/).
