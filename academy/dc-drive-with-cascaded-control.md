---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/machines-and-drives/drives-and-control/dc-drive-with-cascaded-control.md
concept: dc-drive-with-cascaded-control
covers: []
domain: machines-and-drives
en_url: /academy/machines-and-drives/dc-drive-with-cascaded-control/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/machines-and-drives/md_dc_drive.py
labs:
- labs/machines-and-drives/md_dc_drive.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: md.drive-systems
next_links:
- title: 'The induction machine: slip and the equivalent circuit'
  url: /academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit/
permalink: /academy/machines-and-drives/dc-drive-with-cascaded-control/
prerequisite_links:
- title: 'The mechanical side: load, inertia and four quadrants'
  url: /academy/machines-and-drives/mechanical-load-and-four-quadrant-operation/
- title: Cascaded loops, limits and anti-windup
  url: /academy/power-electronics/cascaded-loops-limits-and-anti-windup/
- title: Single-phase half- and full-bridge inverter
  url: /academy/power-electronics/single-phase-inverter-and-pwm/
render_with_liquid: false
source_path: curriculum/machines-and-drives/drives-and-control/dc-drive-with-cascaded-control.md
source_revision: 3e7d2ce374f51a185b99087f741dae169391d450
source_sha256: 9e054ee12c2c8466f7bba171f5d3915ad4132530fc4efa5e521d81b4d1a5c9c1
title: 'The DC drive: a current loop inside a speed loop'
track: drives-and-control
translation_status: original
translations:
  en: /academy/machines-and-drives/dc-drive-with-cascaded-control/
  zh: /academy/machines-and-drives/dc-drive-with-cascaded-control-zh/
zh_url: /academy/machines-and-drives/dc-drive-with-cascaded-control-zh/
---

> Module: `md.drive-systems` · Drive systems, lesson 2 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/machines-and-drives/md_dc_drive.py`

A machine, a converter and a load become a drive when something decides the voltage. This lesson closes two loops round the DC machine, one for its current and one for its speed, and starts it under a current limit.

## What you will be able to do

- Draw the drive and its two loops, and say why the current loop is the inner one.
- Tune the current controller and, a decade below it, the speed controller, and read both phase margins.
- Set the current limit with anti-windup, and follow a start and a load step.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md07-loops.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md07-loops.svg" alt="Block diagram: the speed reference enters a summing junction, then a speed PI controller and a limiter give the current reference; a second junction, a current PI controller and the chopper give the armature voltage, from which the back-EMF, the constant times the speed, is taken off; the armature turns the rest into current and the constant turns the current into torque; a fourth junction takes off the load torque and the inertia turns the rest into speed; the current returns to the second junction and the speed to the first" loading="lazy"></picture></figure>

*Figure 1. The two loops of the DC drive: the output of the speed controller, limited to ±16 A, is the reference of the current loop. The back-EMF $$e = k\,\omega$$ follows the speed; only the load torque $$T_\mathrm{L}$$ comes from outside.*

The machine is that of the course drive (`labs/machines-and-drives/drive_design.py`). All its parameters are representative and assumed; they describe no product.

The structure is the cascade of [Cascaded loops, limits and anti-windup](/academy/power-electronics/cascaded-loops-limits-and-anti-windup/). The current loop is the inner one because the torque is $$k\,i$$: the current is what the speed controller needs and what must be limited, and the armature is the fast part of the plant.

## The chopper: two legs of the inverter

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md07-drive.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md07-drive.svg" alt="A circuit: a DC-link capacitor feeds two rails, two legs of two transistors each stand between the rails, and the armature of a DC machine is joined to the midpoints of the legs; a shaft joins the machine to a block for the fan" loading="lazy"></picture></figure>

*Figure 2. The DC machine between two legs of the course inverter, on its 800 V DC link.*

Two legs form the full bridge of [Single-phase half- and full-bridge inverter](/academy/power-electronics/single-phase-inverter-and-pwm/). With the modulation index $$M$$, between −1 and 1, and the DC-link voltage $$V_{dc}$$ (V), the mean armature voltage $$v$$ (V) is

$$
v = M\,V_{dc}
$$

The rated 400 V needs $$M$$ = 0.50. Voltage and current can each have either sign, so the drive works in all four quadrants.

## The current loop: the armature is the plant

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md07-current.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md07-current.svg" alt="Two plots against frequency: the loop gain of the current loop falls in a straight line and crosses 0 dB near 500 Hz; its phase starts at minus 90 degrees and falls with frequency, leaving a margin of about 63 degrees at the crossover; the phase of the closed loop is near zero at low frequency" loading="lazy"></picture></figure>

*Figure 3. Loop gain of the current loop, and the phase of the closed loop.*

With the resistance $$R$$ (Ω), the inductance $$L$$ (H), the constant $$k$$ and the angular speed $$\omega$$ (rad/s), the armature obeys

$$
L\,\frac{di}{dt} = v - R\,i - k\,\omega
$$

From voltage to current the plant is $$1/(R + sL)$$, with a pole at 11.9 Hz. As in [The dq frame and the current loop](/academy/power-electronics/dq-frame-and-current-loop/), the zero of the PI controller is put on that pole. The crossover frequency $$f_{ci}$$ (Hz) then fixes both gains:

$$
K_{pi} = 2\pi f_{ci}\,L, \qquad K_{ii} = 2\pi f_{ci}\,R
$$

For 502.5 Hz they are 63.1 Ω and 4736 Ω/s; an ohm is a volt per ampere, the V/A of that lesson. The loop gain is a plain integrator, which alone would leave 90°. The lab models sampling and PWM as that lesson does, as a delay of one and a half switching periods at 10.05 kHz: 62.8° remain.

The back-EMF $$k\,\omega$$ is a slow disturbance, which the integrator removes.

## The speed loop: the inertia is the plant

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;md07-speed&quot;,&quot;id&quot;:&quot;speed-crossover&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Crossover of the speed loop&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;md07-speed.f01&quot;,&quot;value&quot;:&quot;5 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 5 Hz round a current loop at 502.5 Hz: gain 1.3 A s/rad, phase margin 85.1°; when the load is taken off, the speed deviates by +1.72 rad/s at most and is back at a tenth of that after 435 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;1.3 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;85.1°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+1.72 rad/s&quot;]]},{&quot;frame&quot;:&quot;md07-speed.f02&quot;,&quot;value&quot;:&quot;10 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 10 Hz round a current loop at 502.5 Hz: gain 2.6 A s/rad, phase margin 81.1°; when the load is taken off, the speed deviates by +0.90 rad/s at most and is back at a tenth of that after 206 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;2.6 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;81.1°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+0.90 rad/s&quot;]]},{&quot;frame&quot;:&quot;md07-speed.f03&quot;,&quot;value&quot;:&quot;20 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 20 Hz round a current loop at 502.5 Hz: gain 5.2 A s/rad, phase margin 78.3°; when the load is taken off, the speed deviates by +0.46 rad/s at most and is back at a tenth of that after 100 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;5.2 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;78.3°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+0.46 rad/s&quot;]]},{&quot;frame&quot;:&quot;md07-speed.f04&quot;,&quot;value&quot;:&quot;30 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 30 Hz round a current loop at 502.5 Hz: gain 7.9 A s/rad, phase margin 76.6°; when the load is taken off, the speed deviates by +0.31 rad/s at most and is back at a tenth of that after 66 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;7.9 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;76.6°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+0.31 rad/s&quot;]]},{&quot;frame&quot;:&quot;md07-speed&quot;,&quot;value&quot;:&quot;50.25 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 50.25 Hz round a current loop at 502.5 Hz: gain 13.2 A s/rad, phase margin 73.8°; when the load is taken off, the speed deviates by +0.19 rad/s at most and is back at a tenth of that after 39 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;13.2 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;73.8°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+0.19 rad/s&quot;]]},{&quot;frame&quot;:&quot;md07-speed.f06&quot;,&quot;value&quot;:&quot;75 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 75 Hz round a current loop at 502.5 Hz: gain 19.6 A s/rad, phase margin 70.7°; when the load is taken off, the speed deviates by +0.13 rad/s at most and is back at a tenth of that after 25 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;19.6 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;70.7°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+0.13 rad/s&quot;]]},{&quot;frame&quot;:&quot;md07-speed.f07&quot;,&quot;value&quot;:&quot;100 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 100 Hz round a current loop at 502.5 Hz: gain 26.2 A s/rad, phase margin 67.7°; when the load is taken off, the speed deviates by +0.10 rad/s at most and is back at a tenth of that after 19 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;26.2 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;67.7°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+0.10 rad/s&quot;]]},{&quot;frame&quot;:&quot;md07-speed.f08&quot;,&quot;value&quot;:&quot;150 Hz&quot;,&quot;alt&quot;:&quot;Speed loop crossing at 150 Hz round a current loop at 502.5 Hz: gain 39.3 A s/rad, phase margin 61.8°; when the load is taken off, the speed deviates by +0.07 rad/s at most and is back at a tenth of that after 12 ms.&quot;,&quot;readouts&quot;:[[&quot;Gain of the speed controller&quot;,&quot;39.3 A s/rad&quot;],[&quot;Phase margin&quot;,&quot;61.8°&quot;],[&quot;Largest deviation of the speed&quot;,&quot;+0.07 rad/s&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md07-speed.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md07-speed.svg" alt="Three plots against time after a load step, with five lines of text above them: the speed rises by about 0.2 rad/s and returns to the rated speed within about 50 ms; the armature current falls from 12.8 A to 9.6 A; the third plot enlarges the first 100 ms of the speed" loading="lazy"></picture></figure>

*Figure 4. A load torque of 7.68 N m taken off the shaft at rated speed, with the speed loop crossing at 50.25 Hz. On the AIPE website the crossover of the speed loop can be changed.*

With the inertia $$J$$ (kg m²) and the load torque $$T_\mathrm{L}$$ (N m), the equation of motion is

$$
J\,\frac{d\omega}{dt} = k\,i - T_\mathrm{L}
$$

Well below its crossover the closed current loop passes its reference on, so the speed controller sees $$k/(Js)$$. Its proportional gain $$K_{p\omega}$$ follows from its crossover $$f_{c\omega}$$ (Hz):

$$
K_{p\omega} = \frac{2\pi f_{c\omega}\,J}{k}
$$

For 50.25 Hz it is 13.2 A s/rad. The zero lies at a fifth of the crossover, as in the cascade lesson: 10.05 Hz, an integral gain of 831 A/rad.

The PI on $$k/(Js)$$ alone leaves the arctangent of five, 78.7°. The margins are read where the loops really cross, 51.3 Hz and 506.5 Hz: the rules ignore the integral part and the sampling. There the fan's damping, the slope of $$T_\mathrm{L}$$ at rated speed, raises the margin to 79.6°; the closed current loop lags by 5.8°, and 73.8° remain.

The load step of Figure 4 takes 20 % of the rated torque, the margin above the fan load, off the shaft; added instead, it would put the drive on its current limit. The speed rises by 0.19 rad/s at most, and the current falls from 12.8 A to 9.6 A.

A loop at 5 Hz lets the speed move by 1.72 rad/s. One at 150 Hz holds it to 0.07 rad/s and keeps 61.8°. The decade between the loops is a reserve for what the model omits: the delay and the filter of a speed measurement.

## The limit, and the start

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md07-start.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md07-start.svg" alt="Three plots against time for a start from standstill, over three and a half seconds: the speed climbs to its reference in about two thirds of a second without overshoot; the armature current sits at 16 A during the run-up and then falls to 12.8 A; the armature voltage climbs with the speed to about 400 V; green curves show the start without anti-windup, whose speed runs on to about 176 rad/s and stays above the reference for over two seconds while the voltage climbs to about 446 V" loading="lazy"></picture></figure>

*Figure 5. The start: the speed reference steps from standstill to 156.7 rad/s. Green: the same start without anti-windup.*

At the step the speed controller asks for more current than the machine may carry: the limit holds the reference at 16 A. The drive is then a current source. The reference leaves the limit after 0.665 s, at 155.5 rad/s, where the proportional part lets go.

A constant 16 A would reach that speed in 0.656 s, and rated speed in the 0.67 s of [The mechanical side: load, inertia and four quadrants](/academy/machines-and-drives/mechanical-load-and-four-quadrant-operation/). The back-EMF is a ramp, which keeps the current 0.12 A behind its reference. At first the current controller asks for 1010 V; the bridge gives 800 V.

Clamping stops the speed controller's integrator while the limit acts. The speed arrives without overshoot, at 12.8 A and 395.2 V.

Without anti-windup the integrator winds up, and the drive stays at its limit until it has unwound. The speed runs on to 175.7 rad/s, where 16 A balances the fan load, and stays above its reference for 2.40 s. This needs 446 V: the bridge can supply it, the machine's rated 400 V would not allow it.

## Worked example

The course drive on the full bridge; every value is assumed.

1. Chopper: on the 800 V link the rated 400 V needs $$M$$ = 0.50.
2. Current loop at 502.5 Hz with $$L$$ = 20 mH: $$K_{pi} = 2\pi f_{ci} L$$ = 63.1 Ω. Phase margin: 62.8°.
3. Speed loop at 50.25 Hz with $$J$$ = 0.10 kg m² and $$k$$ = 2.4 N m/A: $$K_{p\omega} = 2\pi f_{c\omega} J/k$$ = 13.2 A s/rad. Phase margin: 73.8°.
4. Start under the limit of 16 A: the reference leaves the limit after 0.665 s; a constant 16 A would reach rated speed in 0.67 s.

Loop gains and an averaged simulation, not a measurement: no ripple, a current loop with the delay of sampling and PWM, and a speed measured without delay or filter.

## Try it

```sh
python labs/machines-and-drives/md_dc_drive.py
python labs/machines-and-drives/md_dc_drive.py --speed-crossover 150
python labs/machines-and-drives/md_dc_drive.py --load-step -0.8
```

`--traces` prints the curves too.

Predict first: at 150 Hz, what happens to the gain, to the largest deviation after the load step, and to the time at the limit?

## Check yourself

1. An armature has 0.5 Ω and 5 mH. Which gains put the crossover of its current loop at 1 kHz, with the zero of the PI on the plant pole?
2. A drive has an inertia of 0.02 kg m² and a constant of 0.8 N m/A. Which proportional gain puts the crossover of its speed loop at 80 Hz, and what current does it ask for at a speed error of 0.5 rad/s?
3. Speed controller and inertia alone leave a phase margin of 78°. The closed current loop lags by 9° at the crossover. What is the margin?
4. The drive of question 2 is limited to 20 A and has no load torque. How long does it take from standstill to 300 rad/s?
5. A full bridge on a 600 V link must put a mean of −150 V across an armature that carries +10 A. Which modulation index is needed, and where does the power go?

<details markdown="1"><summary>Answers</summary>

1. $$K_{pi} = 2\pi f_{ci} L$$ = 2π × 1000 Hz × 0.005 H = 31.4 Ω, and $$K_{ii} = 2\pi f_{ci} R$$ = 2π × 1000 Hz × 0.5 Ω = 3142 Ω/s.
2. $$K_{p\omega} = 2\pi f_{c\omega} J/k$$ = 2π × 80 Hz × 0.02 kg m² / 0.8 N m/A = 12.6 A s/rad. At 0.5 rad/s the proportional part asks for 12.6 A s/rad × 0.5 rad/s = 6.3 A.
3. 78° − 9° = 69°.
4. The torque is 0.8 N m/A × 20 A = 16 N m, so $$d\omega/dt$$ = 16 N m / 0.02 kg m² = 800 rad/s². The start takes 300 rad/s / 800 rad/s² = 0.375 s.
5. $$M = v/V_{dc}$$ = −150 V / 600 V = −0.25. The power $$v\,i$$ = −150 V × 10 A = −1500 W is negative: 1.5 kW flows back into the DC link.

</details>

## Where AIPE uses this

AC drives keep this structure and replace the inner loop by the [dq current loop of the inverter](/academy/power-electronics/dq-frame-and-current-loop/). No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- N. Mohan, *Electric Machines and Drives: A First Course*, Wiley, 2012: the chapter on designing feedback controllers for motor drives.
- W. Leonhard, *Control of Electrical Drives*, 3rd edition, Springer, 2001: the chapters on the control of the separately excited DC machine.

This lesson builds on [Cascaded loops, limits and anti-windup](/academy/power-electronics/cascaded-loops-limits-and-anti-windup/) and [Single-phase half- and full-bridge inverter](/academy/power-electronics/single-phase-inverter-and-pwm/). Previous: [The mechanical side: load, inertia and four quadrants](/academy/machines-and-drives/mechanical-load-and-four-quadrant-operation/). Next: [The induction machine: slip and the equivalent circuit](/academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit/).
