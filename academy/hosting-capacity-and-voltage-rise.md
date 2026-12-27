---
academic_references:
- mit-6-061-2011
- mit-22-081j-2010
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/hosting-capacity-and-voltage-rise.md
concept: hosting-capacity-and-voltage-rise
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/hosting-capacity-and-voltage-rise/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_hosting_capacity.py
labs:
- labs/renewable-energy/re_hosting_capacity.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.integration
next_links:
- title: 'Variability: ramps, smoothing and curtailment'
  url: /academy/renewable-energy/variability-ramps-and-smoothing/
permalink: /academy/renewable-energy/hosting-capacity-and-voltage-rise/
prerequisite_links:
- title: 'From array to grid: system architectures and the DC link'
  url: /academy/renewable-energy/pv-inverter-architectures/
- title: 'Lines and cables: resistance, reactance and voltage drop'
  url: /academy/power-systems/lines-and-cables/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/hosting-capacity-and-voltage-rise.md
source_revision: 3e7d2ce374f51a185b99087f741dae169391d450
source_sha256: 6bd028fa5b9f330f1ee4c2219efc13a30d82a1b92fed70316416f6a2791c7258
title: 'Voltage rise and hosting capacity: how much a feeder can take'
track: grid-integration-and-systems
translation_status: original
translations:
  en: /academy/renewable-energy/hosting-capacity-and-voltage-rise/
  zh: /academy/renewable-energy/hosting-capacity-and-voltage-rise-zh/
zh_url: /academy/renewable-energy/hosting-capacity-and-voltage-rise-zh/
---

> Module: `re.integration` · Grid integration and stability, lesson 1 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/renewable-energy/re_hosting_capacity.py`

A feeder was built to carry power down to loads, and its voltage falls along the way. A plant at its end sends power up, and the voltage rises instead. How much generation a feeder can take is first of all a question about that rise.

## What you will be able to do

- Compute the voltage rise at a connection point from the injected active and reactive power and the impedance of the feeder.
- Find the hosting capacity of a feeder for a voltage band, and say what else limits it.
- Show how absorbing reactive power or curtailing active power lowers the rise and what each costs, and explain why the case to check is the least load with the most generation.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-feeder.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-feeder.svg" alt="A single-line diagram: the grid and bus 1 at the top, transformer T1 down to bus 2, from there cable A to bus 3 with the load and cable B to bus 4 with the plant; an arrow beside cable B points up from the plant" loading="lazy"></picture></figure>

*Figure 1. The course network with the plant at bus 4.*

The grid holds the voltage at bus 1. Between it and the plant lie the transformer and cable B, with a resistance $$R$$ and a reactance $$X$$ in all, the quantities of [Lines and cables: resistance, reactance and voltage drop](/academy/power-systems/lines-and-cables/). When the plant injects the active power $$P$$ and the reactive power $$Q$$, the voltage $$V$$ at its bus rises by about

$$
\frac{\Delta V}{V} \approx \frac{R\,P + X\,Q}{V^2}
$$

On a low-voltage cable $$R$$ is as large as $$X$$ or larger, so active power moves the voltage. That is the opposite of a transmission line, where the reactance rules. Every parameter of this network is assumed.

## The rise and the band

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re11-rise&quot;,&quot;id&quot;:&quot;generation-at-bus-4&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Generation connected at bus 4&quot;,&quot;default&quot;:1,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re11-rise.f01&quot;,&quot;value&quot;:&quot;0 kW&quot;,&quot;alt&quot;:&quot;With 0 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.000 pu, a rise of 0.00 %; transformer T1 carries 0 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.000 pu&quot;],[&quot;Rise&quot;,&quot;0.00 %&quot;],[&quot;Loading of T1&quot;,&quot;0 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise&quot;,&quot;value&quot;:&quot;12 kW&quot;,&quot;alt&quot;:&quot;With 12 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.006 pu, a rise of 0.59 %; transformer T1 carries 12 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.006 pu&quot;],[&quot;Rise&quot;,&quot;0.59 %&quot;],[&quot;Loading of T1&quot;,&quot;12 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f03&quot;,&quot;value&quot;:&quot;24 kW&quot;,&quot;alt&quot;:&quot;With 24 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.012 pu, a rise of 1.18 %; transformer T1 carries 24 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.012 pu&quot;],[&quot;Rise&quot;,&quot;1.18 %&quot;],[&quot;Loading of T1&quot;,&quot;24 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f04&quot;,&quot;value&quot;:&quot;36 kW&quot;,&quot;alt&quot;:&quot;With 36 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.018 pu, a rise of 1.75 %; transformer T1 carries 35 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.018 pu&quot;],[&quot;Rise&quot;,&quot;1.75 %&quot;],[&quot;Loading of T1&quot;,&quot;35 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f05&quot;,&quot;value&quot;:&quot;48 kW&quot;,&quot;alt&quot;:&quot;With 48 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.023 pu, a rise of 2.32 %; transformer T1 carries 47 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.023 pu&quot;],[&quot;Rise&quot;,&quot;2.32 %&quot;],[&quot;Loading of T1&quot;,&quot;47 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f06&quot;,&quot;value&quot;:&quot;60 kW&quot;,&quot;alt&quot;:&quot;With 60 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.029 pu, a rise of 2.88 %; transformer T1 carries 58 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.029 pu&quot;],[&quot;Rise&quot;,&quot;2.88 %&quot;],[&quot;Loading of T1&quot;,&quot;58 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f07&quot;,&quot;value&quot;:&quot;72 kW&quot;,&quot;alt&quot;:&quot;With 72 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.034 pu, a rise of 3.42 %; transformer T1 carries 70 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.034 pu&quot;],[&quot;Rise&quot;,&quot;3.42 %&quot;],[&quot;Loading of T1&quot;,&quot;70 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f08&quot;,&quot;value&quot;:&quot;84 kW&quot;,&quot;alt&quot;:&quot;With 84 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.040 pu, a rise of 3.96 %; transformer T1 carries 81 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.040 pu&quot;],[&quot;Rise&quot;,&quot;3.96 %&quot;],[&quot;Loading of T1&quot;,&quot;81 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f09&quot;,&quot;value&quot;:&quot;96 kW&quot;,&quot;alt&quot;:&quot;With 96 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.045 pu, a rise of 4.49 %; transformer T1 carries 92 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.045 pu&quot;],[&quot;Rise&quot;,&quot;4.49 %&quot;],[&quot;Loading of T1&quot;,&quot;92 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f10&quot;,&quot;value&quot;:&quot;108 kW&quot;,&quot;alt&quot;:&quot;With 108 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.050 pu, a rise of 5.02 %; transformer T1 carries 103 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.050 pu&quot;],[&quot;Rise&quot;,&quot;5.02 %&quot;],[&quot;Loading of T1&quot;,&quot;103 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f11&quot;,&quot;value&quot;:&quot;120 kW&quot;,&quot;alt&quot;:&quot;With 120 kW of generation at bus 4 and no load on the feeder, the voltage there is 1.055 pu, a rise of 5.53 %; transformer T1 carries 114 % of its rating.&quot;,&quot;readouts&quot;:[[&quot;Voltage at bus 4&quot;,&quot;1.055 pu&quot;],[&quot;Rise&quot;,&quot;5.53 %&quot;],[&quot;Loading of T1&quot;,&quot;114 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-rise.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-rise.svg" alt="A plot of the voltage at bus 4 against the generation connected there: three rising lines for the least load, the full load and the least load with reactive power absorbed, and a dashed line at the top of the band" loading="lazy"></picture></figure>

*Figure 2. Voltage at bus 4 against the generation. On the AIPE website the generation can be changed.*

A network keeps its voltage inside a band, here 5 % either side of nominal. This band is the planning band of the course network and no standard's number. The hosting capacity is the generation at which the voltage reaches the top of the band:

$$
P_{max} \approx \frac{\Delta V_{max}}{V}\cdot\frac{V^2}{R}
$$

The case to check is the least load, taken here as no load at all, with the no-load loss of the transformer left out. A load on the feeder pulls the voltage down and makes room; at full load the same plant sits 1.2 % lower. So the worst hour is a bright one in which nobody is at home.

## What else limits it

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-limits.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-limits.svg" alt="Four horizontal bars of the generation at which a limit is met: the voltage band, the rating of the transformer, the ampacity of the cable, and far below them the plant of the course" loading="lazy"></picture></figure>

*Figure 3. The generation at which each limit is met, and the plant of the course beside them.*

Voltage is one limit of three. The current must stay within what the cable may carry, and the power within the rating of the transformer.

On this feeder voltage and transformer stand close together and the cable is further off. The transformer comes first, so the hosting capacity is 104.9 kW.

The plant of the course is a tenth of that. It raises its bus by 0.5 % and is far from every limit. The question becomes real when many such plants share one feeder.

## Reactive power or curtailment

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-remedies.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-remedies.svg" alt="Four horizontal bars in two pairs: the voltage rise at unity power factor and with reactive power absorbed, and the losses in the two cases" loading="lazy"></picture></figure>

*Figure 4. What absorbing reactive power does to the rise and to the losses.*

The formula has two terms, and an inverter can make the second one negative: it absorbs reactive power. At a power factor of 0.9 the rise at the edge of the band falls from 5.0 % to 2.5 % by the exact calculation.

That it helps so much here is the doing of the transformer, which holds most of the reactance of the path. On the cable alone, with its small reactance, the same reactive power would do far less.

The price is current. The same active power now flows with more current, the losses grow from 5.25 kW to 6.81 kW, and the transformer is loaded with apparent power that does no work. Here it would be overloaded before the voltage gained anything.

The other remedy is to curtail: to generate less than the sun offers. It always works and costs exactly the energy that is given up.

## Reverse power flow

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-reverse.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-reverse.svg" alt="A plot of the active power that the transformer takes from the grid against the generation: at full load the line starts above zero and crosses it once the generation passes the load; at the least load it is below zero throughout" loading="lazy"></picture></figure>

*Figure 5. The power through the transformer, with the load on and off.*

With the full load of 40 kW on the other cable, the transformer stops importing at 42.5 kW of generation and exports beyond that. Power then flows up through equipment that was set for flow downwards: voltage regulation and protection may both have assumed one direction.

## Worked example

The course plant at bus 4 of the course network, with no load on the feeder. Every value is assumed.

1. From bus 1 to bus 4 the path has 0.080 Ω of resistance and 0.078 Ω of reactance at 400 V.
2. The plant injects 10 kW at unity power factor. The estimate gives 0.080 Ω × 10 kW / (400 V)², a rise of 0.5 %.
3. The band of 5 % is reached at ten times that: 100 kW by the estimate, 107.6 kW by the exact calculation.
4. The transformer is at its rating at 104.9 kW, just before.
5. Absorbing at a power factor of 0.9 would halve the rise to 2.5 % and raise the losses from 5.25 kW to 6.81 kW.

These are results of a model with assumed parameters, not a measurement and not a connection study.

## Try it

```sh
python labs/renewable-energy/re_hosting_capacity.py
python labs/renewable-energy/re_hosting_capacity.py --generation 120
```

The script needs only Python. It takes the network from `network_design.py` and the plant from `plant_design.py`.

Predict first: with 120 kW at bus 4 the voltage is above the band. Is the transformer still within its rating?

## Check yourself

1. A feeder has 0.2 Ω of resistance at 400 V. By how much does 20 kW at unity power factor raise the voltage at its end?
2. The band is 4 %. What is the hosting capacity of that feeder by the estimate?
3. Its reactance is 0.1 Ω. Which reactive power must be absorbed to cancel the rise of the 20 kW?
4. A feeder carries a load of 15 kW, and 25 kW are generated at its end. In which direction does the power flow at its head, losses aside?
5. Why is the hosting capacity checked at the least load and not at the full load?

<details markdown="1"><summary>Answers</summary>

1. 0.2 Ω × 20 000 W / (400 V)² = 2.5 %.
2. 0.04 × (400 V)² / 0.2 Ω = 32 kW.
3. R P = X Q gives Q = 0.2 × 20 / 0.1 = 40 kvar.
4. Upwards, towards the grid: 10 kW.
5. A load lowers the voltage along the feeder, so with a load on there is more room below the top of the band. The highest voltage occurs when generation is at its most and the load at its least.

</details>

## Where AIPE uses this

No AIPE tool computes a hosting capacity yet; the lab is the reference for these numbers. The network stands once in [`network_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/network_design.py), which the lessons of Power Systems share.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/
- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Wind generators and their converters](/academy/renewable-energy/wind-generator-and-converter-concepts/). Next: [Variability: ramps, smoothing and curtailment](/academy/renewable-energy/variability-ramps-and-smoothing/).
