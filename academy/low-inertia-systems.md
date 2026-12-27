---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/modern-grids/low-inertia-systems.md
concept: low-inertia-systems
covers: []
domain: power-systems
en_url: /academy/power-systems/low-inertia-systems/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_low_inertia.py
labs:
- labs/power-systems/ps_low_inertia.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.converter-dominated
next_links:
- title: 'DC networks: from the DC link to HVDC'
  url: /academy/power-systems/hvdc-and-dc-distribution/
permalink: /academy/power-systems/low-inertia-systems/
prerequisite_links:
- title: 'Grid-forming converters: droop and virtual inertia'
  url: /academy/power-systems/grid-forming-converters/
- title: Input filter design and its interaction with the control loop
  url: /academy/power-electronics/input-filter-design-and-loop-interaction/
render_with_liquid: false
source_path: curriculum/power-systems/modern-grids/low-inertia-systems.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: 3679fb2be13ec13cdd3181b3721aee4362365aba56c4b8b60c8170399166c6fc
title: 'Converter-dominated grids: less inertia, less fault current'
track: modern-grids
translation_status: original
translations:
  en: /academy/power-systems/low-inertia-systems/
  zh: /academy/power-systems/low-inertia-systems-zh/
zh_url: /academy/power-systems/low-inertia-systems-zh/
---

<p class="academy-lesson-position">Lesson 1 of 1 · Converter-dominated power systems</p>

A synchronous machine gives two things without being asked: the energy of its rotor, and several times its rated current into a fault. A converter that follows the grid gives neither. This lesson computes what the island of the course network loses as converters take the place of its machine, and what can give it back.

## What you will be able to do

- Compute how the inertia and the fault level of a system fall as converters take the place of machines
- Predict the first rate of change of frequency and the lowest point at a given share of converters, and say when a fast response is needed
- Explain how a converter and the grid impedance can oscillate against each other, and list what grid-forming converters, synchronous condensers and fast reserves each give back

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-step.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-step.svg" alt="Three curves of frequency against time after the same load step: the more of the rating stands behind converters, the steeper the first fall and the deeper the lowest point, which all three reach at the same moment; a dashed curve for the largest share with a fast response of the converters falls only to about 49.5 hertz and settles a little higher, where the others settle too" loading="lazy"></picture></figure>

*Figure 1. The frequency of the island after the same load step, for three shares of converters: none, 50 % and 80 %, where it is lowest at 44.83 Hz. Dashed: 80 % when the converters answer too, lowest at 49.50 Hz and settling at 49.58 Hz.*

The island is that of [Frequency control: inertia, droop and bringing the frequency back](/academy/power-systems/frequency-control-and-droop/): 60 kVA carrying 30 kW, and a load step of 10 kW. All parameters are representative and assumed; every result is a model result, not a measurement.

## One rating, two kinds of source

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-island.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-island.svg" alt="A single-line diagram: from the busbar of bus 2 hang a synchronous machine with the share one minus s of the rating, a converter with the share s, and the load with its step" loading="lazy"></picture></figure>

*Figure 2. The model: the island keeps its rating, and a share $$s$$ of it stands behind converters. Where the converters answer the frequency, their droop is taken on their share of the 48 kW, which is 0.8 of their kVA, so that the total gain stays 24 kW/Hz; the converter of the grid-forming lesson has its droop on its own 10 kW.*

The model is this lesson's own and describes no real system. The island keeps its rating $$S$$ of 60 kVA, its rated power of 48 kW and its load; a share $$s$$ of each stands behind converters.

The machines keep the generator set's data on their own rating: an inertia constant $$H$$ of 1.0 s, a droop of 4 % behind a governor lag of 0.5 s, and the subtransient reactance. The converters follow the grid, as in [The grid-following converter and its PLL](/academy/power-systems/grid-following-converter-and-pll/): no inertia, a limited current.

## Inertia and fault level leave with the machines

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps18-share&quot;,&quot;id&quot;:&quot;converter-share&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Share of the rating behind converters&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps18-share.f01&quot;,&quot;value&quot;:&quot;0 %&quot;,&quot;alt&quot;:&quot;With 0 % of the rating behind converters the inertia constant of the island is 1.00 s, the frequency starts to fall at −4.17 Hz/s after the load step, and a fault at bus 2 draws 577 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;1.00 s&quot;],[&quot;First rate of change&quot;,&quot;−4.17 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;577 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f02&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;With 10 % of the rating behind converters the inertia constant of the island is 0.90 s, the frequency starts to fall at −4.63 Hz/s after the load step, and a fault at bus 2 draws 530 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.90 s&quot;],[&quot;First rate of change&quot;,&quot;−4.63 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;530 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f03&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;With 20 % of the rating behind converters the inertia constant of the island is 0.80 s, the frequency starts to fall at −5.21 Hz/s after the load step, and a fault at bus 2 draws 483 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.80 s&quot;],[&quot;First rate of change&quot;,&quot;−5.21 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;483 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f04&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;With 30 % of the rating behind converters the inertia constant of the island is 0.70 s, the frequency starts to fall at −5.95 Hz/s after the load step, and a fault at bus 2 draws 435 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.70 s&quot;],[&quot;First rate of change&quot;,&quot;−5.95 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;435 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f05&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;With 40 % of the rating behind converters the inertia constant of the island is 0.60 s, the frequency starts to fall at −6.94 Hz/s after the load step, and a fault at bus 2 draws 388 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.60 s&quot;],[&quot;First rate of change&quot;,&quot;−6.94 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;388 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;With 50 % of the rating behind converters the inertia constant of the island is 0.50 s, the frequency starts to fall at −8.33 Hz/s after the load step, and a fault at bus 2 draws 341 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.50 s&quot;],[&quot;First rate of change&quot;,&quot;−8.33 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;341 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f07&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;With 60 % of the rating behind converters the inertia constant of the island is 0.40 s, the frequency starts to fall at −10.42 Hz/s after the load step, and a fault at bus 2 draws 293 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.40 s&quot;],[&quot;First rate of change&quot;,&quot;−10.42 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;293 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f08&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;With 70 % of the rating behind converters the inertia constant of the island is 0.30 s, the frequency starts to fall at −13.89 Hz/s after the load step, and a fault at bus 2 draws 246 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.30 s&quot;],[&quot;First rate of change&quot;,&quot;−13.89 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;246 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f09&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;With 80 % of the rating behind converters the inertia constant of the island is 0.20 s, the frequency starts to fall at −20.83 Hz/s after the load step, and a fault at bus 2 draws 199 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.20 s&quot;],[&quot;First rate of change&quot;,&quot;−20.83 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;199 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f10&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;With 90 % of the rating behind converters the inertia constant of the island is 0.10 s, the frequency starts to fall at −41.67 Hz/s after the load step, and a fault at bus 2 draws 151 A.&quot;,&quot;readouts&quot;:[[&quot;Inertia constant&quot;,&quot;0.10 s&quot;],[&quot;First rate of change&quot;,&quot;−41.67 Hz/s&quot;],[&quot;Fault current at bus 2&quot;,&quot;151 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-share.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-share.svg" alt="Three plots one above the other against the share of converters: the inertia constant falls in a straight line, the first rate of change of frequency rises along a curve that grows steeper, and the fault current falls in a straight line; a marker on each shows one share" loading="lazy"></picture></figure>

*Figure 3. Inertia constant, first rate of change of frequency and fault current against the share of converters. On the AIPE website the share of converters can be changed.*

Only the machines store kinetic energy, so the system's inertia constant on the whole rating, $$H_{sys}$$ in s, falls with their share. The frequency lesson gives the first rate of change of the frequency $$f$$, in Hz, after a step $$\Delta P$$, in W, at the nominal frequency $$f_0$$:

$$
H_{sys} = (1-s)\,H, \qquad \frac{df}{dt} = -\frac{\Delta P\,f_0}{2\,(1-s)\,H\,S}
$$

The rate grows as $$1/(1-s)$$: at 50 % it is −8.33 Hz/s. The fault current at bus 2, $$I_f$$ in A (RMS, symmetrical, first cycles), is what each kind gives for its share:

$$
I_f = (1-s)\,I_m + s\,k\,I_r
$$

$$I_m$$ is the set's 577 A from [Symmetrical fault currents](/academy/power-systems/symmetrical-fault-currents/), $$I_r$$ the rated current, 86.6 A for 60 kVA at 400 V line-to-line, and $$k$$ the converters' assumed limit of 1.2. Magnitudes are added: an upper bound. At 50 % the island gives 341 A, a fault level of 236 kVA.

## The lowest point, and when a fast response is needed

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-lowest.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-lowest.svg" alt="Two curves of the lowest frequency against the share of converters: with governors alone the curve bends down ever more steeply towards the largest share; with a fast response of the converters it stays near 49 hertz and rises a little" loading="lazy"></picture></figure>

*Figure 4. The lowest frequency after the step, with governors alone and with a fast response of the converters. With governors alone at 50 % the machines, rated 24 kW, are asked for 25 kW settled and 29.9 kW at the peak; at 90 %, rated 4.8 kW, for 13 kW and 17.9 kW.*

If only the governors answer, their droop gain shrinks with the machines' share like the inertia: the response keeps its shape and grows by $$1/(1-s)$$. Its lowest point comes after 0.41 s at every share: 47.93 Hz at 50 %, 44.83 Hz at 80 % and 39.66 Hz at 90 %, in a linear model without limits. These are what the model gives, not states this island could reach: its machines would be at their limit first, which is the point.

A fast response is needed when the frequency would leave its acceptable range before the governors act. At its first rate it loses 1 Hz (a yardstick, no code's limit) in 0.24 s without converters and 0.024 s at 90 %. The governor lag is 0.5 s.

Now the converters add the design's droop of 4 % on their share of the 48 kW, without a lag. The first rate stays: a droop answers a deviation, and at first there is none. The lowest point rises to 49.35 Hz at 50 % and 49.54 Hz at 90 %.

## A converter against the grid impedance

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-loop.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-loop.svg" alt="A block diagram: the current the converter is set to give enters a summing junction, a block for the grid impedance turns it into the voltage at the terminals, and the voltage returns through a block for one over the converter impedance to the junction, where it is subtracted" loading="lazy"></picture></figure>

*Figure 5. Converter and grid as a loop: the gain round it is the ratio of the two impedances.*

[Input filter design and its interaction with the control loop](/academy/power-electronics/input-filter-design-and-loop-interaction/) set a filter's output impedance against the input impedance of a regulated converter. The grid impedance $$Z_g$$, in Ω, takes the filter's place, and the impedance $$Z_c$$, in Ω, of the converter at its terminals takes the other.

Where $$\lvert Z_g \rvert$$ lies far below $$\lvert Z_c \rvert$$ the converter does not notice the grid. Where its control holds the power a converter looks like a negative resistance, and its PLL adds to that: [Weak grids and the short-circuit ratio](/academy/power-systems/weak-grids-and-short-circuit-ratio/). Where $$Z_g/Z_c$$ reaches one with too little phase to spare, the two oscillate.

The machines keep $$Z_g$$ small: behind bus 2 their subtransient reactance is 0.40 Ω without converters and 4.00 Ω at 90 %. The lab computes no oscillation: the design holds neither filter nor controller.

## What gives it back

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-remedies.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-remedies.svg" alt="A chart with four rows, inertia, fault current, voltage source and lasting power, and three columns: a grid-forming converter gives all four within its limits, a synchronous condenser gives all but lasting power, and a fast reserve gives only lasting power, within its energy" loading="lazy"></picture></figure>

*Figure 6. What a grid-forming converter, a synchronous condenser and a fast reserve each give back. With the design's virtual inertia of 2 s in every converter, the first rate at 90 % would be −2.19 Hz/s.*

A grid-forming converter is a voltage source with inertia in its control: [Grid-forming converters: droop and virtual inertia](/academy/power-systems/grid-forming-converters/). It lowers $$Z_g$$ too, up to its current limit.

A synchronous condenser is a machine without a prime mover: real inertia, real fault current, a voltage source, no lasting power. A fast reserve is power that follows the measured frequency: it lifts the lowest point and leaves the first rate alone. The design holds no condenser, so Figure 6 is not computed.

## Worked example

The island without converters and with 90 %; every value is assumed.

1. 60 kVA, a step of 10 kW at 50 Hz, the machines' inertia constant 1.0 s.
2. At 90 % the machines are 10 % of the rating: 0.10 s on 60 kVA.
3. First rate, 10 kW × 50 Hz over 2 × 1.0 s × 60 kVA: −4.17 Hz/s without converters, −41.67 Hz/s at 90 %.
4. At that rate 1 Hz is lost in 0.024 s.
5. Fault current at bus 2: 577 A as machine, 103.9 A as converters, 151 A at 90 %.
6. Lowest point, governors alone: 48.97 Hz without converters; at 90 % the linear model gives 39.66 Hz, which this island could not reach.
7. With the converters' droop: 49.54 Hz.

Model results from assumed data, not a measurement.

## Try it

```sh
python labs/power-systems/ps_low_inertia.py
python labs/power-systems/ps_low_inertia.py --step 5e3
python labs/power-systems/ps_low_inertia.py --fall 0.5
```

The script needs only Python.

Predict first: the second command makes the load step 5 kW. Which of the three quantities of Figure 3 change?

## Check yourself

1. 70 % of the rating stands behind converters. Find the inertia constant of the system, the first rate of change of frequency after the step of 10 kW, and the fault current at bus 2.
2. Without converters the frequency is lowest 1.03 Hz below 50 Hz. Only the governors answer. Without a simulation, find the lowest point at a share of 60 %.
3. The converters form the grid and carry a virtual inertia of 2 s on their share of the rating. Find the inertia constant of the system and the first rate of change at 50 % and at 90 %.
4. The converters answer the frequency with a droop and without any lag. Why does the first rate of change stay the same, and what would change it?
5. At 90 % the machines give a fault level at bus 2 that is 0.74 times the rating of the converters; at 50 % it is 6.67 times. Which impedance of Figure 5 has changed, and why does that bring an oscillation closer?

<details markdown="1"><summary>Answers</summary>

1. $$0.3 \times 1.0$$ = 0.30 s. $$-10 \times 50/(2 \times 0.30 \times 60)$$ = −13.89 Hz/s. $$0.3 \times 577 + 0.7 \times 103.9$$ = 246 A.
2. Inertia and droop gain both shrink to 0.4 of their value, so every deviation grows by $$1/0.4$$: 2.58 Hz below 50 Hz, which is 47.42 Hz, at the same moment as before.
3. At 50 %: $$0.5 \times 1.0 + 0.5 \times 2$$ = 1.50 s and −2.78 Hz/s. At 90 %: 1.90 s and −2.19 Hz/s. The rate is lower than the −4.17 Hz/s of the machine alone, because the virtual inertia of the design is larger than the machine's.
4. A droop gives power in proportion to the deviation, and just after the step the deviation is still zero: the whole step comes out of the kinetic energy. Only stored energy that is given without waiting for a deviation changes the first rate: a rotor, or a converter that forms the grid.
5. The grid impedance $$Z_g$$: the subtransient reactance behind bus 2 has grown from 0.80 Ω to 4.00 Ω. The ratio $$Z_g/Z_c$$ grows with it and comes nearer to one in the range where the converter is not passive.

</details>

## Where AIPE uses this

No AIPE tool computes a system's inertia or fault level yet. The design stands in `labs/power-systems/network_design.py`.

## Sources

This lesson was developed from the lessons it builds on; no external source is reproduced or needed to follow it.

Previous: [Grid-forming converters: droop and virtual inertia](/academy/power-systems/grid-forming-converters/). Next: [DC networks: from the DC link to HVDC](/academy/power-systems/hvdc-and-dc-distribution/).
