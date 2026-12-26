---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/losses-and-thermal/pcb-cooling-of-surface-mount-devices.md
concept: pcb-cooling-of-surface-mount-devices
covers: []
domain: power-electronics
en_url: /academy/power-electronics/pcb-cooling-of-surface-mount-devices/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/thermal_board.py
labs:
- labs/power-electronics/thermal_board.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.thermal
next_links:
- title: Averaging and the small-signal model of the buck converter
  url: /academy/power-electronics/averaging-and-the-buck-small-signal-model/
permalink: /academy/power-electronics/pcb-cooling-of-surface-mount-devices/
prerequisite_links:
- title: Thermal networks and heat-sink selection
  url: /academy/power-electronics/thermal-networks-and-heatsink-selection/
render_with_liquid: false
source_path: curriculum/power-electronics/losses-and-thermal/pcb-cooling-of-surface-mount-devices.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 7eeb0f61354361f842dd9f9552155a37832f39c6359c1b277592a704389a4288
title: Cooling surface-mount devices through the board
track: losses-and-thermal
translation_status: original
translations:
  en: /academy/power-electronics/pcb-cooling-of-surface-mount-devices/
  zh: /academy/power-electronics/pcb-cooling-of-surface-mount-devices-zh/
zh_url: /academy/power-electronics/pcb-cooling-of-surface-mount-devices-zh/
---

<p class="academy-lesson-position">Lesson 4 of 4 · Thermal management</p>

A surface-mount switch has no heat sink of its own: the board is its heat sink. This lesson estimates how good a heat sink a board is, and finds the loss above which it is not enough.

## What you will be able to do

- Estimate the junction-to-ambient resistance of a device cooled by the copper of its board.
- Say what copper area and thermal vias gain, and where each stops paying.
- Decide from the loss whether a heat sink is needed.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/board-cooling/t6-cross-section.narrow.svg"><img src="/assets/academy/power-electronics/board-cooling/t6-cross-section.svg" alt="Cross-section of a two-layer board: a device on a thermal pad, copper on both faces, three thermal vias under the pad, and arrows for the heat going sideways in the copper, down through the vias and from both faces into the air" loading="lazy"></picture></figure>

*Figure 1. The heat path of a surface-mount device through a two-layer board: a drawing of the model, not of a product.*

The lesson on [thermal networks](/academy/power-electronics/thermal-networks-and-heatsink-selection/) took each resistance as given. Here the path is the board, and geometry gives its resistances.

Every value is **assumed** and describes no product: a pad 5 mm square, two copper layers of 35 μm on 1.6 mm of laminate, conductivities of 390 and 0.3 W/(m·K), and vias 0.30 mm wide with a wall of 25 μm. The model takes the board as round, with the pad at its centre.

The estimate prepares for the laboratory and does not replace it.

## Two laws give every element

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/board-cooling/t6-shares.narrow.svg"><img src="/assets/academy/power-electronics/board-cooling/t6-shares.svg" alt="Three horizontal bars of temperature rise: 1.2 kelvin from junction to pad, 5.4 kelvin for the spreading in the board and 38.1 kelvin from the board&#x27;s surface to the air" loading="lazy"></picture></figure>

*Figure 2. Where the temperature rise of the buck cell's switch occurs; a model result.*

Heat conducted through a solid of length $$\ell$$ in m, cross-section $$A$$ in m² and conductivity $$k$$ in W/(m·K) meets the resistance

$$
R_{th} = \frac{\ell}{k\,A}
$$

Heat passing from a surface $$A_s$$ in m² to the air meets

$$
R_{th} = \frac{1}{h\,A_s}
$$

where the heat-transfer coefficient $$h$$, in W/(m²·K), stands for convection and radiation together.

The path has three parts in series: junction to pad, spreading from the pad to the mean surface temperature, and surface to air. For the upper switch of the 24 V to 12 V [buck cell](/academy/power-electronics/switching-cells-and-steady-state-balance/), 38.1 K of the 44.7 K rise lie between surface and air. The air is the bottleneck.

## Copper area: the board is a fin

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;t6-area&quot;,&quot;id&quot;:&quot;copper-area&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Copper area per face&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;t6-area.f01&quot;,&quot;value&quot;:&quot;1 cm²&quot;,&quot;alt&quot;:&quot;Copper 1 square centimetres per face: junction to ambient 579.8 kelvin per watt, junction at 388.2 degrees Celsius, above the limit; no device survives this, the model is only arithmetic here; fin efficiency 99 percent.&quot;,&quot;readouts&quot;:[[&quot;Junction to ambient&quot;,&quot;579.8 K/W&quot;],[&quot;Junction temperature&quot;,&quot;388.2 °C, over limit&quot;],[&quot;Fin efficiency&quot;,&quot;99 %&quot;]]},{&quot;frame&quot;:&quot;t6-area.f02&quot;,&quot;value&quot;:&quot;2 cm²&quot;,&quot;alt&quot;:&quot;Copper 2 square centimetres per face: junction to ambient 275.1 kelvin per watt, junction at 205.2 degrees Celsius, above the limit; no device survives this, the model is only arithmetic here; fin efficiency 98 percent.&quot;,&quot;readouts&quot;:[[&quot;Junction to ambient&quot;,&quot;275.1 K/W&quot;],[&quot;Junction temperature&quot;,&quot;205.2 °C, over limit&quot;],[&quot;Fin efficiency&quot;,&quot;98 %&quot;]]},{&quot;frame&quot;:&quot;t6-area.f03&quot;,&quot;value&quot;:&quot;4 cm²&quot;,&quot;alt&quot;:&quot;Copper 4 square centimetres per face: junction to ambient 138.5 kelvin per watt, junction at 123.2 degrees Celsius, within the limit; fin efficiency 95 percent.&quot;,&quot;readouts&quot;:[[&quot;Junction to ambient&quot;,&quot;138.5 K/W&quot;],[&quot;Junction temperature&quot;,&quot;123.2 °C&quot;],[&quot;Fin efficiency&quot;,&quot;95 %&quot;]]},{&quot;frame&quot;:&quot;t6-area&quot;,&quot;value&quot;:&quot;8 cm²&quot;,&quot;alt&quot;:&quot;Copper 8 square centimetres per face: junction to ambient 74.5 kelvin per watt, junction at 84.7 degrees Celsius, within the limit; fin efficiency 88 percent.&quot;,&quot;readouts&quot;:[[&quot;Junction to ambient&quot;,&quot;74.5 K/W&quot;],[&quot;Junction temperature&quot;,&quot;84.7 °C&quot;],[&quot;Fin efficiency&quot;,&quot;88 %&quot;]]},{&quot;frame&quot;:&quot;t6-area.f05&quot;,&quot;value&quot;:&quot;16 cm²&quot;,&quot;alt&quot;:&quot;Copper 16 square centimetres per face: junction to ambient 44.2 kelvin per watt, junction at 66.6 degrees Celsius, within the limit; fin efficiency 75 percent.&quot;,&quot;readouts&quot;:[[&quot;Junction to ambient&quot;,&quot;44.2 K/W&quot;],[&quot;Junction temperature&quot;,&quot;66.6 °C&quot;],[&quot;Fin efficiency&quot;,&quot;75 %&quot;]]},{&quot;frame&quot;:&quot;t6-area.f06&quot;,&quot;value&quot;:&quot;32 cm²&quot;,&quot;alt&quot;:&quot;Copper 32 square centimetres per face: junction to ambient 30.2 kelvin per watt, junction at 58.1 degrees Celsius, within the limit; fin efficiency 56 percent.&quot;,&quot;readouts&quot;:[[&quot;Junction to ambient&quot;,&quot;30.2 K/W&quot;],[&quot;Junction temperature&quot;,&quot;58.1 °C&quot;],[&quot;Fin efficiency&quot;,&quot;56 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/board-cooling/t6-area.narrow.svg"><img src="/assets/academy/power-electronics/board-cooling/t6-area.svg" alt="Junction-to-ambient resistance against copper area on logarithmic axes: the curve follows the dashed straight line of a board at one temperature for small areas and bends away above it towards a floor of about 21 kelvin per watt" loading="lazy"></picture></figure>

*Figure 3. Resistance from junction to ambient against the copper area on each face; on the AIPE website the copper area can be changed.*

Copper at one temperature would give the dashed line. But heat reaches the far copper only along a thin foil, so far copper is cooler and does less.

This is a cooling fin. Its efficiency $$\eta$$ compares the board with one at a single temperature ($$R_{board}$$ in K/W from pad to air):

$$
\eta = \frac{1}{h\,A_s\,R_{board}}
$$

How far the heat gets is set by a length $$L$$ in m, with $$t$$ the foil thickness in m:

$$
L = \sqrt{\frac{k\,t}{h}}
$$

Here $$L$$ is 37 mm. With 32 cm² on each face the copper reaches about that far, the fin efficiency has fallen from 88 % at 8 cm² to 56 %, and the resistance nears a floor of 20.6 K/W, for this package and nine vias, that no copper area gets below.

## Thermal vias

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/board-cooling/t6-vias.narrow.svg"><img src="/assets/academy/power-electronics/board-cooling/t6-vias.svg" alt="Junction-to-ambient resistance against the number of thermal vias from 0 to 25: nearly flat with the same copper on both faces, falling steeply and then flattening with only one square centimetre of copper on the device&#x27;s face" loading="lazy"></picture></figure>

*Figure 4. Resistance from junction to ambient against the number of thermal vias, for two copper layouts; a model result.*

A thermal via is a copper tube through the laminate: by the conduction law 190 K/W for the copper wall of one, and 21.1 K/W for nine in parallel.

With the same copper on both faces the heat also crosses the laminate over the whole area, and nine vias only lower the junction-to-ambient resistance from 77.9 K/W to 74.5 K/W. With only 1 cm² of copper on the device's face the heat must cross near the pad: nine vias then bring 122.1 K/W down to 90.3 K/W.

With 25 vias it is 83.4 K/W: vias stop paying once they are small against the rest of the path.

## The air is the least certain number

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/board-cooling/t6-air.narrow.svg"><img src="/assets/academy/power-electronics/board-cooling/t6-air.svg" alt="Three falling curves of junction-to-ambient resistance against copper area for heat-transfer coefficients of 5, 10 and 20 watts per square metre and kelvin, with 138, 74.5 and 42.7 kelvin per watt marked at the copper area of the design" loading="lazy"></picture></figure>

*Figure 5. The curve of Figure 3 for three heat-transfer coefficients; a model result.*

The coefficient of 10 W/(m²·K) is an assumed round value for still air. The real one depends on orientation, temperature, enclosure and air flow. Halved, it gives 138.0 K/W; doubled, 42.7 K/W.

The model also omits neighbouring heat sources, voids in the solder and the laminate beyond the copper's edge. A board is therefore measured before it is trusted; the article on [thermal-resistance measurement](https://aipel.co.uk/resources/blog/steady-state-thermal-resistance/) shows how such a heat path is defined.

## When a heat sink is needed

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/board-cooling/t6-decision.narrow.svg"><img src="/assets/academy/power-electronics/board-cooling/t6-decision.svg" alt="Allowable loss against copper area: a rising curve that flattens below a dashed ceiling of 5.3 watts, the buck switch at 0.6 watts well under the curve, and the loss of one inverter position as a dashed line at 10.1 watts far above it" loading="lazy"></picture></figure>

*Figure 6. The loss the board can carry at the junction's design limit, and the two devices of the course; a model result.*

A junction limit $$T_{j,max}$$ and an ambient temperature $$T_a$$, both in °C, turn the resistance into the loss $$P_{max}$$ in W the path can carry:

$$
P_{max} = \frac{T_{j,max} - T_a}{R_{th(j-a)}}
$$

With the 150 °C and 40 °C of the thermal lessons, the board of the example carries 1.48 W, and 5.3 W at most with any copper area. The buck switch, at 0.60 W, lies well inside.

One switch position of the 10 kW inverter loses 10.1 W. No copper area carries that, so it needs a heat sink: on that of the thermal-networks lesson its junction is at 120.3 °C. The test: compare the resistance the loss needs with the board's floor.

## Worked example

The upper switch of the buck cell carries 1.77 A RMS. Its on-resistance of 0.08 Ω and switching loss of 0.35 W are **assumed**, like the board of Figure 1.

1. Loss: 0.08 Ω × (1.77 A)² + 0.35 W = 0.60 W.
2. Path, 8 cm² per face and nine vias: 2.0 K/W junction to pad and 9.0 K/W spreading, from the lab. The pad covers its own area, so 15.75 cm² cool: $$1/(h\,A_s)$$ gives 63.5 K/W surface to air. Together 74.5 K/W.
3. Junction: 40 °C + 0.60 W × 74.5 K/W = 84.7 °C, below the design limit of 150 °C.
4. One inverter position loses 10.1 W and needs 10.9 K/W or less. This board with nine vias stays above 20.6 K/W whatever the copper area; a better package or more vias do not close that gap.

Model results with assumed values, not a measurement.

## Try it

```sh
python labs/power-electronics/thermal_board.py
python labs/power-electronics/thermal_board.py --copper-area 16
python labs/power-electronics/thermal_board.py --near-area 1 --vias 0
python labs/power-electronics/thermal_board.py --h 5
```

The script needs only Python. No AIPE tool computes this path, so it checks itself against the closed form of a round fin and says under `cross_check` what it skipped. Predict first: with 16 cm² on each face, is the resistance half of 74.5 K/W, more, or less?

## Check yourself

1. A copper strip is 20 mm long, 10 mm wide and 35 μm thick, and copper conducts 390 W/(m·K). What is its thermal resistance along its length?
2. One face of a board has 10 cm² at a uniform temperature, and the heat-transfer coefficient is 10 W/(m²·K). What is the resistance to the air from that face, and from both faces?
3. One via barrel has 150 K/W, and the rest of the path has 60 K/W. How many vias give 15 K/W, and what do twice as many gain?
4. A device loses 1.2 W, its junction limit is 125 °C and the ambient is at 45 °C. Which resistance from junction to ambient does it need, and does the board of the worked example provide it?
5. Why does doubling a large copper area not halve the resistance from junction to ambient?

<details markdown="1"><summary>Answers</summary>

1. 0.020 m / (390 W/(m·K) × 0.010 m × 35 × 10⁻⁶ m) = 146.5 K/W. Thin copper is a poor path over any distance.
2. 1 / (10 W/(m²·K) × 0.0010 m²) = 100 K/W from one face and 50 K/W from both.
3. Ten vias. Twenty give 7.5 K/W, so the path falls from 75 K/W to 67.5 K/W, a tenth.
4. (125 − 45) K / 1.2 W = 66.7 K/W at most. The board of the example has 74.5 K/W, which is not enough; with 32 cm² on each face it has 30.2 K/W.
5. Only the resistance from surface to air falls with the area, and only as far as the added copper is warm. The heat reaches it along a thin foil, so the added copper is cooler and does less; the resistance inside the package does not change at all.

</details>

## Where AIPE uses this

No AIPE tool computes this path yet. [AIPE Thermal Design](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/v0.3.2/docs/models.md) computes junction, case and sink temperatures for devices on heat sinks and cold plates; it has no model of a board, which enters there only as a fixed resistance.

The [AIPE PCB Agent](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/scope-and-limits.md) generates and checks board layouts; its statement of limits says that no thermal vias are designed and no board temperature is computed.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- T. L. Bergman, A. S. Lavine, F. P. Incropera and D. P. DeWitt, *Fundamentals of Heat and Mass Transfer*, 7th edition, Wiley, 2011: one-dimensional steady conduction and the chapter sections on heat transfer from extended surfaces (fins).
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on component temperature control and heat sinks.

Previous: [Electro-thermal iteration](/academy/power-electronics/electro-thermal-iteration/). Next: [Averaging and the small-signal model of the buck converter](/academy/power-electronics/averaging-and-the-buck-small-signal-model/).
