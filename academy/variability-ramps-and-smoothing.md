---
academic_references:
- mit-22-081j-2010
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/variability-ramps-and-smoothing.md
concept: variability-ramps-and-smoothing
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/variability-ramps-and-smoothing/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_ramps_smoothing.py
labs:
- labs/renewable-energy/re_ramps_smoothing.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.integration
next_links:
- title: 'A hybrid plant: array, turbine and battery on one DC bus'
  url: /academy/renewable-energy/pv-storage-hybrid-system/
permalink: /academy/renewable-energy/variability-ramps-and-smoothing/
prerequisite_links:
- title: 'From array to grid: system architectures and the DC link'
  url: /academy/renewable-energy/pv-inverter-architectures/
- title: 'Storage: energy, power and how often'
  url: /academy/renewable-energy/storage-technologies-and-sizing/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/variability-ramps-and-smoothing.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: d23dc183aa362542652188bbeea5843569193e4c0d46de010f3dcdea6aadebf0
title: 'Variability: ramps, smoothing and curtailment'
track: grid-integration-and-systems
translation_status: original
translations:
  en: /academy/renewable-energy/variability-ramps-and-smoothing/
  zh: /academy/renewable-energy/variability-ramps-and-smoothing-zh/
zh_url: /academy/renewable-energy/variability-ramps-and-smoothing-zh/
---

> Module: `re.integration` · Grid integration and stability, lesson 2 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/renewable-energy/re_ramps_smoothing.py`

A network can live with a plant that gives less in the afternoon than at noon. What troubles it is generation that falls within half a minute. One small plant does not matter, and many plants spread over an area even each other out; the lesson takes one plant to see the mechanism. This lesson measures how fast the output of the plant changes under a cloud, and what it takes to slow that down.

## What you will be able to do

- Measure variability as the ramp of a power curve over a time step, and compute the ramp that a passing cloud causes.
- Compute the battery power and energy that hold the plant to a ramp limit.
- Compare smoothing by storage with curtailment by what each loses, and say what headroom lets a plant offer to frequency control.

## The key picture

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re12-cloud&quot;,&quot;id&quot;:&quot;ramp-limit&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Allowed ramp&quot;,&quot;default&quot;:1,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re12-cloud.f01&quot;,&quot;value&quot;:&quot;5 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 5 % of the inverter rating per minute the battery supplies up to 4.45 kW and 352 Wh while the cloud comes, and the output meets the array after 570 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;4.45 kW&quot;],[&quot;Battery energy&quot;,&quot;352 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;570 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud&quot;,&quot;value&quot;:&quot;10 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 10 % of the inverter rating per minute the battery supplies up to 4.20 kW and 165 Wh while the cloud comes, and the output meets the array after 283 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;4.20 kW&quot;],[&quot;Battery energy&quot;,&quot;165 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;283 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f03&quot;,&quot;value&quot;:&quot;20 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 20 % of the inverter rating per minute the battery supplies up to 3.70 kW and 72 Wh while the cloud comes, and the output meets the array after 141 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;3.70 kW&quot;],[&quot;Battery energy&quot;,&quot;72 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;141 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f04&quot;,&quot;value&quot;:&quot;30 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 30 % of the inverter rating per minute the battery supplies up to 3.20 kW and 41 Wh while the cloud comes, and the output meets the array after 94 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;3.20 kW&quot;],[&quot;Battery energy&quot;,&quot;41 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;94 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f05&quot;,&quot;value&quot;:&quot;40 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 40 % of the inverter rating per minute the battery supplies up to 2.70 kW and 26 Wh while the cloud comes, and the output meets the array after 70 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;2.70 kW&quot;],[&quot;Battery energy&quot;,&quot;26 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;70 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f06&quot;,&quot;value&quot;:&quot;60 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 60 % of the inverter rating per minute the battery supplies up to 1.70 kW and 10 Wh while the cloud comes, and the output meets the array after 47 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;1.70 kW&quot;],[&quot;Battery energy&quot;,&quot;10 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;47 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f07&quot;,&quot;value&quot;:&quot;80 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 80 % of the inverter rating per minute the battery supplies up to 0.70 kW and 3 Wh while the cloud comes, and the output meets the array after 35 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;0.70 kW&quot;],[&quot;Battery energy&quot;,&quot;3 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;35 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f08&quot;,&quot;value&quot;:&quot;100 % per minute&quot;,&quot;alt&quot;:&quot;With a ramp limit of 100 % of the inverter rating per minute the battery supplies up to 0.02 kW and 0 Wh while the cloud comes, and the output meets the array after 30 s.&quot;,&quot;readouts&quot;:[[&quot;Battery power, at most&quot;,&quot;0.02 kW&quot;],[&quot;Battery energy&quot;,&quot;0 Wh&quot;],[&quot;Output meets the array after&quot;,&quot;30 s&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-cloud.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-cloud.svg" alt="A plot of power against time over ten minutes: the array falls steeply within thirty seconds, the output of the plant falls along a straight line and meets it later, and the area between them is shaded" loading="lazy"></picture></figure>

*Figure 1. The array and the output of the plant while the cloud comes. On the AIPE website the allowed ramp can be changed.*

The cloud of the synthetic day crosses the array in half a minute. The array follows the light at once, and so would the plant. If the output may change only at a limited rate, something must supply the difference: the shaded area, which is energy from the battery.

The cloud, its edge and the ramp limit are those of the course plant. They are assumed, and the day is synthetic; no measured irradiance stands behind it.

## Measuring a ramp

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-window.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-window.svg" alt="Five horizontal bars: the largest ramp of the array measured over windows of thirty seconds, one minute, five minutes and fifteen minutes, each far shorter than the one before, and the ramp limit of the plant" loading="lazy"></picture></figure>

*Figure 2. The largest ramp of the array through the cloud, measured over windows of different length.*

A ramp is a change of power $$\Delta P$$ over a time $$\Delta t$$, and it is usual to give it as a share of the rated power $$P_{rated}$$ per minute:

$$
r = \frac{\Delta P}{\Delta t\;P_{rated}}
$$

The number depends on the window. The same cloud is a ramp of 94.0 % per minute over 30 s, of 47.1 % over a minute and of 3.2 % over a quarter of an hour. A series sampled every fifteen minutes, such as the day of this course, cannot show what a cloud does.

## Power and energy for smoothing

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-need.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-need.svg" alt="Two plots against the allowed ramp: the battery power, falling in a straight line, and the battery energy, falling steeply at first and then slowly" loading="lazy"></picture></figure>

*Figure 3. Battery power and energy that the coming cloud asks for, against the allowed ramp.*

Let the array fall by $$\Delta P$$ much faster than the output may follow at the rate $$R$$, in watts per second. The battery must at first supply nearly the whole step, and the difference then shrinks in a straight line, a triangle whose area is the energy:

$$
P_{b} \approx \Delta P, \qquad E_{b} \approx \frac{\Delta P^2}{2\,R} - \frac{\Delta P\,T}{2}
$$

The second term takes off what the array itself still gives during the time $$T$$ that the edge takes. Losses in the battery are left out.

So the limit hardly changes the power the battery needs, but the energy roughly doubles when the allowed ramp is halved. Both are small against a battery sized to move energy through the day: smoothing asks for power, briefly.

## Storing or curtailing

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-going.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-going.svg" alt="A plot of power against time while the cloud goes: the array rises steeply, the output rises along a straight line and meets it later; the area between them is shaded" loading="lazy"></picture></figure>

*Figure 4. The array and the output of the plant while the cloud goes.*

When the cloud goes, the array offers more than the output may take yet. The battery can store the surplus. Or the tracker can hold the array back, away from its maximum power point: that is curtailment, and the shaded energy is simply not harvested.

When the cloud comes, curtailment has nothing to offer. Power that is no longer there cannot be held back. Only a store, or power that was held back beforehand, fills that gap.

## Headroom

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-headroom.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-headroom.svg" alt="A plot over 24 hours of two curves of the same shape, one a fixed distance under the other; the band between them is shaded" loading="lazy"></picture></figure>

*Figure 5. The array held one kilowatt below what it could give, over the synthetic day.*

Power held back beforehand is headroom. A plant that runs below what it could give can raise its output at once, when a cloud comes or when the frequency of the network falls.

It pays for this all day. Holding back up to one kilowatt of what the array could give costs 10.7 kWh of the 53.1 kWh of the day.

## Worked example

The course plant under the cloud of its synthetic day. Every value is assumed.

1. The cloud lets 35 % of the irradiance through and crosses the array in 30 s. The array at the DC bus falls from 7.39 kW to 2.69 kW, by 4.70 kW.
2. That is 94.0 % of the inverter rating of 10 kW per minute, where the plant is to keep to 10 %.
3. To keep to it the battery supplies up to 4.20 kW and 165 Wh, and after 283 s the output has met the array. That is 41 % of the power of the battery.
4. When the cloud goes, the array rises by 3.66 kW. The battery takes up to 3.16 kW and 94 Wh; without it, that energy is not harvested.

These are calculations on an assumed plant and a synthetic cloud, not a measurement.

## Try it

```sh
python labs/renewable-energy/re_ramps_smoothing.py
python labs/renewable-energy/re_ramps_smoothing.py --ramp-limit 0.05
python labs/renewable-energy/re_ramps_smoothing.py --ramp-limit 0.4
```

The script needs only Python. It takes the cloud, its edge, the ramp limit and the battery from `plant_design.py`.

Predict first: the ramp limit is halved. What happens to the battery power, and what to the battery energy?

## Check yourself

1. The power of a plant rated 12 kW falls by 3 kW in 20 s. What is the ramp, as a share of the rating per minute?
2. That plant may change its output by 10 % of its rating per minute. How long does the output need to follow a fall of 3 kW?
3. Estimate the energy the battery supplies meanwhile, taking the fall as sudden.
4. Why can curtailment smooth a rising edge and not a falling one?
5. A series of the same plant has one value every 15 minutes, and its largest change between two values is 3 kW. Which ramp does it show, and why does that mislead?

<details markdown="1"><summary>Answers</summary>

1. 3 kW in a third of a minute is 9 kW per minute, 75 % of 12 kW per minute.
2. 10 % of 12 kW is 1.2 kW per minute, so 3 kW/1.2 kW per minute = 2.5 min.
3. A triangle: 3 kW × 2.5 min/2 = 3.75 kW·min, which is 62.5 Wh.
4. On a rising edge the array offers more than the output may take, and the surplus can be left unharvested. On a falling edge the array offers less, and nothing can be left out to make up for it.
5. 3 kW/15 min = 0.2 kW per minute, 1.7 % of the rating per minute. The series cannot tell a change that took 15 minutes from one that took 20 seconds.

</details>

## Where AIPE uses this

No AIPE tool computes ramps yet; the lab is the reference for these numbers. It evaluates the day of `plant_design.py` every second through the edges of the cloud, which the fifteen-minute samples of the day pass by.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Voltage rise and hosting capacity: how much a feeder can take](/academy/renewable-energy/hosting-capacity-and-voltage-rise/). Next: [A hybrid plant: array, turbine and battery on one DC bus](/academy/renewable-energy/pv-storage-hybrid-system/).
