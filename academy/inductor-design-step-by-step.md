---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/magnetics-design/inductor-design-step-by-step.md
concept: inductor-design-step-by-step
covers: []
domain: power-electronics
en_url: /academy/power-electronics/inductor-design-step-by-step/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/inductor_design.py
labs:
- labs/power-electronics/inductor_design.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.magnetics
next_links:
- title: Core loss and winding loss
  url: /academy/power-electronics/core-loss-and-winding-loss/
permalink: /academy/power-electronics/inductor-design-step-by-step/
prerequisite_links:
- title: 'Buck converter fundamentals: from switch states to ripple and conduction
    modes'
  url: /academy/power-electronics/buck-converter-fundamentals/
- title: 'The switching cell: buck, boost and the half-bridge'
  url: /academy/power-electronics/switching-cells-and-steady-state-balance/
- title: Magnetic circuits, inductance and saturation
  url: /academy/foundations/magnetic-circuits-and-inductance/
render_with_liquid: false
source_path: curriculum/power-electronics/magnetics-design/inductor-design-step-by-step.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 9d6017e8a17f535a657137b29bbcb8312676ecd9a98aa381952abef83edf5623
title: Inductor design step by step
track: magnetics-design
translation_status: original
translations:
  en: /academy/power-electronics/inductor-design-step-by-step/
  zh: /academy/power-electronics/inductor-design-step-by-step-zh/
zh_url: /academy/power-electronics/inductor-design-step-by-step-zh/
---

> Module: `pe.magnetics` · Magnetics design, lesson 1 · Level: undergraduate · Suggested time: 50 minutes · Lab: `labs/power-electronics/inductor_design.py`

The switching cell asked for an inductance and said nothing about how to make it. This lesson makes it: turns, an air gap and a wire on a given core, and the checks that show it will work.

## What you will be able to do

- Choose the number of turns from the peak current and the flux density the core material allows.
- Set the air gap for the inductance, and say what the gap does to the current at which the core saturates.
- Choose the wire, and check the fill of the window, the copper loss and the temperature rise.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/magnetics/i1-core.narrow.svg"><img src="/assets/academy/power-electronics/magnetics/i1-core.svg" alt="Section through a core of two E-shaped halves with a winding on the centre leg, an air gap in the centre leg and a dashed path of the flux around one window" loading="lazy"></picture></figure>

*Figure 1. An inductor in section: core, winding, air gap and the path of the flux. Assumed core, not to scale.*

A current $$i$$ in $$N$$ turns drives a magnetic flux $$\Phi = N\,i/\mathcal{R}$$ around the core. The reluctance $$\mathcal{R}$$ is to the flux what a resistance is to a current. Here it has two parts in series, the core and the gap:

$$
\mathcal{R} = \frac{l_e}{\mu_0\,\mu_r\,A_e} + \frac{l_g}{\mu_0\,A_e}, \qquad L = \frac{N^2}{\mathcal{R}}
$$

Here $$A_e$$ is the cross-section of the core, $$l_e$$ the length of the path in it, $$l_g$$ the length of the gap and $$\mu_r$$ the relative permeability of the material. The assumed core has a path of 80 mm and a relative permeability of 2000. It is the core on which [Magnetic circuits, inductance and saturation](/academy/foundations/magnetic-circuits-and-inductance/) sketched this inductor; here it is designed completely.

Three things are to be chosen: $$N$$, $$l_g$$ and the wire.

## Turns: stay below saturation

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/magnetics/i1-flux.narrow.svg"><img src="/assets/academy/power-electronics/magnetics/i1-flux.svg" alt="A straight line of flux density against current that flattens at the saturation flux density, with a marked point at the peak current of the design on a dashed design limit" loading="lazy"></picture></figure>

*Figure 2. Flux density in the core against the inductor current for the finished design.*

The flux density is the flux per area, $$B = \Phi/A_e$$. All turns link the flux, so that $$N\,\Phi = L\,i$$ and

$$
B = \frac{L\,i}{N\,A_e}
$$

A core material saturates: above a certain flux density, 0.35 T for the assumed material, it is no better than air. The design limit is set below that, and the flux density at the largest current the inductor will see must stay under it:

$$
N \ge \frac{L\,I_{pk}}{B_{design}\,A_e}
$$

The inductance and the peak current are given, so this fixes the least number of turns for a core. More turns than that cost copper and gain little here.

## Gap: set the inductance

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;i1-gap&quot;,&quot;id&quot;:&quot;gap&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Air gap&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;i1-gap.f01&quot;,&quot;value&quot;:&quot;0.10 mm&quot;,&quot;alt&quot;:&quot;Air gap 0.10 mm: the inductance is 404 microhenries, the core saturates at 1.30 A, and it stores 0.34 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;404 μH&quot;],[&quot;Saturation current&quot;,&quot;1.30 A&quot;],[&quot;Energy at saturation&quot;,&quot;0.34 mJ&quot;]]},{&quot;frame&quot;:&quot;i1-gap.f02&quot;,&quot;value&quot;:&quot;0.20 mm&quot;,&quot;alt&quot;:&quot;Air gap 0.20 mm: the inductance is 236 microhenries, the core saturates at 2.23 A, and it stores 0.58 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;236 μH&quot;],[&quot;Saturation current&quot;,&quot;2.23 A&quot;],[&quot;Energy at saturation&quot;,&quot;0.58 mJ&quot;]]},{&quot;frame&quot;:&quot;i1-gap.f03&quot;,&quot;value&quot;:&quot;0.30 mm&quot;,&quot;alt&quot;:&quot;Air gap 0.30 mm: the inductance is 166 microhenries, the core saturates at 3.16 A, and it stores 0.83 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;166 μH&quot;],[&quot;Saturation current&quot;,&quot;3.16 A&quot;],[&quot;Energy at saturation&quot;,&quot;0.83 mJ&quot;]]},{&quot;frame&quot;:&quot;i1-gap&quot;,&quot;value&quot;:&quot;0.34 mm&quot;,&quot;alt&quot;:&quot;Air gap 0.34 mm: the inductance is 150 microhenries, the core saturates at 3.50 A, and it stores 0.92 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;150 μH&quot;],[&quot;Saturation current&quot;,&quot;3.50 A&quot;],[&quot;Energy at saturation&quot;,&quot;0.92 mJ&quot;]]},{&quot;frame&quot;:&quot;i1-gap.f05&quot;,&quot;value&quot;:&quot;0.40 mm&quot;,&quot;alt&quot;:&quot;Air gap 0.40 mm: the inductance is 129 microhenries, the core saturates at 4.08 A, and it stores 1.07 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;129 μH&quot;],[&quot;Saturation current&quot;,&quot;4.08 A&quot;],[&quot;Energy at saturation&quot;,&quot;1.07 mJ&quot;]]},{&quot;frame&quot;:&quot;i1-gap.f06&quot;,&quot;value&quot;:&quot;0.60 mm&quot;,&quot;alt&quot;:&quot;Air gap 0.60 mm: the inductance is 88 microhenries, the core saturates at 5.94 A, and it stores 1.56 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;88 μH&quot;],[&quot;Saturation current&quot;,&quot;5.94 A&quot;],[&quot;Energy at saturation&quot;,&quot;1.56 mJ&quot;]]},{&quot;frame&quot;:&quot;i1-gap.f07&quot;,&quot;value&quot;:&quot;0.80 mm&quot;,&quot;alt&quot;:&quot;Air gap 0.80 mm: the inductance is 67 microhenries, the core saturates at 7.80 A, and it stores 2.05 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;67 μH&quot;],[&quot;Saturation current&quot;,&quot;7.80 A&quot;],[&quot;Energy at saturation&quot;,&quot;2.05 mJ&quot;]]},{&quot;frame&quot;:&quot;i1-gap.f08&quot;,&quot;value&quot;:&quot;1.00 mm&quot;,&quot;alt&quot;:&quot;Air gap 1.00 mm: the inductance is 54 microhenries, the core saturates at 9.66 A, and it stores 2.53 mJ at that current.&quot;,&quot;readouts&quot;:[[&quot;Inductance&quot;,&quot;54 μH&quot;],[&quot;Saturation current&quot;,&quot;9.66 A&quot;],[&quot;Energy at saturation&quot;,&quot;2.53 mJ&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/magnetics/i1-gap.narrow.svg"><img src="/assets/academy/power-electronics/magnetics/i1-gap.svg" alt="Two curves against the gap length: the inductance falls steeply and then slowly, the saturation current rises in a straight line; a marker on each shows the chosen gap" loading="lazy"></picture></figure>

*Figure 3. Inductance and saturation current against the air gap with the turns of the design. On the AIPE website the gap can be changed.*

With the turns fixed, an ungapped core would give far too much inductance and would saturate at a small current. The gap adds reluctance until the inductance is the one asked for:

$$
l_g = \mu_0\,A_e\left(\frac{N^2}{L} - \frac{l_e}{\mu_0\,\mu_r\,A_e}\right)
$$

A wider gap lowers the inductance and raises the saturation current in the same measure. The energy $$\tfrac{1}{2}L\,i^2$$ that the inductor must store sits mostly in the gap, not in the material.

## Wire: fit it into the window

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/magnetics/i1-window.narrow.svg"><img src="/assets/academy/power-electronics/magnetics/i1-window.svg" alt="A rectangular winding window drawn to scale with round wires in two layers at one side, filling about a quarter of the area" loading="lazy"></picture></figure>

*Figure 4. The winding window with the turns of the design, to scale.*

The copper cross-section follows from the RMS current and a current density $$J$$ that the cooling allows, here 5 A/mm²:

$$
A_{wire} = \frac{I_{rms}}{J}
$$

The turns must fit into the window, here 16 mm by 3.2 mm, with their insulation and the coil former, so that the copper can take only part of the area. The length of the wire, 50 mm for a mean turn, and its cross-section give the winding resistance and with it the copper loss.

The loss times a thermal resistance, assumed as 30 K/W for this component, is the temperature rise. [Thermal networks and heat-sink selection](/academy/power-electronics/thermal-networks-and-heatsink-selection/) shows where such a figure comes from.

## What saturation looks like

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/magnetics/i1-saturation.narrow.svg"><img src="/assets/academy/power-electronics/magnetics/i1-saturation.svg" alt="Inductor current over one switching period: a small triangle as a dashed line, and a solid line that runs just below it except for a sharp peak in the middle of the period" loading="lazy"></picture></figure>

*Figure 5. Inductor current of the cell with a load above the saturation current of the inductor.*

When the current passes the saturation current, the inductance collapses to that of an air coil. The same voltage then drives the current up many times faster, and it peaks within the same switching period. This is why the largest current that can occur decides the turns, and not the rated one.

## Worked example

The inductor of the switching cell: 150 μH for an average current of 2.5 A with a peak-to-peak ripple of 0.4 A. The core is assumed, with a cross-section of 50 mm² and a design limit of 0.27 T; it describes no product.

1. Peak current: 2.7 A.
2. Turns: 30, which puts the peak current exactly at the design limit.
3. Gap: 0.34 mm. The core then saturates at 3.50 A.
4. Wire: a diameter of 0.80 mm. The turns lie in two layers and their copper fills 29 % of the window.
5. Checks: a winding resistance of 69 mΩ, a copper loss of 0.43 W and a temperature rise of 13.0 K.

These are results of a reluctance model without fringing at the gap, not a measurement. The core loss is left for the next lesson.

## Try it

```sh
python labs/power-electronics/inductor_design.py
python labs/power-electronics/inductor_design.py --current 3.5
python labs/power-electronics/inductor_design.py --gap 0.6e-3
```

The script needs only Python and uses no AIPE tool. It takes the current and the ripple from the lab of the switching cell and checks that the designed gap returns the inductance asked for.

Predict first: the same core is to carry an average current of 3.5 A. Do the turns, the gap and the copper loss rise or fall?

## Check yourself

1. A core has a cross-section of 100 mm². An inductor of 200 μH must carry a peak current of 5 A at no more than 0.25 T. How many turns does it need at least?
2. The reluctance of the core is negligible. Which gap gives that inductance with 40 turns?
3. At which current does this inductor reach a saturation flux density of 0.35 T?
4. The gap is doubled and the turns stay. What happens to the inductance and to the saturation current?
5. Why is the wire sized by the RMS current and the turns by the peak current?

<details markdown="1"><summary>Answers</summary>

1. 200 μH × 5 A/(0.25 T × 100 mm²) = 40 turns.
2. The gap is μ₀ A N²/L = 1.2566 μH/m × 100 mm² × 1600/200 μH = 1.01 mm.
3. The flux density is proportional to the current: 5 A × 0.35/0.25 = 7.0 A.
4. With a negligible core reluctance the inductance halves and the saturation current doubles. The energy the inductor can store doubles.
5. Heating follows the square of the current averaged over time, which is the RMS value. Saturation happens at an instant, so the largest instantaneous current counts.

</details>

## Where AIPE uses this

[AIPE Magnetics Design](https://github.com/AIPE-Labs/AIPE-Magnetics-Design/tree/v0.8.0) designs inductors from the cores and materials of the AIPE Magnetics Database. Release v0.8.0 was installed for this lesson and its `design inductor` command was run on a catalogue material. For a required inductance and current it evaluates the catalogue cores one by one, chooses turns and gap for each, estimates core loss and winding loss and ranks the candidates by loss.

It needs a catalogue core and material, so it cannot be given the assumed core of this lesson, and its result was not compared with the numbers here. It does not narrow the list to cores of a suitable size first, and it is not a thermal or a manufacturing model.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapters on basic magnetics theory and inductor design.
- W. G. Hurley and W. H. Wölfle, *Transformers and Inductors for Power Electronics*, Wiley, 2013: inductor design.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Grounding and shielding](/academy/power-electronics/grounding-and-shielding/). Next: [Core loss and winding loss](/academy/power-electronics/core-loss-and-winding-loss/).
