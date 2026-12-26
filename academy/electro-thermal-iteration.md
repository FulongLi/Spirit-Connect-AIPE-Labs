---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/losses-and-thermal/electro-thermal-iteration.md
concept: electro-thermal-iteration
covers: []
domain: power-electronics
en_url: /academy/power-electronics/electro-thermal-iteration/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/thermal_electro.py
labs:
- labs/power-electronics/thermal_electro.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.thermal
next_links:
- title: Cooling surface-mount devices through the board
  url: /academy/power-electronics/pcb-cooling-of-surface-mount-devices/
permalink: /academy/power-electronics/electro-thermal-iteration/
prerequisite_links:
- title: Transient thermal design
  url: /academy/power-electronics/transient-thermal-design/
render_with_liquid: false
source_path: curriculum/power-electronics/losses-and-thermal/electro-thermal-iteration.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: abb1c3c5e7f2b354617d5069fcb5da43939dfeac1d25ca92bbd4a168cae85f45
title: Electro-thermal iteration
track: losses-and-thermal
translation_status: original
translations:
  en: /academy/power-electronics/electro-thermal-iteration/
  zh: /academy/power-electronics/electro-thermal-iteration-zh/
zh_url: /academy/power-electronics/electro-thermal-iteration-zh/
---

<p class="academy-lesson-position">Lesson 3 of 3 · Thermal management</p>

Loss heats the junction, and a hotter junction loses more. The loss calculation and the thermal calculation must therefore agree with each other, and this lesson makes them.

## What you will be able to do

- Find the operating point where loss and cooling agree, by iteration.
- Say when a loss taken at a fixed temperature is good enough, and which way it errs.
- Recognise the condition for thermal runaway.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t5-intersection.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t5-intersection.svg" alt="Power against junction temperature: the loss of the device rises gently, the heat removed by the cooling path rises steeply from 40 degrees, and the two cross at 113.2 degrees and 9.21 W" loading="lazy"></picture></figure>

*Figure 1. Loss of one device and heat removed by its cooling path against junction temperature.*

## A loop

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t5-loop.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t5-loop.svg" alt="Two boxes in a ring: the loss model turns current and temperature into a loss of 9.21 W, and the thermal network turns the loss into a junction temperature of 113.2 degrees, which goes back to the loss model" loading="lazy"></picture></figure>

*Figure 2. The electro-thermal loop.*

The loss model needs the junction temperature, and the thermal network needs the loss:

$$
P = P_{loss}(T_j), \qquad T_j = T_a + R_{th}\,P
$$

Here $$R_{th}$$ is the rise of the junction per watt in the device, with a shared heat sink counted for all devices on it. Neither equation can be evaluated first. The operating point is the pair that satisfies both, the crossing in Figure 1.

## Going round the loop

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;t5-iteration&quot;,&quot;id&quot;:&quot;sink-resistance&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Thermal resistance of the heat sink&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;t5-iteration.f01&quot;,&quot;value&quot;:&quot;0.6 K/W&quot;,&quot;alt&quot;:&quot;With a heat sink of 0.6 K/W the junction temperature settles at 77.3 degrees Celsius. It is within one kelvin of that after 2 passes; the loop gain is 0.06.&quot;,&quot;readouts&quot;:[[&quot;Junction temperature&quot;,&quot;settles at 77.3 °C&quot;],[&quot;Within one kelvin after&quot;,&quot;2 passes&quot;],[&quot;Loop gain&quot;,&quot;0.06&quot;]]},{&quot;frame&quot;:&quot;t5-iteration.f02&quot;,&quot;value&quot;:&quot;0.9 K/W&quot;,&quot;alt&quot;:&quot;With a heat sink of 0.9 K/W the junction temperature settles at 94.4 degrees Celsius. It is within one kelvin of that after 2 passes; the loop gain is 0.11.&quot;,&quot;readouts&quot;:[[&quot;Junction temperature&quot;,&quot;settles at 94.4 °C&quot;],[&quot;Within one kelvin after&quot;,&quot;2 passes&quot;],[&quot;Loop gain&quot;,&quot;0.11&quot;]]},{&quot;frame&quot;:&quot;t5-iteration&quot;,&quot;value&quot;:&quot;1.2 K/W&quot;,&quot;alt&quot;:&quot;With a heat sink of 1.2 K/W the junction temperature settles at 113.2 degrees Celsius. It is within one kelvin of that after 3 passes; the loop gain is 0.17.&quot;,&quot;readouts&quot;:[[&quot;Junction temperature&quot;,&quot;settles at 113.2 °C&quot;],[&quot;Within one kelvin after&quot;,&quot;3 passes&quot;],[&quot;Loop gain&quot;,&quot;0.17&quot;]]},{&quot;frame&quot;:&quot;t5-iteration.f04&quot;,&quot;value&quot;:&quot;1.5 K/W&quot;,&quot;alt&quot;:&quot;With a heat sink of 1.5 K/W the junction temperature settles at 134.6 degrees Celsius. It is within one kelvin of that after 3 passes; the loop gain is 0.24.&quot;,&quot;readouts&quot;:[[&quot;Junction temperature&quot;,&quot;settles at 134.6 °C&quot;],[&quot;Within one kelvin after&quot;,&quot;3 passes&quot;],[&quot;Loop gain&quot;,&quot;0.24&quot;]]},{&quot;frame&quot;:&quot;t5-iteration.f05&quot;,&quot;value&quot;:&quot;1.8 K/W&quot;,&quot;alt&quot;:&quot;With a heat sink of 1.8 K/W the junction temperature settles at 160.0 degrees Celsius. It is within one kelvin of that after 4 passes; the loop gain is 0.34.&quot;,&quot;readouts&quot;:[[&quot;Junction temperature&quot;,&quot;settles at 160.0 °C&quot;],[&quot;Within one kelvin after&quot;,&quot;4 passes&quot;],[&quot;Loop gain&quot;,&quot;0.34&quot;]]},{&quot;frame&quot;:&quot;t5-iteration.f06&quot;,&quot;value&quot;:&quot;2.1 K/W&quot;,&quot;alt&quot;:&quot;With a heat sink of 2.1 K/W the junction temperature settles at 193.0 degrees Celsius. It is within one kelvin of that after 6 passes; the loop gain is 0.47. That is above the device limit of 175 degrees, where the model is only a sketch.&quot;,&quot;readouts&quot;:[[&quot;Junction temperature&quot;,&quot;settles at 193.0 °C&quot;],[&quot;Within one kelvin after&quot;,&quot;6 passes&quot;],[&quot;Loop gain&quot;,&quot;0.47&quot;]]},{&quot;frame&quot;:&quot;t5-iteration.f07&quot;,&quot;value&quot;:&quot;2.7 K/W&quot;,&quot;alt&quot;:&quot;With a heat sink of 2.7 K/W the iteration does not settle. After the first pass the junction is at 178.2 degrees Celsius, above the device limit of 175 degrees; then the line leaves the scale. No operating point is left: thermal runaway.&quot;,&quot;readouts&quot;:[[&quot;Junction temperature&quot;,&quot;does not settle&quot;],[&quot;Within one kelvin after&quot;,&quot;never&quot;],[&quot;Loop gain&quot;,&quot;no operating point&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t5-iteration.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t5-iteration.svg" alt="Junction temperature after each pass round the loop, starting at 40 degrees: 104.8, 111.9, 113.0 and 113.2 degrees, closing in on 113.2" loading="lazy"></picture></figure>

*Figure 3. Junction temperature after each pass, starting from the ambient temperature. On the AIPE website the thermal resistance of the heat sink can be changed.*

The simplest method starts with a guess, computes the loss, then the temperature, and repeats:

$$
T_{k+1} = T_a + R_{th}\,P_{loss}(T_k)
$$

Each pass multiplies the error by the loop gain

$$
g = R_{th}\,\frac{\mathrm{d}P_{loss}}{\mathrm{d}T_j}
$$

With a gain well below one, three or four passes are enough.

## What a fixed loss gets wrong

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t5-pessimism.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t5-pessimism.svg" alt="Junction temperature computed three ways: 104.1 degrees with the loss taken at 25 degrees, 113.2 degrees with the loop closed, and 120.3 degrees with the loss taken at 150 degrees" loading="lazy"></picture></figure>

*Figure 4. Junction temperature with a fixed loss and with the loop closed.*

The earlier lessons took the loss at the design limit of 150 °C. As long as the result stays below 150 °C that is safe, since the real junction is cooler and loses less; a result above 150 °C is too low. Taking the loss at 25 °C always errs low and is not safe.

At the limit itself the two methods agree. A heat sink sized for the limit with the loss at the limit is therefore sized correctly.

## Runaway

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t5-runaway.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t5-runaway.svg" alt="The straight line of the cooling path and three loss curves of a device with steep on-resistance: one crosses the line, one only touches it far above the device limit, one lies above it everywhere" loading="lazy"></picture></figure>

*Figure 5. Loss curves of a device with a steep on-resistance at three loads, against the same cooling line.*

The cooling line has the slope $$1/R_{th}$$. A crossing at which the loss curve is the steeper of the two has a gain above one and is unstable. If the loss curve lies above the line everywhere, no operating point exists and the temperature climbs until something fails.

A steep on-resistance, a weak heat sink and a high current together are the case to watch. In temperature the junction limit is passed long before the curves part, but in load the margin is small. The practical sign is a temperature that rises faster and faster with load.

## How far the load can go

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t5-limits.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t5-limits.svg" alt="Junction temperature against load with the loop closed for two devices: the representative one reaches 150 degrees at 120 percent load, the one with steeper on-resistance at 103 percent" loading="lazy"></picture></figure>

*Figure 6. Junction temperature against load with the loop closed.*

With the loop closed, each load has its own junction temperature, and the curve bends upwards as the gain grows. The load at which it meets the limit is the rating of the design at that ambient temperature. That one point needs no iteration, because there the loss at the limit temperature is the right one.

## Worked example

Six of the representative devices on the cooling path and in the ambient of the two lessons before. Device and cooling figures are **assumed**.

1. Rise of the junction per watt in each device, all six losing the same: 7.95 K/W, the chain seen from one device.
2. Starting from the ambient temperature, the first pass gives 104.8 °C and the fourth 113.2 °C. The third is already within one kelvin of the end.
3. Operating point: 113.2 °C and 9.21 W per device. The loop gain there is 0.17.
4. The loss at 150 °C, 10.105 W, gives 120.3 °C: 7.1 K too high. The loss at 25 °C errs to the other side, by about 9 K.
5. With the loop closed, the junction reaches 150 °C at 120 % load.
6. A device whose on-resistance doubles by 150 °C, on the same cooling path: 140.1 °C at rated load, with a loop gain of 0.46. It has no operating point beyond 113 % load.

Model results with assumed figures, not measurements. Beyond the loads and temperatures at which the loss model was checked against the circuit model, the runaway figures show the mechanism and are not a rating.

## Try it

```sh
python labs/power-electronics/thermal_electro.py
python labs/power-electronics/thermal_electro.py --steep
python labs/power-electronics/thermal_electro.py --steep --load 1.2
```

The script needs only Python; with the optional AIPE tools installed it also compares its junction temperature with theirs. The third command is refused: at that load the steep device has no operating point, and the script says so. Predict first: is the loop gain of the steep device above or below the 0.17 of the representative one?

## Check yourself

1. A device loses 20 W at a junction temperature of 25 °C and 0.1 W more for every kelvin above that. Its thermal resistance from junction to ambient is 2 K/W, and the ambient is at 25 °C. What is the operating point?
2. What is the loop gain in question 1?
3. What junction temperature does the loss at 25 °C give in question 1, and how wrong is it?
4. At which thermal resistance does the device of question 1 lose its operating point?
5. Why is the loss at the limit temperature good for checking the limit but not for finding the real temperature?

<details markdown="1"><summary>Answers</summary>

1. The rise $$\Delta T$$ satisfies $$\Delta T = 2\,(20 + 0.1\,\Delta T)$$, so it is 40/0.8 = 50 K: 75 °C and 25 W.
2. 2 K/W × 0.1 W/K = 0.2.
3. 25 °C + 2 K/W × 20 W = 65 °C, which is 10 K too low.
4. At 10 K/W the gain is one: the loss curve is as steep as the cooling line and never meets it.
5. If the junction is below the limit, the real loss is smaller than assumed, so the result is too high but safe. It equals the real temperature only when the junction sits exactly at the limit.

</details>

## Where AIPE uses this

[AIPE Thermal Design](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/v0.3.2/docs/models.md) closes this loop in its system evaluation: the loss of a device may be given as a function of junction temperature. With it installed, the lab hands it the same loss function and network and prints both junction temperatures; they agree within the tool's convergence tolerance of 0.01 K.

The loss function here belongs to the representative device of this module. For a recorded device it would come from the AIPE Semiconductor Database, as in the lesson on [loss estimation](/academy/power-electronics/conduction-and-switching-loss-estimation/).

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on component temperature control and heat sinks.
- J. G. Kassakian, D. J. Perreault, G. C. Verghese and M. F. Schlecht, *Principles of Power Electronics*, 2nd edition, Cambridge University Press, 2023: the chapter on thermal modelling and heat sinking.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Transient thermal design](/academy/power-electronics/transient-thermal-design/). Next: [Cooling surface-mount devices through the board](/academy/power-electronics/pcb-cooling-of-surface-mount-devices/).
