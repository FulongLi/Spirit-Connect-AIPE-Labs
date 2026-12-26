---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/losses-and-thermal/loss-breakdown-and-efficiency-curves.md
concept: loss-breakdown-and-efficiency-curves
covers: []
domain: power-electronics
en_url: /academy/power-electronics/loss-breakdown-and-efficiency-curves/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/loss_budget.py
labs:
- labs/power-electronics/loss_budget.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.losses
next_links:
- title: Thermal networks and heat-sink selection
  url: /academy/power-electronics/thermal-networks-and-heatsink-selection/
permalink: /academy/power-electronics/loss-breakdown-and-efficiency-curves/
prerequisite_links:
- title: Estimating conduction and switching loss
  url: /academy/power-electronics/conduction-and-switching-loss-estimation/
render_with_liquid: false
source_path: curriculum/power-electronics/losses-and-thermal/loss-breakdown-and-efficiency-curves.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 6aeafc38cadfbb028ed5bb61ed9775b593a38365794f84779d6525667b7f92ca
title: Loss budget and the efficiency curve
track: losses-and-thermal
translation_status: original
translations:
  en: /academy/power-electronics/loss-breakdown-and-efficiency-curves/
  zh: /academy/power-electronics/loss-breakdown-and-efficiency-curves-zh/
zh_url: /academy/power-electronics/loss-breakdown-and-efficiency-curves-zh/
---

<p class="academy-lesson-position">Lesson 2 of 2 · Switching losses and efficiency</p>

Six switch positions are not the whole inverter. This lesson adds up every loss, sorts the sum by how it follows the load, and reads the efficiency curve from that.

## What you will be able to do

- Build the loss budget of a converter part by part.
- Sort losses into constant, proportional and square-law parts and find the load of best efficiency.
- Compute a weighted efficiency and say what a design change does to it.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t2-budget.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t2-budget.svg" alt="Loss of the 10 kW inverter by part at rated power: the switches lose 60.6 W of 95.7 W, the inductors 25.4 W, control and auxiliary supply 8 W" loading="lazy"></picture></figure>

*Figure 1. Loss budget of the 10 kW inverter at rated power.*

## Three kinds of loss

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t2-three-kinds.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t2-three-kinds.svg" alt="Loss against load as three stacked parts: a constant 22.0 W, a part in proportion to the load and a part that grows with its square" loading="lazy"></picture></figure>

*Figure 2. The same budget against load, sorted by how each part follows the load.*

Sorted by cause, a budget is a long list. Sorted by how each part follows the load $$x$$, the output as a share of the rated power $$P_r$$ at fixed voltage and power factor, it has three terms:

$$
P_{loss}(x) = a + b\,x + c\,x^2
$$

The constant part holds the control supply, the gate drivers, the core loss and the switching loss that remains at no current. The proportional part comes from knee voltages and from the switching energy that grows with the current. Every resistance gives a square-law part: channels, windings, capacitors.

## The efficiency curve

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;t2-efficiency-curve&quot;,&quot;id&quot;:&quot;load&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Load&quot;,&quot;default&quot;:9,&quot;steps&quot;:[{&quot;frame&quot;:&quot;t2-efficiency-curve.f01&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;At 10 percent load the efficiency is 97.69 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 0.6 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;97.69 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;0.6 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f02&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;At 20 percent load the efficiency is 98.68 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 2.5 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;98.68 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;2.5 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f03&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;At 30 percent load the efficiency is 98.98 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 5.7 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;98.98 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;5.7 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f04&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;At 40 percent load the efficiency is 99.10 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 10.1 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;99.10 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;10.1 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f05&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;At 50 percent load the efficiency is 99.14 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 15.7 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;99.14 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;15.7 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f06&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;At 60 percent load the efficiency is 99.16 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 22.6 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;99.16 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;22.6 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f07&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;At 70 percent load the efficiency is 99.14 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 30.8 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;99.14 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;30.8 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f08&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;At 80 percent load the efficiency is 99.12 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 40.2 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;99.12 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;40.2 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve.f09&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;At 90 percent load the efficiency is 99.09 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 50.9 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;99.09 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;50.9 W&quot;]]},{&quot;frame&quot;:&quot;t2-efficiency-curve&quot;,&quot;value&quot;:&quot;100 %&quot;,&quot;alt&quot;:&quot;At 100 percent load the efficiency is 99.05 percent. The constant loss is 22.0 W and the loss that grows with the square of the load is 62.8 W. The best efficiency, 99.16 percent, lies at 59 percent load.&quot;,&quot;readouts&quot;:[[&quot;Efficiency&quot;,&quot;99.05 %&quot;],[&quot;Constant loss&quot;,&quot;22.0 W&quot;],[&quot;Square-law loss&quot;,&quot;62.8 W&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t2-efficiency-curve.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t2-efficiency-curve.svg" alt="Efficiency against load: a steep rise at light load, a flat maximum of 99.16 percent at 59 percent load and a slow fall to 99.05 percent at rated power" loading="lazy"></picture></figure>

*Figure 3. Efficiency of the inverter against load. On the AIPE website the load can be changed.*

Efficiency compares the loss with the power $$P_{out}$$ delivered to the AC side:

$$
\eta = \frac{P_{out}}{P_{out} + P_{loss}}
$$

At light load the constant loss is divided by a small output and the efficiency collapses. At heavy load the square-law part takes over and the curve bends down gently. Between them lies a flat maximum.

## Where the peak lies

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t2-peak-condition.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t2-peak-condition.svg" alt="Loss as a percentage of the output power against load: the constant part falls, the square-law part rises, and they cross at 59 percent load where the total is smallest" loading="lazy"></picture></figure>

*Figure 4. Loss relative to output power: the constant part, the square-law part and the total.*

Divided by the output $$x P_r$$, the loss is $$(a/x + b + c\,x)/P_r$$. It is smallest where the falling term equals the rising one:

$$
x_{peak} = \sqrt{a/c}
$$

The proportional part $$b$$ lowers the whole curve and does not move the peak. A designer moves the peak by trading constant loss against resistance.

## One number for many loads

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t2-weighted.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t2-weighted.svg" alt="Six bars for the load points of the European weighting, with the efficiency at each point; the weighted sum is 98.86 percent" loading="lazy"></picture></figure>

*Figure 5. Weights of the European efficiency and the efficiency at each load point.*

A converter that spends its life at part load is poorly described by its efficiency at rated power. A weighted efficiency adds the efficiencies at several loads $$x_k$$ with weights $$g_k$$ that describe the use:

$$
\eta_w = \sum_k g_k\,\eta(x_k)
$$

The European weighting for solar inverters puts 48 % of the weight at half load and 20 % at full load. Another application needs other weights; the method stays.

## Design choices move the curve

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t2-variants.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t2-variants.svg" alt="Three efficiency curves: this design, the same with twice the switching frequency, which lies lower everywhere, and with two devices in parallel, which is better at high load and worse at light load" loading="lazy"></picture></figure>

*Figure 6. Efficiency for three variants of the inverter.*

Twice the switching frequency adds switching loss at every load and lowers the whole curve; what it buys, a smaller filter, is not in this picture. Two devices in parallel per position halve the resistance, but twice the output capacitance is switched. That is less square-law loss and more constant loss, and the peak moves to a higher load.

Whether the change pays depends on where the converter works. The weighted efficiency decides.

## Worked example

The inverter at rated power, with the loss of its switches from the lesson before, taken hot. Winding and capacitor resistance, core loss, driver and auxiliary power are **assumed**; `python labs/power-electronics/loss_budget.py --help` states them.

1. Switches: 6 × 10.105 W = 60.6 W.
2. The rest: windings, cores, DC-link capacitor, gate drivers and the auxiliary supply. The lab prints each.
3. Total: 95.7 W, so the efficiency is $$P_{out}/(P_{out} + P_{loss})$$ = 99.05 %.
4. Sorted by how each part follows the load: $$a$$ = 22.0 W, $$b$$ = 10.9 W and $$c$$ = 62.8 W at rated power.
5. Peak: $$\sqrt{a/c}$$ puts it at 59 % load, with 99.16 %. Constant and square-law loss are equal there.
6. Weighted over six load points: 98.86 %.
7. Twice the switching frequency: 113.2 W at rated power and 98.88 %. Two devices in parallel: 75.7 W.

Model results with assumed figures, not measurements. Every load uses the hot on-resistance, the current ripple is left out, and the same inductor serves both switching frequencies.

The light-load end is the least certain. Below about 2.2 A both positions of a leg switch hard, which the model leaves out, so the efficiencies at the lowest loads are too high.

## Try it

```sh
python labs/power-electronics/loss_budget.py
python labs/power-electronics/loss_budget.py --load 0.5
python labs/power-electronics/loss_budget.py --f-sw 20100
python labs/power-electronics/loss_budget.py --parallel 2
```

The script needs only Python. Predict first: at half load, which parts of the budget stay exactly as they are?

## Check yourself

1. A converter has a constant loss of 30 W and a square-law loss of 120 W at rated power, and no proportional part. At which load is its efficiency best?
2. The converter of question 1 is rated 5 kW. What is its efficiency at that load?
3. A change lowers the proportional part $$b$$ and nothing else. What happens to the load of best efficiency?
4. A use is described by a weight of 0.7 at 30 % load, where the efficiency is 96 %, and 0.3 at full load, where it is 98 %. What is the weighted efficiency?
5. Two devices in parallel per position: which of $$a$$, $$b$$ and $$c$$ rise, and which fall?

<details markdown="1"><summary>Answers</summary>

1. √(30/120) = 0.5: at half load.
2. Loss 30 W + 120 W × 0.25 = 60 W at 2500 W output: 2500/2560 = 97.66 %.
3. It stays where it is. The curve is higher at every load.
4. 0.7 × 96 % + 0.3 × 98 % = 96.6 %.
5. $$c$$ falls, because the resistance halves. $$a$$ rises, because twice the capacitance and twice the gate charge are switched. $$b$$ stays about the same, since the two devices share the current.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/component-stress.md) computes the currents each part carries at an operating point, and the [AIPE Semiconductor Database](https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/loss-evaluation.md) turns those of the switches into loss, as in the lesson before. No AIPE tool assembles the whole budget with magnetic parts, capacitors and auxiliaries yet. This lab does it with assumed figures for all of those; a model of core loss is the subject of [Core loss and winding loss](/academy/power-electronics/core-loss-and-winding-loss/).

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapters on steady-state equivalent circuits, losses and efficiency.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: losses of semiconductors and passive components.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Estimating conduction and switching loss](/academy/power-electronics/conduction-and-switching-loss-estimation/). Next: [Thermal networks and heat-sink selection](/academy/power-electronics/thermal-networks-and-heatsink-selection/).
