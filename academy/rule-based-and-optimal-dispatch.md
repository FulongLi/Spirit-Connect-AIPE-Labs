---
academic_references:
- mit-15-031j-2012
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/rule-based-and-optimal-dispatch.md
concept: rule-based-and-optimal-dispatch
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/rule-based-and-optimal-dispatch/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_dispatch.py
labs:
- labs/renewable-energy/re_dispatch.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.energy-management
next_links:
- title: 'A design study: sizing array, battery and inverter for a site'
  url: /academy/renewable-energy/renewable-system-design-study/
permalink: /academy/renewable-energy/rule-based-and-optimal-dispatch/
prerequisite_links:
- title: 'A hybrid plant: array, turbine and battery on one DC bus'
  url: /academy/renewable-energy/pv-storage-hybrid-system/
- title: Python for engineering calculations
  url: /academy/foundations/python-for-engineering-calculations/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/rule-based-and-optimal-dispatch.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: b3cb484e11b481119ede391a1573ce59211ea9cd00e2532a365cd6ce619cc475
title: 'Energy management: a rule, and something better than a rule'
track: grid-integration-and-systems
translation_status: original
translations:
  en: /academy/renewable-energy/rule-based-and-optimal-dispatch/
  zh: /academy/renewable-energy/rule-based-and-optimal-dispatch-zh/
zh_url: /academy/renewable-energy/rule-based-and-optimal-dispatch-zh/
---

> Module: `re.energy-management` · Energy management, lesson 1 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/renewable-energy/re_dispatch.py`

The battery of the plant was run by a rule that looks only at the present moment. A tariff makes some hours dearer than others, and a rule that cannot look ahead spends its charge on the cheap ones. This lesson puts a price on that, and then searches for the schedule that does best.

## What you will be able to do

- State the dispatch problem: what is decided, what constrains it and what it costs.
- Apply a rule and compute the cost of the day under a tariff.
- Pose a small optimisation with the tariff in view, solve it by a search in plain Python, and say what a forecast adds and what a wrong one costs.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re14-schedules.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re14-schedules.svg" alt="A plot of the state of charge over the day with two curves and a band over the peak hours: under the rule the battery is back at half charge an hour into the band, under the best schedule it falls through the whole band" loading="lazy"></picture></figure>

*Figure 1. The state of charge through the day, under the rule and under the best schedule.*

Both curves begin and end at the same state of charge, and both stay inside the same window. They differ in when the charge is spent. The rule spends it in the night and at the first deficit after the sun; the best schedule holds it for the band, the hours in which energy from the network is dear.

## The dispatch problem

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re14-problem.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re14-problem.svg" alt="Two plots over the day: above, the price of imported energy, higher in a band of four hours in the evening, with the lower price of export as a dashed line; below, the net power of the plant, positive at midday and most negative inside the band" loading="lazy"></picture></figure>

*Figure 2. What is known in advance: the tariff and the net power of the day.*

Dispatch is the choice of the battery power for every step of the day. Here a step is a quarter of an hour, so there are 96 decisions. They are constrained by the window of the state of charge, the current of the battery, the rating of the inverter, and the state of charge at the end, which is to be that of midnight.

What they cost is the bill of the day. With the price $$c_k$$ of import in step $$k$$, the price $$c_{exp}$$ paid for export and the length $$\Delta t$$ of a step:

$$
C = \sum_k \left( p_{imp,k}\,c_k - p_{exp,k}\,c_{exp} \right) \Delta t
$$

The tariff is made up, in no currency. Every other parameter is assumed, and the day is synthetic.

## The rule and what it costs

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re14-cost.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re14-cost.svg" alt="Three horizontal bars of the cost of the day: without a battery, with the rule, and with the best schedule, each shorter than the one before" loading="lazy"></picture></figure>

*Figure 3. The cost of the day for three ways of running the plant.*

The rule of [A hybrid plant: array, turbine and battery on one DC bus](/academy/renewable-energy/pv-storage-hybrid-system/) charges from the surplus and discharges into the deficit. It never looks at the price, and still it lowers the bill: energy that would have been sold at the low export price replaces energy that would have been bought.

Its weakness is its timing. Of the energy it discharges, only 6.8 kWh fall into the peak hours.

## A search through the day

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re14-capacity&quot;,&quot;id&quot;:&quot;usable-capacity&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Usable capacity of the battery&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re14-capacity.f01&quot;,&quot;value&quot;:&quot;0.0 kWh&quot;,&quot;alt&quot;:&quot;With a usable capacity of 0.0 kWh the day costs 10.40 with the rule and 10.40 with the best schedule: the search saves 0.00.&quot;,&quot;readouts&quot;:[[&quot;Cost with the rule&quot;,&quot;10.40&quot;],[&quot;Cost with the best schedule&quot;,&quot;10.40&quot;],[&quot;The search saves&quot;,&quot;0.00&quot;]]},{&quot;frame&quot;:&quot;re14-capacity.f02&quot;,&quot;value&quot;:&quot;5.5 kWh&quot;,&quot;alt&quot;:&quot;With a usable capacity of 5.5 kWh the day costs 9.70 with the rule and 9.10 with the best schedule: the search saves 0.60.&quot;,&quot;readouts&quot;:[[&quot;Cost with the rule&quot;,&quot;9.70&quot;],[&quot;Cost with the best schedule&quot;,&quot;9.10&quot;],[&quot;The search saves&quot;,&quot;0.60&quot;]]},{&quot;frame&quot;:&quot;re14-capacity.f03&quot;,&quot;value&quot;:&quot;10.9 kWh&quot;,&quot;alt&quot;:&quot;With a usable capacity of 10.9 kWh the day costs 8.78 with the rule and 7.81 with the best schedule: the search saves 0.97.&quot;,&quot;readouts&quot;:[[&quot;Cost with the rule&quot;,&quot;8.78&quot;],[&quot;Cost with the best schedule&quot;,&quot;7.81&quot;],[&quot;The search saves&quot;,&quot;0.97&quot;]]},{&quot;frame&quot;:&quot;re14-capacity&quot;,&quot;value&quot;:&quot;16.4 kWh&quot;,&quot;alt&quot;:&quot;With a usable capacity of 16.4 kWh the day costs 7.85 with the rule and 6.53 with the best schedule: the search saves 1.32.&quot;,&quot;readouts&quot;:[[&quot;Cost with the rule&quot;,&quot;7.85&quot;],[&quot;Cost with the best schedule&quot;,&quot;6.53&quot;],[&quot;The search saves&quot;,&quot;1.32&quot;]]},{&quot;frame&quot;:&quot;re14-capacity.f05&quot;,&quot;value&quot;:&quot;21.8 kWh&quot;,&quot;alt&quot;:&quot;With a usable capacity of 21.8 kWh the day costs 6.91 with the rule and 5.25 with the best schedule: the search saves 1.66.&quot;,&quot;readouts&quot;:[[&quot;Cost with the rule&quot;,&quot;6.91&quot;],[&quot;Cost with the best schedule&quot;,&quot;5.25&quot;],[&quot;The search saves&quot;,&quot;1.66&quot;]]},{&quot;frame&quot;:&quot;re14-capacity.f06&quot;,&quot;value&quot;:&quot;27.3 kWh&quot;,&quot;alt&quot;:&quot;With a usable capacity of 27.3 kWh the day costs 6.03 with the rule and 4.44 with the best schedule: the search saves 1.59.&quot;,&quot;readouts&quot;:[[&quot;Cost with the rule&quot;,&quot;6.03&quot;],[&quot;Cost with the best schedule&quot;,&quot;4.44&quot;],[&quot;The search saves&quot;,&quot;1.59&quot;]]},{&quot;frame&quot;:&quot;re14-capacity.f07&quot;,&quot;value&quot;:&quot;32.8 kWh&quot;,&quot;alt&quot;:&quot;With a usable capacity of 32.8 kWh the day costs 6.41 with the rule and 4.39 with the best schedule: the search saves 2.02.&quot;,&quot;readouts&quot;:[[&quot;Cost with the rule&quot;,&quot;6.41&quot;],[&quot;Cost with the best schedule&quot;,&quot;4.39&quot;],[&quot;The search saves&quot;,&quot;2.02&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re14-capacity.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re14-capacity.svg" alt="A plot of the state of charge over the day with the band of the peak hours: the curve of the rule and the curve of the best schedule for one usable capacity of the battery" loading="lazy"></picture></figure>

*Figure 4. The rule and the best schedule for one usable capacity of the battery. On the AIPE website the capacity can be changed.*

The search works backwards. Put the state of charge on a grid of levels, here 81 of them. For the last step the cost of every level is known: only the one that ends at the state of charge of midnight is allowed. For every earlier step $$k$$ and level $$s$$, the cheapest way to the end is then the cheapest choice of the next level $$s'$$:

$$
J_k(s) = \min_{s'} \left[ c_k(s, s') + J_{k+1}(s') \right]
$$

Here $$c_k(s, s')$$ is the bill of that one step. A few lines of [Python for engineering calculations](/academy/foundations/python-for-engineering-calculations/) fill the table from the end to the beginning, and the schedule is read off from the beginning to the end.

The best schedule discharges 16.3 kWh in the peak hours. After them it takes 8.7 kWh at the DC bus from the network at the low price, to end the day where it began. For that the inverter must work backwards, as a rectifier, which the rule never asked of it.

That last charge is forced by the condition on the end of the day, not earned. Energy bought at the low price to be used in hours of the same price only loses the round trip.

The price of the peak hours matters less than one might think. With a peak price of 0.15, the price of the other hours, the search saves 0.03 over the rule; at 0.60 the schedule is the same as at 0.30 and saves 4.13. The schedule changes only between 0.15 and 0.20.

## What a forecast is worth

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re14-forecast.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re14-forecast.svg" alt="Three horizontal bars of the cost of the day with a cloud: the rule, the plan made for a clear day, and the plan made for the cloud, each shorter than the one before" loading="lazy"></picture></figure>

*Figure 5. The day with its cloud, run in three ways.*

The search knew the whole day in advance. A real plant has a forecast instead, and the forecast can be wrong. On the day with the cloud, the plan made for a clear day costs 7.29 and the plan made for the cloud 6.84.

The first number belongs to one plan of many: on the clear day several schedules cost the same, the search returns the one that moves the battery least, and another of them would fare a little better under the cloud.

The rule needs no forecast at all, and on that day it costs 8.16. So even a plan built on the wrong day beats it here. That is not a law: a forecast that is wrong about the evening, where the money is, can cost more than it saves.

## Worked example

The synthetic day of the course plant under the made-up tariff. Every value is assumed.

1. Import costs 0.30 per kWh from 17 h to 21 h and 0.15 otherwise. Export earns 0.05.
2. Without a battery the day costs 10.40.
3. With the rule it costs 7.85.
4. The best schedule that ends the day at half charge costs 6.53: the search saves 1.32 over the rule.
5. It does so by discharging 16.3 kWh in the peak hours, where the rule discharges 6.8 kWh.
6. Had the day been planned as clear and brought the cloud, the wrong forecast would have cost 0.45.

These are results of a model with assumed parameters, not a measurement.

## Try it

```sh
python labs/renewable-energy/re_dispatch.py
python labs/renewable-energy/re_dispatch.py --peak-price 0.60
python labs/renewable-energy/re_dispatch.py --peak-price 0.15
```

The script needs only Python. It takes the plant, the day and the tariff from `plant_design.py`.

Predict first: the peak price is lowered until it equals the price of the other hours. Does the best schedule still charge from the network?

## Check yourself

1. In one hour a site imports 3 kWh at 0.30 per kWh; in another it exports 2 kWh at 0.05. What do the two hours cost together?
2. A battery returns 90 % of the energy it is charged with. Energy is bought at 0.15 per kWh to be used later. What does a kWh that comes back out cost?
3. With the numbers of question 2, above which price of the later hour does charging from the network pay?
4. A search has 96 steps and 81 levels, and tries every next level from every level. How many single-step bills does it compute at most?
5. Why must the search run backwards from the end of the day?

<details markdown="1"><summary>Answers</summary>

1. 3 × 0.30 − 2 × 0.05 = 0.80.
2. 0.15 / 0.9 = 0.167 per kWh.
3. Above 0.167 per kWh.
4. 96 × 81 × 81 = 629 856. The current limit of the battery rules most of them out.
5. Whether a choice is good depends on what can still follow it. At the end nothing follows, so the cost there is known; each earlier step then needs only the step after it.

</details>

## Where AIPE uses this

No AIPE tool schedules a battery yet; the lab is the reference for these numbers. It builds on the lab of the previous lesson, and the plant and the tariff stand once in [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py).

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 15.031J — Energy Decisions, Markets, and Policies (Spring 2012), https://ocw.mit.edu/courses/15-031j-energy-decisions-markets-and-policies-spring-2012/
- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [A hybrid plant: array, turbine and battery on one DC bus](/academy/renewable-energy/pv-storage-hybrid-system/). Next: [A design study: sizing array, battery and inverter for a site](/academy/renewable-energy/renewable-system-design-study/).
