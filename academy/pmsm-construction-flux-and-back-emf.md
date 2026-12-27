---
academic_references:
- mit-6-685-2013
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/machines-and-drives/dc-and-ac-machines/pmsm-construction-flux-and-back-emf.md
concept: pmsm-construction-flux-and-back-emf
covers: []
domain: machines-and-drives
en_url: /academy/machines-and-drives/pmsm-construction-flux-and-back-emf/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/machines-and-drives/md_pm_machine.py
labs:
- labs/machines-and-drives/md_pm_machine.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: md.pmsm
next_links:
- title: 'dq models of AC machines: the machine as two DC circuits'
  url: /academy/machines-and-drives/space-vectors-and-machine-dq-equations/
permalink: /academy/machines-and-drives/pmsm-construction-flux-and-back-emf/
prerequisite_links:
- title: 'The synchronous machine: a rotor locked to the field'
  url: /academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque/
- title: 'More from the same DC bus: third-harmonic injection and space-vector modulation'
  url: /academy/power-electronics/third-harmonic-injection-and-svm/
- title: The dq frame and the current loop
  url: /academy/power-electronics/dq-frame-and-current-loop/
render_with_liquid: false
source_path: curriculum/machines-and-drives/dc-and-ac-machines/pmsm-construction-flux-and-back-emf.md
source_revision: 3e7d2ce374f51a185b99087f741dae169391d450
source_sha256: 74697b17286fc7586efc09e488a8196fc38d037989ecf9b270ce161ec6c69c8e
title: 'The permanent-magnet machine: magnets, flux linkage and back-EMF'
track: dc-and-ac-machines
translation_status: original
translations:
  en: /academy/machines-and-drives/pmsm-construction-flux-and-back-emf/
  zh: /academy/machines-and-drives/pmsm-construction-flux-and-back-emf-zh/
zh_url: /academy/machines-and-drives/pmsm-construction-flux-and-back-emf-zh/
---

> Module: `md.pmsm` · Permanent-magnet synchronous machines, lesson 1 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/machines-and-drives/md_pm_machine.py`

A permanent-magnet machine is a synchronous machine whose field comes from magnets on the rotor instead of a winding. One number, the flux linkage of the magnets with a phase, sets its back-EMF and its torque constant, and with them how fast it can run on the DC link of its inverter.

## What you will be able to do

- Tell a rotor with surface magnets from one with buried magnets, and say what each means for the two inductances.
- Relate flux linkage, pole pairs and speed to the back-EMF and to the torque constant, and compute the torque of a current on the q axis and what a current on the d axis adds.
- Read the ratings of a machine against the DC-link voltage of its inverter.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-machine.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-machine.svg" alt="A diagram from left to right: a block for the inverter with its DC link, one line for the three phases to a machine drawn as a circle marked PM, and a shaft to a block for the load. Three lines of text give the torque as a constant times the q-axis current, the back-EMF as a constant times the angular speed of the shaft, and the same power on both sides of the air gap" loading="lazy"></picture></figure>

*Figure 1. The permanent-magnet machine of the course drive: 1.5 N m for every ampere on the q axis, and 314 V of back-EMF at 3000 rpm.*

This is the permanent-magnet machine of the course drive (`labs/machines-and-drives/drive_design.py`). All its parameters are representative and assumed; they describe no product. [The synchronous machine](/academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque/) read this machine from its terminals, with a reactance on each axis; this lesson shows where its flux and its two inductances come from.

Currents and voltages are peak values per phase here, unless RMS or line-to-line is named. Speeds are those of the shaft, $$\omega_\mathrm{m}$$ in rad/s; $$\omega$$ (rad/s) is the electrical angular frequency.

## Magnets on the surface, or buried in the iron

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-rotors.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-rotors.svg" alt="Two sketches of a round rotor with eight magnets, alternately north and south, seen along the shaft. On the first the magnets are curved pieces on the surface of the iron, on the second flat pieces buried inside it. On each, a solid arrow through the middle of a north magnet is the d axis and a dashed arrow between two magnets is the q axis" loading="lazy"></picture></figure>

*Figure 2. Two rotors with eight poles: surface magnets, and the buried magnets of the course machine. The d axis is drawn upwards here; wherever it is drawn, the q axis lies a quarter of an electrical period ahead of it.*

The d axis runs through the middle of a north pole, along the flux of the magnets. The q axis lies a quarter of an electrical period ahead of it, which is 22.5° round a rotor with four pole pairs. This is the frame of [The dq frame and the current loop](/academy/power-electronics/dq-frame-and-current-loop/), except that there the d axis lay on the source voltage, here it lies on the rotor flux.

To the field of the stator a magnet is like air. With magnets on the surface that field crosses the same gap on both axes, a magnet or the air between two, so the inductances $$L_d$$ and $$L_q$$ (H) are about equal. With buried magnets a magnet lies across the d axis while the q axis runs through iron, so $$L_d$$ is the smaller one: 6 mH against 10 mH in the course machine.

## The flux linkage of a phase swings as the rotor turns

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-linkage.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-linkage.svg" alt="Two plots over one electrical period, each with three sine curves a third of a period apart: above, the flux linkage of the magnets with the three phases; below, the three back-EMFs, each zero where its flux linkage is largest and largest where its flux linkage passes through zero" loading="lazy"></picture></figure>

*Figure 3. Flux linkage of the magnets with the three phases, and the three back-EMFs at 3000 rpm.*

The magnets link phase a with the flux $$\lambda_\mathrm{a} = \psi\cos\theta$$, where $$\psi$$ = 0.25 Wb is its peak and $$\theta$$ the electrical angle of the d axis from the axis of the phase. One turn of the shaft is $$p$$ electrical periods ([Windings and the rotating field](/academy/machines-and-drives/windings-mmf-and-the-rotating-field/)), so $$\theta$$ grows at $$\omega = p\,\omega_\mathrm{m}$$. Its rate of change is the back-EMF, as for the single coil of [Force, torque and back-EMF](/academy/machines-and-drives/force-torque-and-back-emf/):

$$
e_\mathrm{a} = \frac{d\lambda_\mathrm{a}}{dt} = -\,\omega\,\psi\sin\theta, \qquad \omega = p\,\omega_\mathrm{m}
$$

Its peak is $$E = \omega\,\psi$$: 314 V per phase at 3000 rpm. A back-EMF is quoted in three ways: ask which. The RMS value per phase is the peak over $$\sqrt{2}$$, 222 V, and the line-to-line RMS value is $$\sqrt{3}$$ times that, 385 V.

## Torque: the q axis, and what the d axis adds

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-torque.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-torque.svg" alt="Three groups of three bars for the same current in three directions: the torque of the magnets, the reluctance torque and their sum. All on the q axis there is no reluctance torque; turned towards the negative d axis the reluctance torque is positive and the sum is the largest; turned towards the positive d axis it is negative and the sum is the smallest" loading="lazy"></picture></figure>

*Figure 4. The torque of 20 A in three directions: on the q axis, and turned 15° towards the negative and the positive d axis.*

With the currents $$i_d$$ and $$i_q$$ (A) on the two axes the torque $$T$$ (N m) is

$$
T = 1.5\,p\,\bigl(\psi\,i_q + (L_d - L_q)\,i_d\,i_q\bigr)
$$

The first part is the torque of the magnets: 1.5 N m/A of q-axis current, which is 2.12 N m/A when the current is counted in RMS. The back-EMF constant $$p\,\psi$$ is 1.0 V s/rad. Three phases carry the power $$1.5\,E\,i_q$$, which equals $$T\,\omega_\mathrm{m}$$: so 1.5 times the 1.0 V s/rad is the 1.5 N m/A.

The second part is the reluctance torque: with $$L_d$$ below $$L_q$$ a negative $$i_d$$ adds to the torque. The same 20 A turned 15° towards the negative d axis gives 29.0 N m from the magnets and 2.4 N m more; turned the other way it gives 26.6 N m. With surface magnets this part is almost nothing.

## The ratings against the DC link

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;md12-speed&quot;,&quot;id&quot;:&quot;speed&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Speed&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;md12-speed.f01&quot;,&quot;value&quot;:&quot;500 rpm&quot;,&quot;alt&quot;:&quot;At 500 rpm, which is 33 Hz, the back-EMF is 52 V peak per phase, 11.3 % of the 461.9 V the inverter can give, and 64 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;52 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;11.3 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;64 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f02&quot;,&quot;value&quot;:&quot;1000 rpm&quot;,&quot;alt&quot;:&quot;At 1000 rpm, which is 67 Hz, the back-EMF is 105 V peak per phase, 22.7 % of the 461.9 V the inverter can give, and 128 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;105 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;22.7 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;128 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f03&quot;,&quot;value&quot;:&quot;1500 rpm&quot;,&quot;alt&quot;:&quot;At 1500 rpm, which is 100 Hz, the back-EMF is 157 V peak per phase, 34.0 % of the 461.9 V the inverter can give, and 192 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;157 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;34.0 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;192 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f04&quot;,&quot;value&quot;:&quot;2000 rpm&quot;,&quot;alt&quot;:&quot;At 2000 rpm, which is 133 Hz, the back-EMF is 209 V peak per phase, 45.3 % of the 461.9 V the inverter can give, and 257 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;209 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;45.3 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;257 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f05&quot;,&quot;value&quot;:&quot;2500 rpm&quot;,&quot;alt&quot;:&quot;At 2500 rpm, which is 167 Hz, the back-EMF is 262 V peak per phase, 56.7 % of the 461.9 V the inverter can give, and 321 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;262 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;56.7 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;321 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed&quot;,&quot;value&quot;:&quot;3000 rpm&quot;,&quot;alt&quot;:&quot;At 3000 rpm, which is 200 Hz, the back-EMF is 314 V peak per phase, 68.0 % of the 461.9 V the inverter can give, and 385 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;314 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;68.0 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;385 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f07&quot;,&quot;value&quot;:&quot;3500 rpm&quot;,&quot;alt&quot;:&quot;At 3500 rpm, which is 233 Hz, the back-EMF is 367 V peak per phase, 79.4 % of the 461.9 V the inverter can give, and 449 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;367 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;79.4 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;449 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f08&quot;,&quot;value&quot;:&quot;4000 rpm&quot;,&quot;alt&quot;:&quot;At 4000 rpm, which is 267 Hz, the back-EMF is 419 V peak per phase, 90.7 % of the 461.9 V the inverter can give, and 513 V RMS line to line. It is below the limit: the inverter can push current into the machine.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;419 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;90.7 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;513 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f09&quot;,&quot;value&quot;:&quot;4500 rpm&quot;,&quot;alt&quot;:&quot;At 4500 rpm, which is 300 Hz, the back-EMF is 471 V peak per phase, 102.0 % of the 461.9 V the inverter can give, and 577 V RMS line to line. It is above the limit: the inverter cannot push current in unless a current weakens the flux.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;471 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;102.0 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;577 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f10&quot;,&quot;value&quot;:&quot;5000 rpm&quot;,&quot;alt&quot;:&quot;At 5000 rpm, which is 333 Hz, the back-EMF is 524 V peak per phase, 113.4 % of the 461.9 V the inverter can give, and 641 V RMS line to line. It is above the limit: the inverter cannot push current in unless a current weakens the flux.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;524 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;113.4 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;641 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f11&quot;,&quot;value&quot;:&quot;5500 rpm&quot;,&quot;alt&quot;:&quot;At 5500 rpm, which is 367 Hz, the back-EMF is 576 V peak per phase, 124.7 % of the 461.9 V the inverter can give, and 705 V RMS line to line. It is above the limit: the inverter cannot push current in unless a current weakens the flux.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;576 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;124.7 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;705 V&quot;]]},{&quot;frame&quot;:&quot;md12-speed.f12&quot;,&quot;value&quot;:&quot;6000 rpm&quot;,&quot;alt&quot;:&quot;At 6000 rpm, which is 400 Hz, the back-EMF is 628 V peak per phase, 136.0 % of the 461.9 V the inverter can give, and 770 V RMS line to line. It is above the limit: the inverter cannot push current in unless a current weakens the flux.&quot;,&quot;readouts&quot;:[[&quot;Back-EMF, peak per phase&quot;,&quot;628 V&quot;],[&quot;Share of the inverter&#x27;s limit&quot;,&quot;136.0 %&quot;],[&quot;Back-EMF, RMS line to line&quot;,&quot;770 V&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-speed.narrow.svg"><img src="/assets/academy/machines-and-drives/dc-and-ac-machines/md12-speed.svg" alt="Lines of text with the speed and the back-EMF, a plot of the back-EMF of one phase over a few milliseconds between two dashed lines for the limit of the inverter, and a plot of the peak of the back-EMF as a straight line against the speed, which crosses a dashed level line for the limit; the region beyond the crossing is shaded" loading="lazy"></picture></figure>

*Figure 5. The back-EMF of the course machine against the speed, beside the 461.9 V the inverter can give. On the AIPE website the speed can be changed.*

From its DC link of 800 V the inverter can give a phase voltage of at most $$V_\mathrm{dc}/\sqrt{3}$$ = 461.9 V in its linear range ([More from the same DC bus](/academy/power-electronics/third-harmonic-injection-and-svm/)). At the rated 3000 rpm the back-EMF is 68.0 % of that. With the rated current the machine needs 410.2 V, the back-EMF together with the drops across its resistance and its inductances: 88.8 % of the limit.

The back-EMF alone reaches the limit at 4411 rpm. Above that speed the inverter cannot push current into the machine unless a current on the d axis weakens the flux. And if the inverter stops switching above that speed, the line-to-line peak of the back-EMF is above the DC-link voltage, so the machine feeds the DC link through the diodes.

## Worked example

The permanent-magnet machine of the course drive; every value is assumed.

1. Torque constant: $$1.5\,p\,\psi$$ with 0.25 Wb and four pole pairs is 1.5 N m/A.
2. The rated torque of 30 N m takes 20 A on the q axis, which is 14.1 A RMS.
3. Back-EMF at 3000 rpm: $$E = \omega\,\psi$$ = 314 V per phase.
4. Power across the air gap: $$1.5\,E\,i_q$$ = 9.42 kW, and $$T\,\omega_\mathrm{m}$$ gives the same.
5. Against the inverter: the limit is 461.9 V, the rated point needs 410.2 V, and the back-EMF alone reaches the limit at 4411 rpm.
6. The same current turned 15° towards the negative d axis: 2.4 N m of reluctance torque, 31.4 N m in all.

A calculation on a model with constant flux linkage and inductances, not a measurement.

## Try it

```sh
python labs/machines-and-drives/md_pm_machine.py
python labs/machines-and-drives/md_pm_machine.py --speed 6000
python labs/machines-and-drives/md_pm_machine.py --angle 30
```

The script needs only Python. The values of this lesson are in `back_emf`, `constants`, `d_axis`, `limits` and `against_speed`.

Predict first: at 6000 rpm and the same current on the q axis, what happens to the torque, and what to the back-EMF against the limit of the inverter?

## Check yourself

1. A machine with three pole pairs has magnets that link each phase with 0.1 Wb at the peak. What is its torque constant, and what torque do 10 A peak on the q axis give?
2. The machine of question 1 turns at 2000 rpm. What are the electrical frequency, the peak of the back-EMF per phase and its line-to-line RMS value?
3. Its inverter has a DC link of 300 V. What is the largest phase voltage in the linear range, and at what speed does the back-EMF alone reach it?
4. The machine has buried magnets, with 2 mH on the d axis and 5 mH on the q axis. What is the torque with −4 A on the d axis and 8 A on the q axis, and what would it be with surface magnets and equal inductances?
5. At 8000 rpm the inverter of question 3 stops switching. What is the line-to-line peak of the back-EMF, and what follows?

<details markdown="1"><summary>Answers</summary>

1. $$1.5\,p\,\psi$$ = 1.5 × 3 × 0.1 Wb = 0.45 N m/A, so 10 A give 4.5 N m.
2. The shaft turns at 209.4 rad/s, so $$\omega$$ = 3 × 209.4 rad/s = 628.3 rad/s, which is 100 Hz. The peak is $$\omega\,\psi$$ = 62.8 V per phase, and the line-to-line RMS value is 62.8 V × √3 / √2 = 77.0 V.
3. 300 V / √3 = 173.2 V. The back-EMF reaches it at $$\omega$$ = 173.2 V / 0.1 Wb = 1732 rad/s, which is 577.4 rad/s at the shaft: 5513 rpm.
4. The magnets give 0.45 N m/A × 8 A = 3.60 N m. The reluctance torque is 1.5 × 3 × (0.002 H − 0.005 H) × (−4 A) × 8 A = 0.43 N m, so the torque is 4.03 N m. With equal inductances the second part is zero and the torque is 3.60 N m.
5. $$\omega$$ = 3 × 837.8 rad/s = 2513 rad/s, so the peak per phase is 251.3 V and the line-to-line peak is √3 times that, 435.3 V. That is above the DC link of 300 V: the diodes of the inverter conduct, and the machine feeds the DC link as a generator.

</details>

## Where AIPE uses this

The flux linkage, the pole pairs and the two inductances of this lesson are the parameters of the permanent-magnet machine in the course drive, and the voltage limit is that of the inverter lessons. No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. E. Fitzgerald, C. Kingsley and S. D. Umans, *Electric Machinery*, 6th edition, McGraw-Hill, 2003: the chapters on synchronous machines and on permanent-magnet machines.
- R. Krishnan, *Permanent Magnet Synchronous and Brushless DC Motor Drives*, CRC Press, 2010: the chapters on the construction and the model of the permanent-magnet synchronous machine.
- MIT 6.685 — Electric Machines (Fall 2013), https://ocw.mit.edu/courses/6-685-electric-machines-fall-2013/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

This lesson builds on [The synchronous machine: a rotor locked to the field](/academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque/), [More from the same DC bus: third-harmonic injection and space-vector modulation](/academy/power-electronics/third-harmonic-injection-and-svm/) and [The dq frame and the current loop](/academy/power-electronics/dq-frame-and-current-loop/). Previous: [The synchronous machine: a rotor locked to the field](/academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque/). Next: [dq models of AC machines: the machine as two DC circuits](/academy/machines-and-drives/space-vectors-and-machine-dq-equations/).
