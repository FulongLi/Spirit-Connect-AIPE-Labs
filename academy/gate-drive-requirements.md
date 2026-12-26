---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/practical-design/gate-drive-requirements.md
concept: gate-drive-requirements
covers: []
domain: power-electronics
en_url: /academy/power-electronics/gate-drive-requirements/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/gate_drive_sizing.py
labs:
- labs/power-electronics/gate_drive_sizing.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.gate-driving
next_links:
- title: High-side driving, bootstrap and isolation
  url: /academy/power-electronics/high-side-driving-and-isolation/
permalink: /academy/power-electronics/gate-drive-requirements/
prerequisite_links:
- title: Conduction and switching behaviour of MOSFETs and IGBTs
  url: /academy/power-electronics/conduction-and-switching-behaviour/
render_with_liquid: false
source_path: curriculum/power-electronics/practical-design/gate-drive-requirements.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: f6d10c6eced3b156dbfa7c3fd2ed3c9830eec3e0a147c29d1378bc7782e64848
title: What a gate driver must do
track: practical-design
translation_status: original
translations:
  en: /academy/power-electronics/gate-drive-requirements/
  zh: /academy/power-electronics/gate-drive-requirements-zh/
zh_url: /academy/power-electronics/gate-drive-requirements-zh/
---

<p class="academy-lesson-position">Lesson 1 of 3 · Gate driving and protection</p>

A logic signal cannot switch a power device: the gate needs charge, delivered quickly and removed quickly. This lesson sizes the driver that does it and the resistors that set the switching speed.

## What you will be able to do

- Compute the drive power and the peak gate current from the gate charge.
- Choose gate resistances for a wanted voltage slope, separately for turn-on and turn-off.
- State what a slower edge costs in switching loss and what it gains in overshoot.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d4-gate-loop.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d4-gate-loop.svg" alt="A gate loop: a driver that switches between plus 18 V and minus 4 V, a turn-on branch and a turn-off branch each with a resistor and a diode, and inside the device the internal gate resistance and the gate capacitances" loading="lazy"></picture></figure>

*Figure 1. The gate loop with separate resistors for turn-on and turn-off.*

## The gate is a capacitor

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d4-drive-power.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d4-drive-power.svg" alt="Gate-drive power against switching frequency on logarithmic axes: a straight line through 17 milliwatts at 10 kHz and 171 milliwatts at 100 kHz" loading="lazy"></picture></figure>

*Figure 2. Drive power of the representative MOSFET against switching frequency.*

In each switching period the driver puts the gate charge $$Q_G$$ into the gate and takes it out again. The charge comes from the driver supply across the gate voltage swing $$\Delta V_G$$, so the supply delivers

$$
P_{drive} = Q_G\,\Delta V_G\,f_{sw}
$$

All of this power turns into heat in the resistances of the gate loop. The gate resistance does not appear in the formula: it only decides how the heat is shared between the external resistor, the device and the driver.

## Peak current

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;d4-gate-current&quot;,&quot;id&quot;:&quot;gate-resistance&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;External gate resistance&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;d4-gate-current.f01&quot;,&quot;value&quot;:&quot;5 Ω&quot;,&quot;alt&quot;:&quot;Gate current of a turn-on with 5 ohms outside the device, 7 ohms in total: it jumps to 3.14 A, decays, and stays near 1.17 A while the drain voltage falls, from 12 to 30 nanoseconds.&quot;,&quot;readouts&quot;:[[&quot;Total gate resistance&quot;,&quot;7 Ω&quot;],[&quot;Peak gate current&quot;,&quot;3.14 A&quot;],[&quot;While the voltage falls&quot;,&quot;1.17 A&quot;]]},{&quot;frame&quot;:&quot;d4-gate-current.f02&quot;,&quot;value&quot;:&quot;7.5 Ω&quot;,&quot;alt&quot;:&quot;Gate current of a turn-on with 7.5 ohms outside the device, 9.5 ohms in total: it jumps to 2.32 A, decays, and stays near 0.91 A while the drain voltage falls, from 16 to 39 nanoseconds.&quot;,&quot;readouts&quot;:[[&quot;Total gate resistance&quot;,&quot;9.5 Ω&quot;],[&quot;Peak gate current&quot;,&quot;2.32 A&quot;],[&quot;While the voltage falls&quot;,&quot;0.91 A&quot;]]},{&quot;frame&quot;:&quot;d4-gate-current&quot;,&quot;value&quot;:&quot;10 Ω&quot;,&quot;alt&quot;:&quot;Gate current of a turn-on with 10 ohms outside the device, 12 ohms in total: it jumps to 1.83 A, decays, and stays near 0.74 A while the drain voltage falls, from 20 to 48 nanoseconds.&quot;,&quot;readouts&quot;:[[&quot;Total gate resistance&quot;,&quot;12 Ω&quot;],[&quot;Peak gate current&quot;,&quot;1.83 A&quot;],[&quot;While the voltage falls&quot;,&quot;0.74 A&quot;]]},{&quot;frame&quot;:&quot;d4-gate-current.f04&quot;,&quot;value&quot;:&quot;13 Ω&quot;,&quot;alt&quot;:&quot;Gate current of a turn-on with 13 ohms outside the device, 15 ohms in total: it jumps to 1.47 A, decays, and stays near 0.60 A while the drain voltage falls, from 24 to 59 nanoseconds.&quot;,&quot;readouts&quot;:[[&quot;Total gate resistance&quot;,&quot;15 Ω&quot;],[&quot;Peak gate current&quot;,&quot;1.47 A&quot;],[&quot;While the voltage falls&quot;,&quot;0.60 A&quot;]]},{&quot;frame&quot;:&quot;d4-gate-current.f05&quot;,&quot;value&quot;:&quot;17.3 Ω&quot;,&quot;alt&quot;:&quot;Gate current of a turn-on with 17.3 ohms outside the device, 19.3 ohms in total: it jumps to 1.14 A, decays, and stays near 0.48 A while the drain voltage falls, from 31 to 75 nanoseconds.&quot;,&quot;readouts&quot;:[[&quot;Total gate resistance&quot;,&quot;19.3 Ω&quot;],[&quot;Peak gate current&quot;,&quot;1.14 A&quot;],[&quot;While the voltage falls&quot;,&quot;0.48 A&quot;]]},{&quot;frame&quot;:&quot;d4-gate-current.f06&quot;,&quot;value&quot;:&quot;23 Ω&quot;,&quot;alt&quot;:&quot;Gate current of a turn-on with 23 ohms outside the device, 25 ohms in total: it jumps to 0.88 A, decays, and stays near 0.37 A while the drain voltage falls, from 40 to 96 nanoseconds.&quot;,&quot;readouts&quot;:[[&quot;Total gate resistance&quot;,&quot;25 Ω&quot;],[&quot;Peak gate current&quot;,&quot;0.88 A&quot;],[&quot;While the voltage falls&quot;,&quot;0.37 A&quot;]]},{&quot;frame&quot;:&quot;d4-gate-current.f07&quot;,&quot;value&quot;:&quot;30 Ω&quot;,&quot;alt&quot;:&quot;Gate current of a turn-on with 30 ohms outside the device, 32 ohms in total: it jumps to 0.69 A, decays, and stays near 0.29 A while the drain voltage falls, from 50 to 121 nanoseconds.&quot;,&quot;readouts&quot;:[[&quot;Total gate resistance&quot;,&quot;32 Ω&quot;],[&quot;Peak gate current&quot;,&quot;0.69 A&quot;],[&quot;While the voltage falls&quot;,&quot;0.29 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d4-gate-current.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d4-gate-current.svg" alt="Gate current against time during turn-on: a jump to 1.83 A, a decay, a flat part of about 0.7 A while the drain voltage falls, and a decay to zero" loading="lazy"></picture></figure>

*Figure 3. Gate current during a turn-on with 10 Ω external resistance, from the circuit model. On the AIPE website the resistance can be changed.*

At the instant the driver switches, the whole swing stands across the gate resistance. The driver must be able to deliver that peak:

$$
I_{G,peak} = \frac{\Delta V_G}{R_{G,ext} + R_{G,int}}
$$

The average supply current is tiny, $$Q_G f_{sw}$$, so the peaks come from a capacitor placed directly at the driver. A driver whose current rating is below the peak switches more slowly than the resistor suggests.

## The resistor sets the slope

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d4-slope-vs-rg.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d4-slope-vs-rg.svg" alt="Voltage slope against external gate resistance for turn-on and turn-off, falling from about 60 volts per nanosecond at 2 ohms to about 8 at 47 ohms, with the wanted 20 volts per nanosecond marked" loading="lazy"></picture></figure>

*Figure 4. Slope of the drain voltage (10 % to 90 %) against external gate resistance.*

The lesson on [switching behaviour](/academy/power-electronics/conduction-and-switching-behaviour/) showed that the drain voltage moves while the gate sits on its plateau, the Miller plateau, at the rate at which the gate current charges $$C_{GD}$$. More gate resistance means less plateau current and a slower edge.

The wanted slope $$\mathrm{d}v/\mathrm{d}t$$ is a design input. It is limited by the insulation of a motor winding, by interference, and by what the isolation of the gate driver itself tolerates, which is the subject of the next lesson.

A first value follows from $$t_{fv} \approx Q_{GD}/I_G$$. The final value is found on the circuit, or here on the circuit model, and it holds for one current and one temperature only.

Below about 9 Ω the turn-on curve of Figure 4 reads low. The fast current rise makes the voltage dip through the 90 % level before the real fall begins, which lengthens the measured time.

## Speed against loss

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d4-energy-vs-rg.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d4-energy-vs-rg.svg" alt="Turn-on energy, turn-off energy and their sum against external gate resistance; the sum rises from 0.24 millijoules at 2 ohms to 2.1 millijoules at 47 ohms" loading="lazy"></picture></figure>

*Figure 5. Switching energy against external gate resistance.*

The same resistor sets the switching loss. A slower edge keeps voltage and current together for longer. The overlap part of the turn-on energy grows in proportion to the gate resistance; the turn-off energy starts near zero and grows faster.

Choosing the gate resistance is therefore a trade: a slope the system tolerates, at the lowest loss that allows. The capacitive part $$Q_{oss}V_{dc}$$ stays whatever is chosen.

## Overshoot and two resistors

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d4-overshoot.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d4-overshoot.svg" alt="Drain voltage at turn-off for two gate resistances, both overshooting 800 V and staying below the design limit of 960 V" loading="lazy"></picture></figure>

*Figure 6. Turn-off with 5 Ω and with the resistance sized for 20 V/ns.*

At turn-off the current leaves the loop inductance $$L_\sigma$$ of the commutation path, which adds $$L_\sigma\,\mathrm{d}i/\mathrm{d}t$$ to the drain voltage. The peak must stay below the voltage limit of the device. A short loop does more for this than a large resistor.

Turn-on and turn-off rarely want the same resistance. Two resistors with a diode each, as in Figure 1, set them independently. The last lesson of this module finds that the switch that is off wants a small resistance at its gate, which conflicts with a slope limit and is solved there by a clamp.

## Worked example

The representative MOSFET switching the peak load current of the device lessons on 800 V, with a gate swing of 22 V. Its figures are **assumed**, and so is the wanted slope of 20 V/ns.

1. Drive power at the inverter's switching frequency of 10.05 kHz, which the inverter module explains: 77.7 nC × 22 V × 10.05 kHz = 17.2 mW.
2. Peak gate current: the swing of 22 V across 10 Ω outside and 2 Ω inside the device gives 1.83 A.
3. With that resistance the circuit model gives 29.1 V/ns at turn-on: too fast.
4. Sized on the circuit model for 20 V/ns: 17.3 Ω at turn-on and 17.7 Ω at turn-off, both outside the device. The estimate from the gate charge alone, which the lab prints as well, comes out too small.
5. Cost: the energy per switching period at this current rises from 0.570 mJ to 0.878 mJ.
6. Overshoot with the sized resistors: the voltage peaks at 842 V, below the design limit of 960 V.

The lab also prints the slopes at light load and when hot. Model results for a device that describes no product, not measurements. The model has no common-source inductance, which in practice slows the edges further.

## Try it

```sh
python labs/power-electronics/gate_drive_sizing.py
python labs/power-electronics/gate_drive_sizing.py --dv-dt 10e9
python labs/power-electronics/gate_drive_sizing.py --f-sw 50000
```

The script needs only Python and confirms each sized resistance by running the circuit model with it. It takes a few seconds. Predict first: at 50 kHz, which results change and which stay?

## Check yourself

1. $$Q_G$$ = 120 nC, gate swing 20 V, 40 kHz. What is the drive power?
2. The same gate is driven through a total of 8 Ω. What peak current must the driver deliver?
3. Doubling the gate resistance: what happens to the drive power?
4. An edge of 800 V is wanted in 40 ns, and $$Q_{GD}$$ = 30 nC. Roughly what gate current is needed at the plateau?
5. The loop inductance is 30 nH and the current falls at 2 A/ns. What overshoot does that add?

<details markdown="1"><summary>Answers</summary>

1. 120 nC × 20 V × 40 kHz = 96 mW.
2. 20/8 = 2.5 A.
3. Nothing. The same charge moves through the same voltage; only the place where the heat appears shifts towards the external resistor.
4. 30 nC/40 ns = 0.75 A.
5. 30 nH × 2 A/ns = 60 V.

</details>

## Where AIPE uses this

No AIPE tool sizes a gate drive yet; this lab is the only place in the AIPE repositories where it is done. The load current and DC-link voltage it starts from are those that [AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/component-stress.md) computes for each switch position. On the AIPE website, [Gate Charge, Nonlinear Capacitance and Dynamic On-Resistance](https://aipel.co.uk/resources/blog/gate-charge-capacitance-dynamic-resistance/) describes how the gate charge is measured.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on gate and base drive circuits.
- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: switching loss and gate drive.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Buck-boost converter fundamentals](/academy/power-electronics/buck-boost-converter-fundamentals/). The device driven here is that of [Conduction and switching behaviour of MOSFETs and IGBTs](/academy/power-electronics/conduction-and-switching-behaviour/). Next: [High-side driving, bootstrap and isolation](/academy/power-electronics/high-side-driving-and-isolation/).
