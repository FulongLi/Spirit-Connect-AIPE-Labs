---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/machines-and-drives/drives-and-control/volts-per-hertz-control.md
concept: volts-per-hertz-control
covers: []
domain: machines-and-drives
en_url: /academy/machines-and-drives/volts-per-hertz-control/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/machines-and-drives/md_volts_per_hertz.py
labs:
- labs/machines-and-drives/md_volts_per_hertz.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: md.scalar-control
next_links:
- title: 'The synchronous machine: a rotor locked to the field'
  url: /academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque/
permalink: /academy/machines-and-drives/volts-per-hertz-control/
prerequisite_links:
- title: The torque-speed curve, starting and the two tests
  url: /academy/machines-and-drives/induction-machine-torque-speed-and-starting/
- title: 'The mechanical side: load, inertia and four quadrants'
  url: /academy/machines-and-drives/mechanical-load-and-four-quadrant-operation/
- title: 'More from the same DC bus: third-harmonic injection and space-vector modulation'
  url: /academy/power-electronics/third-harmonic-injection-and-svm/
render_with_liquid: false
source_path: curriculum/machines-and-drives/drives-and-control/volts-per-hertz-control.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: efa9d96f69d7ab3dad924674e9e0a03c91b75b32a8fa561767388bb1311d8d3d
title: 'Volts-per-hertz control: changing the speed and keeping the flux'
track: drives-and-control
translation_status: original
translations:
  en: /academy/machines-and-drives/volts-per-hertz-control/
  zh: /academy/machines-and-drives/volts-per-hertz-control-zh/
zh_url: /academy/machines-and-drives/volts-per-hertz-control-zh/
---

> Module: `md.scalar-control` · Scalar control of induction machines, lesson 1 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/machines-and-drives/md_volts_per_hertz.py`

An induction machine runs just below its synchronous speed, and the frequency sets that speed. This lesson finds the voltage that must go with each frequency, and what a drive that measures nothing can and cannot do.

## What you will be able to do

- Explain why a constant ratio of voltage to frequency keeps the flux, and draw the family of torque-speed curves it gives.
- Compute the voltage boost that the stator resistance asks for at low frequency.
- Describe the region of constant torque and the region above rated frequency, where the voltage stays and the flux falls, and state what open-loop control cannot do: hold the speed under load, answer fast.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-family.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-family.svg" alt="Six torque-speed curves of similar shape side by side along the speed axis, one for each frequency; a load curve that rises with the square of the speed crosses each of them on its steep part, and a dot marks each crossing" loading="lazy"></picture></figure>

*Figure 1. Torque-speed curves of the induction machine of the course drive at six frequencies, with its fan load.*

The induction machine of the course drive: 7.5 kW, 400 V, 50 Hz, four poles. All its parameters are representative and assumed; they describe no product. Voltages are line-to-line RMS, currents are RMS and torques are air-gap torques.

[The torque-speed curve, starting and the two tests](/academy/machines-and-drives/induction-machine-torque-speed-and-starting/) gave the curve at 50 Hz. An inverter chooses the frequency $$f$$, and the curve moves with the synchronous speed.

The load is the fan of the design: the machine's own friction and windage, a small constant torque, plus a fan torque with the square of the speed, together 80 % of the rated torque at rated speed. The drive settles where the two curves cross ([The mechanical side: load, inertia and four quadrants](/academy/machines-and-drives/mechanical-load-and-four-quadrant-operation/)).

## The flux is the voltage per hertz

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-law.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-law.svg" alt="Two plots over the frequency: above, the voltage rises in a straight line and then stays level; below, the flux stays level as long as the voltage rises and falls where the voltage stays" loading="lazy"></picture></figure>

*Figure 2. Voltage against frequency without boost, and the flux it gives on the fan load.*

The flux $$\Phi$$ of the air gap induces the voltage $$E$$ across the magnetising branch of the circuit ([The induction machine: slip and the equivalent circuit](/academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit/)), and $$E$$ is nearly the phase voltage, the terminal voltage $$V$$ over $$\sqrt{3}$$:

$$
E \propto f\,\Phi
$$

$$
\Rightarrow\quad \Phi \propto \frac{E}{f}
$$

$$
E \approx \frac{V}{\sqrt{3}}
$$

Too much flux saturates the iron; too little gives away torque. So the control holds $$V/f$$ at its rated value, 400 V / 50 Hz = 8 V/Hz.

Above 50 Hz the voltage stays at the 400 V the machine is rated for, although the inverter of the course could give 566 V ([More from the same DC bus: third-harmonic injection and space-vector modulation](/academy/power-electronics/third-harmonic-injection-and-svm/)). The flux then falls as $$1/f$$.

## One curve for each frequency

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;md10-frequency&quot;,&quot;id&quot;:&quot;frequency&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Frequency&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;md10-frequency.f01&quot;,&quot;value&quot;:&quot;5 Hz&quot;,&quot;alt&quot;:&quot;At 5 Hz and 51.5 V the curve ends at 150 rpm; the fan runs at 149.6 rpm with 8.31 A and 131.5 % of the rated flux. Breakdown torque: 65 N m, 39 N m without the boost. A real machine saturates at this flux.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;149.6 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;65 N m&quot;],[&quot;Current&quot;,&quot;8.31 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f02&quot;,&quot;value&quot;:&quot;10 Hz&quot;,&quot;alt&quot;:&quot;At 10 Hz and 90.0 V the curve ends at 300 rpm; the fan runs at 298.6 rpm with 7.34 A and 115.9 % of the rated flux. Breakdown torque: 90 N m, 71 N m without the boost. A real machine saturates at this flux.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;298.6 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;90 N m&quot;],[&quot;Current&quot;,&quot;7.34 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f03&quot;,&quot;value&quot;:&quot;15 Hz&quot;,&quot;alt&quot;:&quot;At 15 Hz and 128.7 V the curve ends at 450 rpm; the fan runs at 447.1 rpm with 7.06 A and 110.4 % of the rated flux. Breakdown torque: 108 N m, 94 N m without the boost. A real machine saturates at this flux.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;447.1 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;108 N m&quot;],[&quot;Current&quot;,&quot;7.06 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f04&quot;,&quot;value&quot;:&quot;20 Hz&quot;,&quot;alt&quot;:&quot;At 20 Hz and 167.4 V the curve ends at 600 rpm; the fan runs at 594.8 rpm with 7.02 A and 107.5 % of the rated flux. Breakdown torque: 121 N m, 110 N m without the boost.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;594.8 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;121 N m&quot;],[&quot;Current&quot;,&quot;7.02 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency&quot;,&quot;value&quot;:&quot;25 Hz&quot;,&quot;alt&quot;:&quot;At 25 Hz and 206.2 V the curve ends at 750 rpm; the fan runs at 741.9 rpm with 7.19 A and 105.7 % of the rated flux. Breakdown torque: 130 N m, 123 N m without the boost.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;741.9 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;130 N m&quot;],[&quot;Current&quot;,&quot;7.19 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f06&quot;,&quot;value&quot;:&quot;30 Hz&quot;,&quot;alt&quot;:&quot;At 30 Hz and 244.9 V the curve ends at 900 rpm; the fan runs at 888.2 rpm with 7.61 A and 104.4 % of the rated flux. Breakdown torque: 137 N m, 132 N m without the boost.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;888.2 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;137 N m&quot;],[&quot;Current&quot;,&quot;7.61 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f07&quot;,&quot;value&quot;:&quot;35 Hz&quot;,&quot;alt&quot;:&quot;At 35 Hz and 283.7 V the curve ends at 1050 rpm; the fan runs at 1033.8 rpm with 8.29 A and 103.3 % of the rated flux. Breakdown torque: 143 N m, 139 N m without the boost.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;1033.8 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;143 N m&quot;],[&quot;Current&quot;,&quot;8.29 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f08&quot;,&quot;value&quot;:&quot;40 Hz&quot;,&quot;alt&quot;:&quot;At 40 Hz and 322.5 V the curve ends at 1200 rpm; the fan runs at 1178.7 rpm with 9.27 A and 102.4 % of the rated flux. Breakdown torque: 147 N m, 144 N m without the boost.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;1178.7 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;147 N m&quot;],[&quot;Current&quot;,&quot;9.27 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f09&quot;,&quot;value&quot;:&quot;45 Hz&quot;,&quot;alt&quot;:&quot;At 45 Hz and 361.2 V the curve ends at 1350 rpm; the fan runs at 1322.8 rpm with 10.55 A and 101.6 % of the rated flux. Breakdown torque: 150 N m, 149 N m without the boost.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;1322.8 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;150 N m&quot;],[&quot;Current&quot;,&quot;10.55 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f10&quot;,&quot;value&quot;:&quot;50 Hz&quot;,&quot;alt&quot;:&quot;At 50 Hz and 400.0 V the curve ends at 1500 rpm; the fan runs at 1466.2 rpm with 12.13 A and 100.9 % of the rated flux. Breakdown torque: 153 N m, 153 N m without the boost.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;1466.2 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;153 N m&quot;],[&quot;Current&quot;,&quot;12.13 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f11&quot;,&quot;value&quot;:&quot;55 Hz&quot;,&quot;alt&quot;:&quot;At 55 Hz and 400.0 V the curve ends at 1650 rpm; the fan runs at 1599.8 rpm with 14.77 A and 90.5 % of the rated flux. Breakdown torque: 129 N m, 129 N m without the boost. The current is above the rated 14.29 A.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;1599.8 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;129 N m&quot;],[&quot;Current&quot;,&quot;14.77 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f12&quot;,&quot;value&quot;:&quot;60 Hz&quot;,&quot;alt&quot;:&quot;At 60 Hz and 400.0 V the curve ends at 1800 rpm; the fan runs at 1727.1 rpm with 18.37 A and 81.3 % of the rated flux. Breakdown torque: 110 N m, 110 N m without the boost. The current is above the rated 14.29 A.&quot;,&quot;readouts&quot;:[[&quot;Speed on the fan&quot;,&quot;1727.1 rpm&quot;],[&quot;Breakdown torque&quot;,&quot;110 N m&quot;],[&quot;Current&quot;,&quot;18.37 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-frequency.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-frequency.svg" alt="Lines of text with the frequency, the voltage, the speed, the breakdown torque, the current and the flux, above a torque-speed curve that ends at half the width of the speed axis; a dashed curve a little below it, and a load curve that crosses it near its foot at a dot" loading="lazy"></picture></figure>

*Figure 3. The curve and the operating point on the fan load at one frequency, here 25 Hz. On the AIPE website the frequency can be changed.*

With the flux held, the steep part of the curve keeps its slope and slides along the speed axis; only the peak is lower at low frequency. The fan settles on the steep part: at 25 Hz it runs at 741.9 rpm, a little below the synchronous 750 rpm.

## Low frequency: the stator resistance takes its share

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-boost.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-boost.svg" alt="Two plots over the frequency: above, a line that falls from a few volts at standstill to zero at rated frequency; below, three flux curves, one level, one that sags towards low frequency and one that rises towards low frequency" loading="lazy"></picture></figure>

*Figure 4. The voltage the boost adds, and the flux with and without it.*

$$E$$ is the terminal voltage less the drops over $$R_s$$ and $$X_{ls}$$. The drop over the reactance shrinks with the frequency, as $$E$$ does; the drop over $$R_s$$ does not. So under load the flux sags at low frequency, and the breakdown torque with it.

The boost adds the missing voltage. For the rated flux at rated torque, scale the part of the rated phase voltage that follows the frequency and keep the rest, with phasors of the rated point (subscript N; $$I_N$$ is the current in the stator winding):

$$
V_\varphi(f)
$$

$$
{} = \left\lvert \frac{f}{f_N}\left(V_{\varphi N} - R_s I_N\right) + R_s I_N \right\rvert
$$

A good estimate of the added phase voltage is $$R_s I_N \cos\varphi\,(1 - f/f_N)$$. At 25 Hz the formula gives 206.2 V line-to-line in place of 200 V.

The boost fits one load only: on the fan it gives 105.7 % of the rated flux at 25 Hz and 131.5 % at 5 Hz, where a real machine saturates. A fan needs little or no boost. Figures 1 and 3 use this boost.

This boost vanishes at 50 Hz. Most drives offer another setting, a fixed boost of a few volts at every frequency, which the lab prints for comparison (`fixed_boost`).

## Above rated frequency: constant power

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-regions.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-regions.svg" alt="Two curves over the frequency: one is level up to the rated frequency and falls gently beyond it; the other rises to a peak at the rated frequency and falls faster beyond it; the region beyond is shaded" loading="lazy"></picture></figure>

*Figure 5. Torque at the rated current and breakdown torque, from 5 Hz to 100 Hz.*

Up to 50 Hz the flux is held and the rated current gives the rated torque: the region of constant torque.

Above, the torque at the rated current falls about as $$1/f$$, so the shaft power stays near 7.5 kW. The breakdown torque falls about as $$1/f^2$$, to 110 N m at 60 Hz.

From 54.2 Hz on the fan needs more than the rated current.

## What open-loop control cannot do

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-slip.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-slip.svg" alt="Two curves over the frequency: one is level up to the rated frequency and rises beyond it, the other starts near zero and rises ever more steeply until it crosses the first" loading="lazy"></picture></figure>

*Figure 6. How far the speed lies below the command, at rated torque and on the fan load.*

Nothing measures the speed. It lies below the commanded synchronous speed by the slip, which the load sets: 42.6 rpm at rated torque with the boost, at every frequency up to 50 Hz.

At 25 Hz that is 5.7 % of the command. If the load there rises from the fan to rated torque, the speed falls by 34 rpm.

The lab computes steady states only. A real machine answers a frequency step slowly and with oscillation, because nothing controls its flux and torque directly; so such a drive ramps the frequency.

## Worked example

The induction machine of the course drive at 25 Hz; every value is assumed.

1. Plain law: 8 V/Hz × 25 Hz = 200 V. The synchronous speed is 750 rpm.
2. Breakdown torque at 200 V: 123 N m, against 153 N m at 400 V and 50 Hz.
3. Boost for rated torque: the formula gives 206.2 V, which is 6.2 V more.
4. Breakdown torque at 206.2 V: 130 N m. At breakdown the current is far larger, and so is the drop.
5. On the fan load with the boost: 741.9 rpm, 10.7 N m and 7.19 A.

A calculation on a linear circuit with assumed parameters, not a measurement: a real machine saturates, and its stator resistance changes with temperature.

## Try it

```sh
python labs/machines-and-drives/md_volts_per_hertz.py
python labs/machines-and-drives/md_volts_per_hertz.py --frequency 10
python labs/machines-and-drives/md_volts_per_hertz.py --load-share 0.4
```

The script needs only Python. The values of this lesson are in `at_frequency`, `against_frequency`, `above_rated` and `open_loop`.

Predict first: at 10 Hz, is the breakdown torque with the boost more or less than at 25 Hz, and does the boost add more or fewer volts?

## Check yourself

1. A four-pole machine rated 400 V and 50 Hz is run at 30 Hz. Which voltage does the plain law give, and what is the synchronous speed?
2. The same machine runs at 75 Hz with the voltage held at 400 V. What is its flux relative to the rated flux, and roughly its breakdown torque if that is 150 N m at 50 Hz?
3. A machine carries 12 A in its stator winding at a power factor of 0.8 at its rated point, 50 Hz, and $$R_s$$ is 0.5 Ω. Estimate the boost at 10 Hz, per phase and line-to-line.
4. At rated torque a drive runs 40 rpm below the command at every frequency. Which share of the command is that at 1500 rpm and at 150 rpm?
5. A boost is set for rated torque. Why does it harm a machine that idles at 5 Hz?

<details markdown="1"><summary>Answers</summary>

1. 400 V / 50 Hz = 8 V/Hz, so 8 V/Hz × 30 Hz = 240 V. The synchronous speed is 60 × 30 / 2 = 900 rpm.
2. The flux follows $$V/f$$: 50 / 75 = 66.7 % of the rated flux. The breakdown torque falls about with the square: 150 N m × 0.444 = 66.7 N m.
3. The drop in phase with the voltage is 0.5 Ω × 12 A × 0.8 = 4.8 V. At 10 Hz the factor is 1 − 10 / 50 = 0.8: 3.84 V per phase, or 6.65 V line-to-line.
4. 40 / 1500 = 2.7 % and 40 / 150 = 26.7 %.
5. The boost stands for the drop of the load current over $$R_s$$. At no load that drop is missing, so nearly the whole terminal voltage reaches the magnetising branch: the flux is above the rated flux, the iron saturates and the current rises.

</details>

## Where AIPE uses this

Volts-per-hertz control asks nothing of the inverter but an amplitude and a frequency for its modulator. It suits fans and pumps, whose torque is small at low speed and whose speed need not be exact. No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. E. Fitzgerald, C. Kingsley and S. D. Umans, *Electric Machinery*, 6th edition, McGraw-Hill, 2003: the chapter on speed and torque control.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on induction motor drives.

This lesson builds on [The torque-speed curve, starting and the two tests](/academy/machines-and-drives/induction-machine-torque-speed-and-starting/), [The mechanical side: load, inertia and four quadrants](/academy/machines-and-drives/mechanical-load-and-four-quadrant-operation/) and [More from the same DC bus: third-harmonic injection and space-vector modulation](/academy/power-electronics/third-harmonic-injection-and-svm/). Previous: [The torque-speed curve, starting and the two tests](/academy/machines-and-drives/induction-machine-torque-speed-and-starting/). Next: [The synchronous machine: a rotor locked to the field](/academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque/).
