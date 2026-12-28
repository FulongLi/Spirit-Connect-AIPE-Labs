---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/machines-and-drives/dc-and-ac-machines/induction-machine-slip-and-equivalent-circuit.md
concept: induction-machine-slip-and-equivalent-circuit
covers: []
domain: machines-and-drives
en_url: /academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/machines-and-drives/md_induction_circuit.py
labs:
- labs/machines-and-drives/md_induction_circuit.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: md.induction-machines
next_links:
- title: The torque-speed curve, starting and the two tests
  url: /academy/machines-and-drives/induction-machine-torque-speed-and-starting/
permalink: /academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit/
prerequisite_links:
- title: Windings and the rotating field
  url: /academy/machines-and-drives/windings-mmf-and-the-rotating-field/
- title: 'The power transformer: tests, losses and regulation'
  url: /academy/machines-and-drives/transformer-tests-losses-and-regulation/
render_with_liquid: false
source_path: curriculum/machines-and-drives/dc-and-ac-machines/induction-machine-slip-and-equivalent-circuit.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 92c9f9b2fc7acd6ee2afa742fd691f7048fe7ad220bcfec8b8c2c5bb3a0780cb
title: 'The induction machine: slip and the equivalent circuit'
track: dc-and-ac-machines
translation_status: original
translations:
  en: /academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit/
  zh: /academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit-zh/
zh_url: /academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit-zh/
---

> Module: `md.induction-machines` · Induction machines, lesson 1 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/machines-and-drives/md_induction_circuit.py`

Nothing is connected to the rotor of an induction machine: the turning field of the stator induces its currents. This lesson shows why that needs a small difference in speed, the slip, and reads current, torque and efficiency from a circuit with one element that depends on it.

## What you will be able to do

- Explain how the turning field induces the rotor currents and why torque needs slip.
- Build the per-phase equivalent circuit as a transformer whose secondary resistance depends on slip, and compute current, power factor, torque and efficiency at a slip.
- Follow the power from the terminals to the shaft, and read a nameplate against the circuit.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-circuit.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-circuit.svg" alt="A circuit: an AC source feeds two lines; a resistor for the core loss lies across them; a resistor and an inductor follow in series; an inductor for the magnetising current lies across the lines; and a second inductor leads to a highlighted resistor, the rotor resistance divided by the slip, that closes the circuit" loading="lazy"></picture></figure>

*Figure 1. The per-phase equivalent circuit of the induction machine of the course drive.*

The machine is that of the course drive (`labs/machines-and-drives/drive_design.py`): 7.5 kW, 400 V, 50 Hz, 4 poles, in star. All its parameters are representative and assumed; they describe no product.

The circuit shows one phase of the star equivalent: with the line-to-line voltage $$V$$, the source is $$V_\varphi = V/\sqrt{3}$$, 230.9 V. It follows [The power transformer: tests, losses and regulation](/academy/machines-and-drives/transformer-tests-losses-and-regulation/): the stator is the primary and the rotor the secondary, referred to the stator. Unlike there, the course design places the core-loss resistance $$R_c$$ at the terminals and the magnetising reactance behind the stator branch: a simplification that makes the core loss the same 160 W at every slip.

Two things differ: the air gap makes the magnetising reactance small, 33.9 Ω, so its current is large, and the rotor resistance is divided by the slip $$s$$.

## Torque needs slip

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-slip.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-slip.svg" alt="A stator ring with three windings seen along the shaft, and inside it a rotor with eight bars. A thick arrow through the centre is the field; a long curved arrow outside shows it turning, a shorter one inside shows the rotor turning the same way. Bars in front of the field arrow carry a dot, bars behind it a cross" loading="lazy"></picture></figure>

*Figure 2. Stator and rotor of the course machine at its rated point, seen along the shaft. The stator conductors are drawn for the field only, the magnetising part of the stator current; the rotor bars show the induced currents.*

The stator makes a field that turns at the synchronous speed $$n_s = 60\,f/p$$, here 1500 rpm ([Windings and the rotating field](/academy/machines-and-drives/windings-mmf-and-the-rotating-field/)). The rotor is a cage of bars, short-circuited at both ends. A field that passes a bar induces a voltage, the voltage drives a current, and the force on it drags the rotor after the field.

If the rotor turned as fast as the field, nothing would pass its bars: no voltage, no current, no torque. So it runs a little slower, at the speed $$n$$. The slip is that difference as a share of the synchronous speed; it sets the frequency $$f_r$$ of the rotor currents:

$$
s = \frac{n_s - n}{n_s}, \qquad f_r = s\,f
$$

At the rated point the rotor turns at 1457 rpm: the field passes it at 43 rpm, a slip of 2.84 %, and the rotor currents alternate at 1.42 Hz.

## A transformer whose secondary turns

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-split.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-split.svg" alt="A circuit of the rotor branch: from two terminals at the air gap, an inductor and a resistor in series, the rotor resistance, lead to a highlighted resistor that closes the circuit and stands for the mechanical power" loading="lazy"></picture></figure>

*Figure 3. The rotor branch at the rated slip, with its resistance split in two.*

At standstill the rotor is the short-circuited secondary of a transformer. At the slip $$s$$ the field passes it $$s$$ times as fast, so the induced voltage and the rotor leakage reactance both shrink by the factor $$s$$. With the standstill voltage $$E$$, the resistance $$R_r'$$ and the leakage reactance $$X_{lr}'$$, referred to the stator, the rotor current is

$$
I_r' = \frac{s\,E}{R_r' + j\,s\,X_{lr}'}
$$

$$
{} = \frac{E}{R_r'/s + j\,X_{lr}'}
$$

The second form is a circuit at the stator frequency; only its resistance depends on the slip.

Split it: $$R_r'/s = R_r' + R_r'\,(1-s)/s$$. The first part, 0.50 Ω, is the copper of the rotor. The power in the second, 17.1 Ω at the rated slip, is no heat: it leaves through the shaft.

## From the terminals to the shaft

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;md08-flow&quot;,&quot;id&quot;:&quot;slip&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Slip&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;md08-flow.f01&quot;,&quot;value&quot;:&quot;0.5 %&quot;,&quot;alt&quot;:&quot;At a slip of 0.5 % the machine takes 1.72 kW at 7.0 A; 1.47 kW cross the air gap and 1.39 kW reach the shaft, an efficiency of 80.9 %. The losses: core 160 W, stator copper 86 W, rotor copper 7 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;1.39 kW&quot;],[&quot;Efficiency&quot;,&quot;80.9 %&quot;],[&quot;Current&quot;,&quot;7.0 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f02&quot;,&quot;value&quot;:&quot;1 %&quot;,&quot;alt&quot;:&quot;At a slip of 1 % the machine takes 3.18 kW at 8.1 A; 2.90 kW cross the air gap and 2.80 kW reach the shaft, an efficiency of 88.1 %. The losses: core 160 W, stator copper 113 W, rotor copper 29 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;2.80 kW&quot;],[&quot;Efficiency&quot;,&quot;88.1 %&quot;],[&quot;Current&quot;,&quot;8.1 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f03&quot;,&quot;value&quot;:&quot;1.5 %&quot;,&quot;alt&quot;:&quot;At a slip of 1.5 % the machine takes 4.61 kW at 9.5 A; 4.29 kW cross the air gap and 4.15 kW reach the shaft, an efficiency of 90.1 %. The losses: core 160 W, stator copper 158 W, rotor copper 64 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;4.15 kW&quot;],[&quot;Efficiency&quot;,&quot;90.1 %&quot;],[&quot;Current&quot;,&quot;9.5 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f04&quot;,&quot;value&quot;:&quot;2 %&quot;,&quot;alt&quot;:&quot;At a slip of 2 % the machine takes 6.02 kW at 11.2 A; 5.64 kW cross the air gap and 5.45 kW reach the shaft, an efficiency of 90.6 %. The losses: core 160 W, stator copper 219 W, rotor copper 113 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;5.45 kW&quot;],[&quot;Efficiency&quot;,&quot;90.6 %&quot;],[&quot;Current&quot;,&quot;11.2 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow&quot;,&quot;value&quot;:&quot;2.84 %&quot;,&quot;alt&quot;:&quot;At a slip of 2.84 % the machine takes 8.31 kW at 14.3 A; 7.80 kW cross the air gap and 7.50 kW reach the shaft, an efficiency of 90.2 %. The losses: core 160 W, stator copper 357 W, rotor copper 222 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;7.50 kW&quot;],[&quot;Efficiency&quot;,&quot;90.2 %&quot;],[&quot;Current&quot;,&quot;14.3 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f06&quot;,&quot;value&quot;:&quot;4 %&quot;,&quot;alt&quot;:&quot;At a slip of 4 % the machine takes 11.30 kW at 18.6 A; 10.52 kW cross the air gap and 10.03 kW reach the shaft, an efficiency of 88.8 %. The losses: core 160 W, stator copper 612 W, rotor copper 421 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;10.03 kW&quot;],[&quot;Efficiency&quot;,&quot;88.8 %&quot;],[&quot;Current&quot;,&quot;18.6 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f07&quot;,&quot;value&quot;:&quot;5 %&quot;,&quot;alt&quot;:&quot;At a slip of 5 % the machine takes 13.69 kW at 22.3 A; 12.65 kW cross the air gap and 11.94 kW reach the shaft, an efficiency of 87.2 %. The losses: core 160 W, stator copper 882 W, rotor copper 632 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;11.94 kW&quot;],[&quot;Efficiency&quot;,&quot;87.2 %&quot;],[&quot;Current&quot;,&quot;22.3 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f08&quot;,&quot;value&quot;:&quot;6 %&quot;,&quot;alt&quot;:&quot;At a slip of 6 % the machine takes 15.90 kW at 25.9 A; 14.55 kW cross the air gap and 13.60 kW reach the shaft, an efficiency of 85.5 %. The losses: core 160 W, stator copper 1190 W, rotor copper 873 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;13.60 kW&quot;],[&quot;Efficiency&quot;,&quot;85.5 %&quot;],[&quot;Current&quot;,&quot;25.9 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f09&quot;,&quot;value&quot;:&quot;8 %&quot;,&quot;alt&quot;:&quot;At a slip of 8 % the machine takes 19.76 kW at 32.6 A; 17.71 kW cross the air gap and 16.22 kW reach the shaft, an efficiency of 82.1 %. The losses: core 160 W, stator copper 1886 W, rotor copper 1417 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;16.22 kW&quot;],[&quot;Efficiency&quot;,&quot;82.1 %&quot;],[&quot;Current&quot;,&quot;32.6 A&quot;]]},{&quot;frame&quot;:&quot;md08-flow.f10&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;At a slip of 10 % the machine takes 22.89 kW at 38.5 A; 20.08 kW cross the air gap and 18.00 kW reach the shaft, an efficiency of 78.6 %. The losses: core 160 W, stator copper 2644 W, rotor copper 2008 W, friction and windage 75 W.&quot;,&quot;readouts&quot;:[[&quot;Shaft power&quot;,&quot;18.00 kW&quot;],[&quot;Efficiency&quot;,&quot;78.6 %&quot;],[&quot;Current&quot;,&quot;38.5 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-flow.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-flow.svg" alt="Lines of text with slip, speed, current and efficiency. Three bars on one scale show the power at the terminals, across the air gap and at the shaft, each a little shorter than the one before. Four short bars on a second scale show the core loss, the copper losses of stator and rotor, and friction and windage" loading="lazy"></picture></figure>

*Figure 4. The power on its way and the four losses, at the rated slip. On the AIPE website the slip can be changed.*

The core loss and the stator copper loss stay in the stator. The rest crosses the air gap, $$P_\text{ag} = 3\,I_r'^2\,R_r'/s$$, and the split of the resistance divides it:

$$
P_\text{Cu,r} = s\,P_\text{ag}
$$

$$
P_\text{mech} = (1 - s)\,P_\text{ag}
$$

$$
T = \frac{P_\text{ag}}{\omega_s}
$$

The slip is the share of the air-gap power that heats the rotor, so machines are built for a small slip. Friction and windage take a last part of $$P_\text{mech}$$. The air-gap torque $$T$$ is the air-gap power over the synchronous angular speed $$\omega_s = 2\pi n_s/60$$.

## Current, power factor and efficiency at a slip

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-curves.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-curves.svg" alt="Two plots against the slip. Above, the stator current starts at about half its rated value and grows almost in a straight line. Below, the power factor climbs steeply and flattens, and the efficiency rises quickly, peaks a little below the rated slip and falls slowly beyond it" loading="lazy"></picture></figure>

*Figure 5. Stator current, power factor and efficiency of the course machine against the slip.*

Solving the circuit at a slip gives the stator current $$I_s$$, its angle $$\varphi$$ behind the voltage, and the input $$P_\text{in} = \sqrt{3}\,V I_s \cos\varphi$$. At a slip of 1 % the machine draws 8.1 A at a power factor of only 0.569: most of it magnetises the air gap. Up to the rated slip the air-gap torque grows nearly with the slip: 18.5 N m at 1 %, 35.9 N m at 2 %.

Beyond the rated slip the copper losses grow fast: at 5 % the machine draws 22.3 A and the efficiency falls from its best, 90.6 %, to 87.2 %.

## Reading a nameplate against the circuit

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-speeds.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md08-speeds.svg" alt="An axis of speed with marks at the synchronous speeds of a 50 Hz supply for two, four and six poles, and a dot just below the mark for four poles. A second axis enlarges that neighbourhood and shows the small gap between the dot and the mark" loading="lazy"></picture></figure>

*Figure 6. The speed of the assumed nameplate among the synchronous speeds of a 50 Hz supply.*

A nameplate of this machine would carry the rated point of the circuit, rounded. The lines are assumed.

| Line | Assumed value |
| --- | --- |
| Shaft power | 7.5 kW |
| Supply | 400 V, 50 Hz |
| Speed | 1457 rpm |
| Current | 14.3 A |
| Power factor | 0.840 |

The speed lies just below 1500 rpm: 4 poles, and a slip of 43 rpm in 1500 rpm, 2.87 %. The input $$\sqrt{3}\,V I_s \cos\varphi$$ is 8.32 kW, so the efficiency is 90.1 %. The circuit has 2.84 %, 8.31 kW and 90.2 %: the lines are rounded.

## Worked example

The course machine at its rated point; every value is assumed.

1. Speed: the field turns at 1500 rpm; at a slip of 2.84 % the rotor turns at 1457 rpm.
2. Input: 14.3 A at a power factor of 0.840: 8314 W.
3. Stator: 160 W in the core and 357 W in the copper stay; 7797 W cross the air gap.
4. Rotor: the copper loss is $$s\,P_\text{ag}$$ = 222 W; friction and windage take 75 W.
5. Torque: 49.6 N m in the air gap, 49.1 N m at the shaft, with 7500 W.
6. Efficiency: 7500 W of 8314 W, 90.2 %.

A calculation with assumed, constant parameters, not a measurement; the lab carries more digits.

## Try it

```sh
python labs/machines-and-drives/md_induction_circuit.py
python labs/machines-and-drives/md_induction_circuit.py --slip 0.05
```

The script needs only Python; `rated`, `operation` and `nameplate` hold this lesson's values.

Predict first: at a slip of 5 %, which share of the air-gap power heats the rotor, and is the efficiency above or below the rated one?

## Check yourself

1. A machine with six poles on a 50 Hz supply runs at 970 rpm. What are its slip and the frequency of its rotor currents?
2. At a slip of 3 %, 20 kW cross the air gap of a machine. How much heats the rotor, and how much becomes mechanical power?
3. A load drives the rotor to exactly the synchronous speed. What are the rotor current and the torque, and what does the stator still draw?
4. A rotor resistance of 0.4 Ω, referred to the stator, stands in the circuit at a slip of 2 %. Which resistance does the rotor branch show, and how does it split?
5. An assumed nameplate reads 11 kW, 400 V, 50 Hz, 1460 rpm, 21 A, power factor 0.85. Find the poles, the slip, the input power and the efficiency.

<details markdown="1"><summary>Answers</summary>

1. Six poles are 3 pole pairs: $$n_s$$ = 60 × 50 Hz / 3 = 1000 rpm. The slip is 30 rpm of 1000 rpm, 3 %, and $$f_r$$ = 0.03 × 50 Hz = 1.5 Hz.
2. The rotor copper loss is $$s\,P_\text{ag}$$ = 0.03 × 20 kW = 600 W. The mechanical power is the rest, 19.4 kW.
3. Nothing passes the bars, so the rotor current and the torque are zero: $$R_r'/s$$ is infinite and the rotor branch is open. The stator still draws the magnetising current and the current of the core loss.
4. $$R_r'/s$$ = 0.4 Ω / 0.02 = 20 Ω. Of it, 0.4 Ω is the copper of the rotor and 19.6 Ω stands for the mechanical power.
5. The speed lies just below 1500 rpm: 4 poles. The slip is 40 rpm of 1500 rpm, 2.67 %. $$P_\text{in}$$ = √3 × 400 V × 21 A × 0.85 = 12.37 kW, and the efficiency is 11 kW / 12.37 kW = 88.9 %.

</details>

## Where AIPE uses this

[The torque-speed curve, starting and the two tests](/academy/machines-and-drives/induction-machine-torque-speed-and-starting/) takes this circuit over the whole range of slip and measures its elements. No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. E. Fitzgerald, C. Kingsley and S. D. Umans, *Electric Machinery*, 6th edition, McGraw-Hill, 2003: the chapter on polyphase induction machines.
- S. J. Chapman, *Electric Machinery Fundamentals*, 5th edition, McGraw-Hill, 2012: the chapter on induction motors.

This lesson builds on [Windings and the rotating field](/academy/machines-and-drives/windings-mmf-and-the-rotating-field/) and [The power transformer: tests, losses and regulation](/academy/machines-and-drives/transformer-tests-losses-and-regulation/). Previous: [The DC drive: a current loop inside a speed loop](/academy/machines-and-drives/dc-drive-with-cascaded-control/). Next: [The torque-speed curve, starting and the two tests](/academy/machines-and-drives/induction-machine-torque-speed-and-starting/).
