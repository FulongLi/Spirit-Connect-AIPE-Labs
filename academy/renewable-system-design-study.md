---
academic_references:
- mit-22-081j-2010
- mit-15-031j-2012
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/renewable-system-design-study.md
concept: renewable-system-design-study
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/renewable-system-design-study/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_design_study.py
labs:
- labs/renewable-energy/re_design_study.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.system-design
next_links: []
permalink: /academy/renewable-energy/renewable-system-design-study/
prerequisite_links:
- title: 'Energy management: a rule, and something better than a rule'
  url: /academy/renewable-energy/rule-based-and-optimal-dispatch/
- title: 'Voltage rise and hosting capacity: how much a feeder can take'
  url: /academy/renewable-energy/hosting-capacity-and-voltage-rise/
- title: From specification to design review
  url: /academy/power-electronics/converter-specification-to-design-review/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/renewable-system-design-study.md
source_revision: 3e7d2ce374f51a185b99087f741dae169391d450
source_sha256: d43a2edb53ff56288241b9bfbebed1171a1724ca6b2c7f489a087de2547145bd
title: 'A design study: sizing array, battery and inverter for a site'
track: grid-integration-and-systems
translation_status: original
translations:
  en: /academy/renewable-energy/renewable-system-design-study/
  zh: /academy/renewable-energy/renewable-system-design-study-zh/
zh_url: /academy/renewable-energy/renewable-system-design-study-zh/
---

> Module: `re.system-design` · Renewable energy system design, lesson 1 · Level: undergraduate · Suggested time: 55 minutes · Lab: `labs/renewable-energy/re_design_study.py`

The plant of this course was given: two strings, one battery, one inverter. A designer is given a site instead, and must decide how many strings, how large a battery and which inverter. This lesson makes those decisions for the site of the course, and writes them down so that they can be checked.

## What you will be able to do

- Turn a load profile and a resource into requirements: energy, peak power and a share to be covered.
- Size array, battery and inverter by sweeping them and reading where more adds little, by self-sufficiency and by the cost of the day.
- Check the design against the limits met in the course, and write it as a table of requirement, value, margin and evidence.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-table.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-table.svg" alt="Four horizontal bars, one for each limit of the design: the cold open-circuit voltage of the string, the largest power of the inverter, the largest battery current and the voltage rise at the connection point, each with its value, its limit and its margin" loading="lazy"></picture></figure>

*Figure 1. The design of the course plant against four limits met in the course.*

A design is finished when every requirement has a value, a limit and a margin, and when each value points to the calculation it came from. That is the table of [From specification to design review](/academy/power-electronics/converter-specification-to-design-review/), now for a plant instead of a converter.

With the value $$x$$ and its limit $$x_{max}$$, the margin is

$$
m = 1 - \frac{x}{x_{max}}
$$

The smallest margin shows where the design is tight. Here it is the voltage of the cold string against the DC bus. Every parameter is assumed.

## From a site to requirements

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-day.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-day.svg" alt="A plot over the day of the load and of three curves of generation, for one, two and three strings beside the turbine: the load peaks in the evening, the generation at midday" loading="lazy"></picture></figure>

*Figure 2. The load of the site and what array and turbine offer, for three sizes of the array.*

A site is a load and a resource. The load of this day is 101.2 kWh with a peak of 9.4 kW. The peak of the load sizes the connection, the energy sizes array and battery, and the peak of the generation sizes the inverter.

The resource is 26.5 kWh a string and 24.1 kWh of wind. With two strings the plant generates three quarters of what the load takes, but not when the load takes it. How much of the load it covers itself, the self-sufficiency of [A hybrid plant: array, turbine and battery on one DC bus](/academy/renewable-energy/pv-storage-hybrid-system/), is the share the design is judged by.

## Sweeping the battery

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re15-sweep&quot;,&quot;id&quot;:&quot;battery-capacity&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Capacity of the battery&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re15-sweep.f01&quot;,&quot;value&quot;:&quot;0 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 0 kWh the self-sufficiency of the day is 42.3 % with 1 string, 47.2 % with 2 strings and 50.1 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;42.3 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;47.2 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;50.1 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f02&quot;,&quot;value&quot;:&quot;4 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 4 kWh the self-sufficiency of the day is 45.4 % with 1 string, 50.3 % with 2 strings and 53.2 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;45.4 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;50.3 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;53.2 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f03&quot;,&quot;value&quot;:&quot;8 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 8 kWh the self-sufficiency of the day is 48.5 % with 1 string, 53.4 % with 2 strings and 56.3 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;48.5 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;53.4 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;56.3 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f04&quot;,&quot;value&quot;:&quot;12 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 12 kWh the self-sufficiency of the day is 49.0 % with 1 string, 56.5 % with 2 strings and 59.4 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.0 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;56.5 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;59.4 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f05&quot;,&quot;value&quot;:&quot;16 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 16 kWh the self-sufficiency of the day is 49.0 % with 1 string, 59.6 % with 2 strings and 62.5 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.0 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;59.6 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;62.5 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep&quot;,&quot;value&quot;:&quot;20 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 20 kWh the self-sufficiency of the day is 49.0 % with 1 string, 62.7 % with 2 strings and 65.6 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.0 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;62.7 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;65.6 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f07&quot;,&quot;value&quot;:&quot;24 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 24 kWh the self-sufficiency of the day is 49.1 % with 1 string, 65.9 % with 2 strings and 68.8 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.1 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;65.9 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;68.8 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f08&quot;,&quot;value&quot;:&quot;28 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 28 kWh the self-sufficiency of the day is 49.1 % with 1 string, 69.0 % with 2 strings and 71.9 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.1 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;69.0 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;71.9 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f09&quot;,&quot;value&quot;:&quot;32 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 32 kWh the self-sufficiency of the day is 49.1 % with 1 string, 72.1 % with 2 strings and 75.0 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.1 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;72.1 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;75.0 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f10&quot;,&quot;value&quot;:&quot;36 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 36 kWh the self-sufficiency of the day is 49.1 % with 1 string, 73.6 % with 2 strings and 78.2 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.1 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;73.6 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;78.2 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f11&quot;,&quot;value&quot;:&quot;40 kWh&quot;,&quot;alt&quot;:&quot;With a battery of 40 kWh the self-sufficiency of the day is 49.1 % with 1 string, 73.7 % with 2 strings and 81.3 % with 3 strings.&quot;,&quot;readouts&quot;:[[&quot;Self-sufficiency, 1 string&quot;,&quot;49.1 %&quot;],[&quot;Self-sufficiency, 2 strings&quot;,&quot;73.7 %&quot;],[&quot;Self-sufficiency, 3 strings&quot;,&quot;81.3 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-sweep.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-sweep.svg" alt="A plot of the self-sufficiency of the day against the capacity of the battery, with one curve each for one, two and three strings: the first flattens early, the second late, the third not at all" loading="lazy"></picture></figure>

*Figure 3. Self-sufficiency against the capacity of the battery. On the AIPE website the capacity can be changed.*

A sweep changes one quantity and repeats the whole calculation. Here the capacity of the battery goes from nothing to 40 kWh, and each design runs the day until it ends where it began.

Each curve rises in a straight line and then bends. The bend is where the surplus runs out: with one string near 9 kWh, with two strings near 34 kWh. A battery beyond the bend stores nothing more, because there is nothing more to store.

The design of the course, 20.5 kWh on two strings, sits on the straight part. It reaches 63.1 %.

## The cost of the day

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-cost.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-cost.svg" alt="A plot of the cost of the day against the capacity of the battery for one, two and three strings: three falling curves, of which the one for two strings turns up again near the right end" loading="lazy"></picture></figure>

*Figure 4. The cost of the day under the tariff, against the capacity of the battery.*

Under the tariff of [Energy management: a rule, and something better than a rule](/academy/renewable-energy/rule-based-and-optimal-dispatch/) the bill falls while the battery still finds a surplus. Past the bend it turns up again: with two strings the day costs least at 34 kWh.

A larger battery is emptied further in the cheap hours of the night by the rule, and the same surplus must then refill it. The tariff is made up, in no currency.

The study cannot say what is worth buying. For that it would need the price of a module, a cell and an inverter, and none is assumed here. What it can say is where more adds little.

## Array or battery

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-options.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-options.svg" alt="Four horizontal bars of self-sufficiency: the design, the design with a third string, the design with twice the battery, and the design with both" loading="lazy"></picture></figure>

*Figure 5. The design and three larger ones.*

A third string alone lifts the self-sufficiency to 66.0 %.

The inverter then stands at its rating at midday and 3.4 kWh are not harvested: 10 kW is ample for two strings and tight for three.

Twice the battery alone lifts it to 73.7 %. Both together reach 82.1 %, more than the two gains added.

The reason is the bend. More array moves the bend to the right, and more battery uses the room that this makes.

## Worked example

The course plant on its synthetic day. Every value is assumed.

1. The load takes 101.2 kWh with a peak of 9.4 kW. Two strings and the turbine generate three quarters of that energy.
2. With 2 strings and no battery the self-sufficiency is 47.2 %. With 20.5 kWh it is 63.1 %, and the day costs 7.85.
3. More battery adds little beyond about 34 kWh, where the surplus of two strings is used up.
4. The cold string reaches 749 V against the 800 V of the bus: a margin of 6.4 %.
5. The inverter carries at most 7.90 kW of its 10 kW, and the battery 18.6 A of its 25 A.

These are results of a model with assumed parameters on one synthetic day, not a measurement and not a design for a real site.

## Try it

```sh
python labs/renewable-energy/re_design_study.py
python labs/renewable-energy/re_design_study.py --capacity 32
```

The script needs only Python. It takes the plant, the day and the tariff from `plant_design.py` and runs the labs of the earlier lessons.

Predict first: with one string, does a battery of 40 kWh cover more of the load than one of 8 kWh?

## Check yourself

1. A site uses 90 kWh in a day, and its plant covers 54 kWh of that itself. What is the self-sufficiency?
2. A string may reach 760 V, and the limit is 800 V. What is the margin?
3. A sweep gives 50 %, 56 %, 62 %, 64 % and 64.5 % at five capacities in equal steps. From which of them on does more add little?
4. An inverter rated 10 kW would be offered 12 kW at noon. What happens to the difference, and which lesson computed it?
5. Why is one day not enough to size a real plant?

<details markdown="1"><summary>Answers</summary>

1. 54 / 90 = 60 %.
2. 1 − 760/800 = 5 %.
3. From the third: the gain falls from 6 points a step to 2 and then to half a point.
4. It is clipped: the inverter holds its rating and the array is moved off its maximum power point. The lesson on system architectures computed the energy that this costs.
5. A day says nothing about the dark week in winter, the calm week or the year in which the load grows. A real study runs over years of measured load and resource, and this one has a single synthetic day.

</details>

## Where AIPE uses this

No AIPE tool sizes a plant yet; the lab is the reference for these numbers. It runs the labs of the earlier lessons on a plant whose parameters stand once in [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py).

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 15.031J — Energy Decisions, Markets, and Policies (Spring 2012), https://ocw.mit.edu/courses/15-031j-energy-decisions-markets-and-policies-spring-2012/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Energy management: a rule, and something better than a rule](/academy/renewable-energy/rule-based-and-optimal-dispatch/).
