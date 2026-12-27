---
academic_references:
- mit-6-685-2013
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/machines-and-drives/machine-fundamentals/losses-efficiency-and-ratings-of-machines.md
concept: losses-efficiency-and-ratings-of-machines
covers: []
domain: machines-and-drives
en_url: /academy/machines-and-drives/losses-efficiency-and-ratings-of-machines/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/machines-and-drives/md_losses_ratings.py
labs:
- labs/machines-and-drives/md_losses_ratings.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: md.electromechanics
next_links:
- title: 'The power transformer: tests, losses and regulation'
  url: /academy/machines-and-drives/transformer-tests-losses-and-regulation/
permalink: /academy/machines-and-drives/losses-efficiency-and-ratings-of-machines/
prerequisite_links:
- title: 'Force, torque and back-EMF: one coil in a field'
  url: /academy/machines-and-drives/force-torque-and-back-emf/
- title: Thermal networks and heat-sink selection
  url: /academy/power-electronics/thermal-networks-and-heatsink-selection/
render_with_liquid: false
source_path: curriculum/machines-and-drives/machine-fundamentals/losses-efficiency-and-ratings-of-machines.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: 69daf30e82ee0499368449ff901c25d9d80cf81c98e587255166062ce2e3e74f
title: 'Losses, efficiency and ratings: what a nameplate promises'
track: machine-fundamentals
translation_status: original
translations:
  en: /academy/machines-and-drives/losses-efficiency-and-ratings-of-machines/
  zh: /academy/machines-and-drives/losses-efficiency-and-ratings-of-machines-zh/
zh_url: /academy/machines-and-drives/losses-efficiency-and-ratings-of-machines-zh/
---

> Module: `md.electromechanics` · Electromechanical energy conversion, lesson 2 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/machines-and-drives/md_losses_ratings.py`

A machine turns electrical power into mechanical power, and part of it into heat. This lesson separates that heat into its sources and shows that the rated values on a nameplate are promises about heat, insulation, flux and strength.

## What you will be able to do

- Separate the copper, iron and mechanical losses of a machine, say how each grows with load and speed, and compute the efficiency at a load.
- Say what each rating limits: temperature, insulation, saturation or mechanical strength.
- Compute from a thermal time constant how long an overload may last.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/machine-fundamentals/md02-flow.narrow.svg"><img src="/assets/academy/machines-and-drives/machine-fundamentals/md02-flow.svg" alt="A band of power that narrows from the terminals to the shaft. Four thin strips leave it in turn: the power of the field, the copper loss of the armature, then, after the air gap, the iron loss and the friction. Most of the power arrives at the shaft" loading="lazy"></picture></figure>

*Figure 1. The DC machine of the course drive at its rated point, from the terminals to the shaft.*

The machine is the DC machine of the course drive (`labs/machines-and-drives/drive_design.py`). All its parameters are representative and assumed; they describe no product. [Force, torque and back-EMF](/academy/machines-and-drives/force-torque-and-back-emf/) followed the power that crosses the air gap; this lesson adds what is lost on either side of it.

## Copper loss follows the current

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/machine-fundamentals/md02-current.narrow.svg"><img src="/assets/academy/machines-and-drives/machine-fundamentals/md02-current.svg" alt="Four layers stacked over the armature current. The field, the friction and the iron loss are bands of constant height; on top of them the copper loss of the armature grows as a parabola" loading="lazy"></picture></figure>

*Figure 2. The losses against the armature current, at the rated speed.*

A winding of resistance $$R$$ (Ω) that carries the current $$i$$ (A) turns the power $$R\,i^2$$ into heat: the copper loss. It is the only loss of this machine that follows the load, and it follows the square of the current. Half the current leaves a quarter of the loss.

The field winding has a copper loss too, but it is fed separately with a constant power, loaded or not. Without any armature current the machine still loses 507 W at the rated speed.

## Iron loss and friction follow the speed

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/machine-fundamentals/md02-speed.narrow.svg"><img src="/assets/academy/machines-and-drives/machine-fundamentals/md02-speed.svg" alt="Four layers stacked over the speed. The field and the copper loss of the armature are bands of constant height; above them the friction grows in proportion to the speed and the iron loss with its square" loading="lazy"></picture></figure>

*Figure 3. The losses against the speed, at the rated current.*

The iron of the rotor turns through the field, so its magnetisation reverses again and again. Hysteresis and eddy currents heat it: the iron loss, which here grows with the square of the speed. Bearings and brushes brake the rotor with a friction torque $$T_\mathrm{f}$$ (N m), here constant, so this mechanical (friction) loss takes the power $$T_\mathrm{f}\,\omega$$, in proportion to the angular speed $$\omega$$ (rad/s).

At standstill both are gone, but the copper and the field still take 584 W, and the shaft delivers nothing.

## Efficiency: what arrives over what is paid

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/machine-fundamentals/md02-efficiency.narrow.svg"><img src="/assets/academy/machines-and-drives/machine-fundamentals/md02-efficiency.svg" alt="Two curves of efficiency over the armature current. Each starts where the machine first delivers power to the shaft, rises steeply and flattens towards the rated current; at all but the smallest currents the curve at half the rated speed lies below the curve at the rated speed" loading="lazy"></picture></figure>

*Figure 4. The efficiency against the armature current, at two speeds.*

The efficiency $$\eta$$ is the power at the shaft, $$P_\mathrm{out}$$, over the electrical power that is paid for, $$P_\mathrm{in}$$ (both in W), the field included:

$$
\eta = \frac{P_\mathrm{out}}{P_\mathrm{in}} = \frac{P_\mathrm{in} - P_\mathrm{loss}}{P_\mathrm{in}}
$$

At the rated speed it is 86.5 % at the rated current, 81.8 % at half of it and 69.3 % at a quarter. A light load is expensive, because the losses that do not follow the current are paid in full. At the rated current a low speed is expensive too: at half the rated speed the efficiency is 80.5 %, because the copper loss stays while the output halves.

## Four ratings, four limits

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/machine-fundamentals/md02-ratings.narrow.svg"><img src="/assets/academy/machines-and-drives/machine-fundamentals/md02-ratings.svg" alt="A plane of armature current against speed with a shaded region. Its upper edge is the rated current, its right edge is where the rated voltage is used up, and their corner is the rated point. A band above the upper edge is marked as overload for a limited time" loading="lazy"></picture></figure>

*Figure 5. Where the machine may work without end, in the plane of current and speed.*

Every loss ends as heat, and a nameplate states the values at which the machine may run without end. The rated current guards the temperature of the winding: an insulation that runs too warm ages quickly, and standards sort insulation into classes by the temperature it may reach. The rated voltage guards the insulation itself, between the turns and against the frame.

The rated field is the flux the iron carries before it saturates; beyond it, more field current adds little flux. The rated speed is no mechanical limit: it is the speed reached at rated voltage and rated current. The largest speed the rotor, bearings and commutator may turn at is a separate limit, since forces grow with the square of speed; this design states none.

Current and voltage fence in the region of Figure 5: at 16 A the back-EMF and the drop across the resistance use up the 400 V at 1496 rpm. The rated power is what the shaft delivers at that corner.

## An overload is a question of time

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;md02-overload&quot;,&quot;id&quot;:&quot;overload-current&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Overload current&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;md02-overload.f01&quot;,&quot;value&quot;:&quot;1.1 × rated&quot;,&quot;alt&quot;:&quot;At 1.1 times the rated current, 17.6 A, the armature copper loss is 465 W. The winding would settle at 121 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 20.0 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;465 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;121 %&quot;],[&quot;Time the overload may last&quot;,&quot;20.0 min&quot;]]},{&quot;frame&quot;:&quot;md02-overload.f02&quot;,&quot;value&quot;:&quot;1.3 × rated&quot;,&quot;alt&quot;:&quot;At 1.3 times the rated current, 20.8 A, the armature copper loss is 649 W. The winding would settle at 169 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 8.4 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;649 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;169 %&quot;],[&quot;Time the overload may last&quot;,&quot;8.4 min&quot;]]},{&quot;frame&quot;:&quot;md02-overload&quot;,&quot;value&quot;:&quot;1.5 × rated&quot;,&quot;alt&quot;:&quot;At 1.5 times the rated current, 24.0 A, the armature copper loss is 864 W. The winding would settle at 225 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 5.1 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;864 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;225 %&quot;],[&quot;Time the overload may last&quot;,&quot;5.1 min&quot;]]},{&quot;frame&quot;:&quot;md02-overload.f04&quot;,&quot;value&quot;:&quot;1.7 × rated&quot;,&quot;alt&quot;:&quot;At 1.7 times the rated current, 27.2 A, the armature copper loss is 1110 W. The winding would settle at 289 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 3.5 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;1110 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;289 %&quot;],[&quot;Time the overload may last&quot;,&quot;3.5 min&quot;]]},{&quot;frame&quot;:&quot;md02-overload.f05&quot;,&quot;value&quot;:&quot;1.9 × rated&quot;,&quot;alt&quot;:&quot;At 1.9 times the rated current, 30.4 A, the armature copper loss is 1386 W. The winding would settle at 361 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 2.6 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;1386 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;361 %&quot;],[&quot;Time the overload may last&quot;,&quot;2.6 min&quot;]]},{&quot;frame&quot;:&quot;md02-overload.f06&quot;,&quot;value&quot;:&quot;2.1 × rated&quot;,&quot;alt&quot;:&quot;At 2.1 times the rated current, 33.6 A, the armature copper loss is 1693 W. The winding would settle at 441 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 2.0 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;1693 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;441 %&quot;],[&quot;Time the overload may last&quot;,&quot;2.0 min&quot;]]},{&quot;frame&quot;:&quot;md02-overload.f07&quot;,&quot;value&quot;:&quot;2.3 × rated&quot;,&quot;alt&quot;:&quot;At 2.3 times the rated current, 36.8 A, the armature copper loss is 2031 W. The winding would settle at 529 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 1.6 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;2031 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;529 %&quot;],[&quot;Time the overload may last&quot;,&quot;1.6 min&quot;]]},{&quot;frame&quot;:&quot;md02-overload.f08&quot;,&quot;value&quot;:&quot;2.5 × rated&quot;,&quot;alt&quot;:&quot;At 2.5 times the rated current, 40.0 A, the armature copper loss is 2400 W. The winding would settle at 625 % of the rise the rating allows; starting from 64 %, it reaches 100 % after 1.3 min.&quot;,&quot;readouts&quot;:[[&quot;Copper loss in the armature&quot;,&quot;2400 W&quot;],[&quot;Rise the winding would settle at&quot;,&quot;625 %&quot;],[&quot;Time the overload may last&quot;,&quot;1.3 min&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/machine-fundamentals/md02-overload.narrow.svg"><img src="/assets/academy/machines-and-drives/machine-fundamentals/md02-overload.svg" alt="Four lines of text with the overload current, the copper loss, the rise the winding would settle at and the time the overload may last. Below, a plot of the temperature rise of the winding against time: it climbs from its starting value along an exponential curve and a dot marks where it crosses the dashed line of the allowed rise" loading="lazy"></picture></figure>

*Figure 6. The temperature rise of the winding, in per cent of the allowed rise (the design states no temperature), during an overload of 1.5 times the rated current. On the AIPE website the overload current can be changed.*

A winding does not heat at once: its temperature rise follows the loss with a thermal time constant $$\tau$$, as in [Transient thermal design](/academy/power-electronics/transient-thermal-design/). Count the rise $$\vartheta$$ in per cent of the rise that continuous rated operation ends at, which is the rise the rating allows. A current of $$x$$ times the rated current then ends at $$\vartheta_\infty = x^2 \cdot 100\,\%$$, and from the rise $$\vartheta_0$$ the winding follows

$$
\vartheta(t) = \vartheta_\infty - (\vartheta_\infty - \vartheta_0)\,e^{-t/\tau}
$$

The overload must end when the rise is 100 %:

$$
t_\mathrm{max} = \tau \ln\frac{\vartheta_\infty - \vartheta_0}{\vartheta_\infty - 100\,\%}
$$

Before the overload the machine drives the fan of the course drive, which asks for 80 % of the rated torque, taken here as 80 % of the rated current (the small torque of the iron loss left aside): the winding sits at 64 % of the allowed rise.

The model is deliberately simple: one time constant, and the armature copper loss as the only source of heat. Standards name duty types for loads that come and go like this.

## Worked example

The DC machine of the course drive at its rated point; every value is assumed.

1. Input: the armature takes 400 V × 16 A = 6.40 kW and the field 200 W, together 6.60 kW.
2. Armature copper: $$R\,i^2$$ = 1.5 Ω × (16 A)² = 384 W.
3. Friction takes 157 W and the iron 150 W.
4. Shaft: the input less the four losses leaves 5.71 kW, an efficiency of 86.5 %.
5. The winding starts at 64 % of the allowed rise; at 1.5 times the rated current it would settle at 225 %.
6. With $$\tau$$ = 20 min the overload may last 5.1 min.

A calculation on a model with assumed parameters, not a measurement: one time constant, one source of heat, no temperature computed.

## Try it

```sh
python labs/machines-and-drives/md_losses_ratings.py
python labs/machines-and-drives/md_losses_ratings.py --overload 2.5
python labs/machines-and-drives/md_losses_ratings.py --preload 0
```

The script needs only Python; this lesson's values are in `point`, `against_current`, `against_speed`, `ratings` and `thermal`.

Predict first: with `--preload 0` the winding starts from cold. Will the same overload be allowed for about twice as long, or for more than that?

## Check yourself

1. A motor takes 2000 W at its terminals. It loses 150 W in its copper, 60 W in its iron and 40 W to friction. What arrives at the shaft, and what is the efficiency?
2. The copper loss of a winding is 200 W at 10 A. What is it at 15 A, and at 5 A?
3. A machine loses 120 W in its iron and 80 W to friction at 1000 rpm. With the model of this lesson, what are the two losses at 500 rpm?
4. Which rating is exceeded, and what is at risk? (a) A machine delivers 30 % more torque than rated, without end, at the rated voltage and speed. (b) The field current is raised above its rated value to gain torque per ampere.
5. A winding has a thermal time constant of 30 min. It has carried half its rated current for hours and is then loaded with twice its rated current. How long may that last?

<details markdown="1"><summary>Answers</summary>

1. The losses are 150 W + 60 W + 40 W = 250 W, so 2000 W − 250 W = 1750 W arrive at the shaft. $$\eta$$ = 1750 W / 2000 W = 87.5 %.
2. The loss follows the square of the current. At 15 A it is 200 W × 1.5² = 450 W; at 5 A it is 200 W × 0.5² = 50 W.
3. The iron loss follows the square of the speed: 120 W × 0.5² = 30 W. The friction torque is constant, so its power follows the speed: 80 W × 0.5 = 40 W.
4. (a) The rated current: torque needs current, the copper loss grows by the factor 1.3² = 1.69, and the winding runs warmer than its insulation is meant for. (b) The rated field: the iron saturates, so the flux and the torque per ampere gain little, while the field winding heats more.
5. Half the current gives 0.5² × 100 % = 25 % of the allowed rise, and twice the current would settle at 2² × 100 % = 400 %. $$t_\mathrm{max}$$ = 30 min × ln((400 − 25) / (400 − 100)) = 30 min × ln 1.25 = 6.7 min.

</details>

## Where AIPE uses this

The losses of this lesson are those of the DC machine in the course drive, and that drive limits the armature current to its rated value for the reason given here. The thermal side rests on [Thermal networks and heat-sink selection](/academy/power-electronics/thermal-networks-and-heatsink-selection/). No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. E. Fitzgerald, C. Kingsley and S. D. Umans, *Electric Machinery*, 6th edition, McGraw-Hill, 2003: the appendix on the engineering aspects of machine performance, which treats losses, rating and heating.
- S. J. Chapman, *Electric Machinery Fundamentals*, 5th edition, McGraw-Hill, 2012: the chapter on the fundamentals of DC machinery, where it treats the flow of power and the losses.
- MIT 6.685 — Electric Machines (Fall 2013), https://ocw.mit.edu/courses/6-685-electric-machines-fall-2013/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

This lesson builds on [Force, torque and back-EMF: one coil in a field](/academy/machines-and-drives/force-torque-and-back-emf/) and [Thermal networks and heat-sink selection](/academy/power-electronics/thermal-networks-and-heatsink-selection/). Previous: [Force, torque and back-EMF: one coil in a field](/academy/machines-and-drives/force-torque-and-back-emf/). Next: [The power transformer: tests, losses and regulation](/academy/machines-and-drives/transformer-tests-losses-and-regulation/).
