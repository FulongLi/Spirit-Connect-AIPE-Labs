---
academic_references:
- mit-6-013-2005
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/practical-design/switching-loops-and-pcb-layout.md
concept: switching-loops-and-pcb-layout
covers: []
domain: power-electronics
en_url: /academy/power-electronics/switching-loops-and-pcb-layout/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/layout_commutation_loop.py
labs:
- labs/power-electronics/layout_commutation_loop.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.emi-pcb
next_links:
- title: Conducted EMI and filter design
  url: /academy/power-electronics/conducted-emi-and-filter-design/
permalink: /academy/power-electronics/switching-loops-and-pcb-layout/
prerequisite_links:
- title: Conduction and switching behaviour of MOSFETs and IGBTs
  url: /academy/power-electronics/conduction-and-switching-behaviour/
render_with_liquid: false
source_path: curriculum/power-electronics/practical-design/switching-loops-and-pcb-layout.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 907270559552785b51f8f82276d1bcdd93bca14d267dcc964553dc815a2bc3f8
title: Switching loops and PCB layout
track: practical-design
translation_status: original
translations:
  en: /academy/power-electronics/switching-loops-and-pcb-layout/
  zh: /academy/power-electronics/switching-loops-and-pcb-layout-zh/
zh_url: /academy/power-electronics/switching-loops-and-pcb-layout-zh/
---

<p class="academy-lesson-position">Lesson 1 of 3 · EMI and PCB design</p>

A leg that is correct in the schematic can still overstress its devices on the board, because of a few nanohenries in one loop. This lesson finds that loop and lays it out; it prepares for the laboratory and does not replace it.

## What you will be able to do

- Find the commutation loop of a switching cell and explain why its inductance matters.
- Estimate the inductance of a pair of conductors from its geometry, and state the limits of the estimate.
- Predict the overshoot and the ringing frequency at turn-off.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e1-loop.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e1-loop.svg" alt="A circuit: a DC-link capacitor at the left, joined through the dashed stray inductance of a long connection to a decoupling capacitor and a half-bridge leg of two MOSFETs; a thick line marks the loop through decoupling capacitor, upper device and lower device, and the load inductor leaves from the node between the devices" loading="lazy"></picture></figure>

*Figure 1. The commutation loop of one leg, drawn thick: decoupling capacitor, upper device, lower device. The long path to the DC-link capacitor is dashed.*

## The loop that is switched

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e1-overshoot.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e1-overshoot.svg" alt="Two model curves of the voltage across a device that turns off: with a loop of 20 nanohenries it rises to 842 V and then rings on by a few volts; with 96 nanohenries it rises to 943 V and keeps oscillating around the DC-link voltage of 800 V" loading="lazy"></picture></figure>

*Figure 2. Turn-off of the lower device from the circuit model, for the loop of the design and for a loop without a capacitor at the devices.*

At every edge the load current $$I_L$$, in A, moves from one device of the leg to the other, as the lesson on [switching behaviour](/academy/power-electronics/conduction-and-switching-behaviour/) showed. The load inductor does not notice. The loop of Figure 1 does: its current $$i$$ changes by the whole load current within tens of nanoseconds.

That loop has a stray inductance $$L_\sigma$$, in H, which answers a changing current with a voltage. At turn-off it stands across the device on top of the DC-link voltage $$V_{dc}$$:

$$
v_{DS,peak} \approx V_{dc} + L_\sigma \left\lvert \frac{\mathrm{d}i}{\mathrm{d}t} \right\rvert_{max}
$$

What counts is the steepest slope of the loop current, 2.00 A/ns. The average over the current fall, 0.57 A/ns, would understate the overshoot.

Then the inductance rings with the output capacitance $$C_{oss}$$, in F, of the device that has turned off:

$$
f_{ring} = \frac{1}{2\pi\sqrt{L_\sigma\,C_{oss}}}
$$

Stray inductance in the load path only adds to the load inductor.

## Inductance is geometry

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;e1-geometry&quot;,&quot;id&quot;:&quot;spacing&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Spacing between forward and return conductor&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;e1-geometry.f01&quot;,&quot;value&quot;:&quot;0.2 mm&quot;,&quot;alt&quot;:&quot;Forward and return conductor on two layers, 0.2 mm apart: the pair has 0.9 nH, the loop 14.9 nH, the peak voltage at turn-off is 833 V and the ringing frequency 127 MHz. Side by side the same pair has 23.2 nH.&quot;,&quot;readouts&quot;:[[&quot;Loop inductance&quot;,&quot;14.9 nH&quot;],[&quot;Peak voltage&quot;,&quot;833 V&quot;],[&quot;Ringing frequency&quot;,&quot;127 MHz&quot;]]},{&quot;frame&quot;:&quot;e1-geometry.f02&quot;,&quot;value&quot;:&quot;0.4 mm&quot;,&quot;alt&quot;:&quot;Forward and return conductor on two layers, 0.4 mm apart: the pair has 1.7 nH, the loop 15.7 nH, the peak voltage at turn-off is 834 V and the ringing frequency 123 MHz. Side by side the same pair has 23.2 nH.&quot;,&quot;readouts&quot;:[[&quot;Loop inductance&quot;,&quot;15.7 nH&quot;],[&quot;Peak voltage&quot;,&quot;834 V&quot;],[&quot;Ringing frequency&quot;,&quot;123 MHz&quot;]]},{&quot;frame&quot;:&quot;e1-geometry.f03&quot;,&quot;value&quot;:&quot;0.8 mm&quot;,&quot;alt&quot;:&quot;Forward and return conductor on two layers, 0.8 mm apart: the pair has 3.2 nH, the loop 17.2 nH, the peak voltage at turn-off is 837 V and the ringing frequency 118 MHz. Side by side the same pair has 23.2 nH.&quot;,&quot;readouts&quot;:[[&quot;Loop inductance&quot;,&quot;17.2 nH&quot;],[&quot;Peak voltage&quot;,&quot;837 V&quot;],[&quot;Ringing frequency&quot;,&quot;118 MHz&quot;]]},{&quot;frame&quot;:&quot;e1-geometry.f04&quot;,&quot;value&quot;:&quot;1.2 mm&quot;,&quot;alt&quot;:&quot;Forward and return conductor on two layers, 1.2 mm apart: the pair has 4.7 nH, the loop 18.7 nH, the peak voltage at turn-off is 839 V and the ringing frequency 113 MHz. Side by side the same pair has 23.2 nH.&quot;,&quot;readouts&quot;:[[&quot;Loop inductance&quot;,&quot;18.7 nH&quot;],[&quot;Peak voltage&quot;,&quot;839 V&quot;],[&quot;Ringing frequency&quot;,&quot;113 MHz&quot;]]},{&quot;frame&quot;:&quot;e1-geometry&quot;,&quot;value&quot;:&quot;1.6 mm&quot;,&quot;alt&quot;:&quot;Forward and return conductor on two layers, 1.6 mm apart: the pair has 6.0 nH, the loop 20.0 nH, the peak voltage at turn-off is 842 V and the ringing frequency 109 MHz. Side by side the same pair has 23.2 nH.&quot;,&quot;readouts&quot;:[[&quot;Loop inductance&quot;,&quot;20.0 nH&quot;],[&quot;Peak voltage&quot;,&quot;842 V&quot;],[&quot;Ringing frequency&quot;,&quot;109 MHz&quot;]]},{&quot;frame&quot;:&quot;e1-geometry.f06&quot;,&quot;value&quot;:&quot;2.4 mm&quot;,&quot;alt&quot;:&quot;Forward and return conductor on two layers, 2.4 mm apart: the pair has 8.4 nH, the loop 22.4 nH, the peak voltage at turn-off is 846 V and the ringing frequency 103 MHz. Side by side the same pair has 23.2 nH.&quot;,&quot;readouts&quot;:[[&quot;Loop inductance&quot;,&quot;22.4 nH&quot;],[&quot;Peak voltage&quot;,&quot;846 V&quot;],[&quot;Ringing frequency&quot;,&quot;103 MHz&quot;]]},{&quot;frame&quot;:&quot;e1-geometry.f07&quot;,&quot;value&quot;:&quot;3.2 mm&quot;,&quot;alt&quot;:&quot;Forward and return conductor on two layers, 3.2 mm apart: the pair has 10.6 nH, the loop 24.6 nH, the peak voltage at turn-off is 849 V and the ringing frequency 98 MHz. Side by side the same pair has 23.2 nH.&quot;,&quot;readouts&quot;:[[&quot;Loop inductance&quot;,&quot;24.6 nH&quot;],[&quot;Peak voltage&quot;,&quot;849 V&quot;],[&quot;Ringing frequency&quot;,&quot;98 MHz&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e1-geometry.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e1-geometry.svg" alt="Two cross-sections to scale: two flat conductors side by side with a gap of 2 mm have 23.2 nanohenries; the same two conductors one above the other, 1.6 mm apart, have 6.0 nanohenries" loading="lazy"></picture></figure>

*Figure 3. Forward and return conductor side by side and on two layers, to scale, with the inductance of each pair. On the AIPE website the spacing between the layers can be changed.*

Inductance is flux per ampere, and the flux passes between the forward and the return conductor. Take two conductors of width $$w$$ and length $$l$$, one above the other at a spacing $$h$$, all in m. By Ampère's law a current $$I$$ makes the field $$H = I/w$$ between them and almost none outside, so the flux is $$\mu_0 H h l$$ and

$$
L \approx \mu_0\,\frac{h\,l}{w}, \qquad \mu_0 = 4\pi \times 10^{-7}\ \mathrm{H/m}
$$

Short, wide and close together: that is the rule. The formula holds while the width is large against the spacing. The lab integrates the field energy of two flat sheets with evenly spread current, which also covers conductors side by side.

Both give the external inductance of a long pair; side by side it is an upper estimate, because fast current crowds to the facing edges. Ends, vias, the field inside the copper and structures as wide as they are long are left out: a real board needs a field solver or a measurement.

A plane under a conductor gives the close return by itself: a fast edge's return current flows directly beneath the forward current, where it encloses the least field.

## A capacitor at the devices

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e1-decoupling.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e1-decoupling.svg" alt="Two stacked bars of loop inductance: with the DC-link capacitor only, 96 nanohenries, of which 80 are the path to that capacitor; with a capacitor at the devices, 20 nanohenries" loading="lazy"></picture></figure>

*Figure 4. The parts of the loop inductance without and with a decoupling capacitor; every value is assumed or calculated from assumed dimensions.*

The DC-link capacitor is large and some distance away. If the loop closes through it, the long connection is part of the loop: with an assumed 80 nH for it the loop has 96.0 nH and the model, whose slope is then lower, peaks at 943 V.

A small capacitor beside the devices closes the loop earlier: the edge then sees only it, the two packages and the conductors between them.

The capacitor passes the current step on to the DC link in a slow oscillation with the inductance $$L_{dc}$$ of the long path and of the capacitor itself. Meanwhile its voltage moves by at most

$$
\Delta v \le I_L \sqrt{\frac{L_{dc}}{C_{dec}}}
$$

so the capacitance $$C_{dec}$$, in F, must not be too small. With the assumed 100 nF this is 20.8 V at 1.74 MHz, undamped.

## A short loop buys speed

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/layout-and-emi/e1-speed.narrow.svg"><img src="/assets/academy/power-electronics/layout-and-emi/e1-speed.svg" alt="Peak voltage against loop inductance from 5 to 120 nanohenries for two gate resistances: both curves rise; the fast one crosses the design limit of 960 V near 60 nanohenries, the slow one near 110" loading="lazy"></picture></figure>

*Figure 5. Peak voltage at turn-off against loop inductance for a fast and for the sized gate resistance, from the circuit model.*

The [gate-drive lesson](/academy/power-electronics/gate-drive-requirements/) slowed the edges with the gate resistor and paid in switching loss. Where overshoot limits the speed, layout decides how slow the edge must be; the gate loop obeys the same geometry.

With 20.0 nH even 5 Ω at the gate keeps the peak at 862 V, and a turn-off costs 46 μJ in the channel instead of 268 μJ. With 96.0 nH the same fast edge reaches 1027 V, above the assumed 960 V limit of that lesson.

## Worked example

The leg turns off the peak load current through the sized gate resistor. Layout dimensions and the inductances of packages and capacitor are **assumed** and describe no product.

1. Board: two conductors 10 mm wide and 36 mm long on two layers, 1.6 mm apart. The plane formula gives 7.2 nH; the lab's sheets, whose field bulges out at the edges, give 6.0 nH.
2. Loop: two packages of 5 nH each, the board and 4.0 nH in the capacitor make 20.0 nH, as in the device lessons.
3. Overshoot: 20.0 nH × 2.00 A/ns = 40.0 V. With the drop across the loop resistance the model peaks at 842 V, below the assumed design limit of 960 V.
4. Ringing: 20.0 nH against the 106 pF of the device at the DC-link voltage gives 109 MHz.
5. Side by side on one layer the same conductors have 23.2 nH, and the peak rises to 868 V.

A model of an assumed layout, not a measurement: the overshoot of a real board is measured, the subject of the lesson on [probing switching waveforms](/academy/power-electronics/probing-switching-waveforms/). This is no guidance on insulation distances or EMC compliance.

## Try it

```sh
python labs/power-electronics/layout_commutation_loop.py
python labs/power-electronics/layout_commutation_loop.py --spacing 0.2e-3
python labs/power-electronics/layout_commutation_loop.py --dc-link-inductance 150e-9 --no-sweep
```

The script needs only Python. It checks its closed form against a numerical sum and its default loop against the gate-drive lab. No AIPE tool computes a loop inductance, so it skips no comparison.

Predict first: the second command brings the layers eight times closer. Does the overshoot fall by as much?

## Check yourself

1. In the buck converter of the switching-cell lesson, which components form the commutation loop?
2. Two planes 20 mm wide and 50 mm long lie 0.5 mm apart. Estimate their inductance.
3. A loop of 30 nH rings with an output capacitance of 120 pF. At what frequency?
4. In the worked example the spacing of the layers is halved. Why does the overshoot fall by much less than half?
5. A decoupling capacitor of 47 nF takes a current step of 20 A; the path to the DC link has 100 nH. By how much can its voltage move at most?

<details markdown="1"><summary>Answers</summary>

1. The source (on a board, its input capacitor), the upper switch and the lower switch or diode. The inductor and the output capacitor carry a current that does not change during an edge.
2. $$\mu_0 h l / w$$ = 4π × 10⁻⁷ H/m × 0.5 mm × 50 mm/20 mm = 1.57 nH.
3. $$1/(2\pi\sqrt{30\ \mathrm{nH} \times 120\ \mathrm{pF}})$$ = 83.9 MHz.
4. The board is less than a third of the loop. The packages and the capacitor stay, so the loop only falls from 20.0 nH to 17.2 nH.
5. 20 A × √(100 nH/47 nF) = 29.2 V.

</details>

## Where AIPE uses this

The [AIPE PCB Agent](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/pcb-design-rules.md) holds these rules as review rules for its boards: high-frequency capacitors at the half bridge, a minimal commutation loop. Its [loop geometry tool](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/automation/kicad_tools/loop_geometry.py) measures length, layer changes and area of a loop as proxies; the judgement stays a human review.

It extracts no inductance, as its [scope and limits](https://github.com/AIPE-Labs/AIPE-PCB-Agent/blob/v0.4.1/docs/scope-and-limits.md) state. [AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) models the inverter with ideal switches. The nanohenries of this lab come from no AIPE tool.

[Double-Pulse Testing](https://aipel.co.uk/resources/blog/double-pulse-testing/) on the AIPE website describes the test that measures the overshoot.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- C. R. Paul, *Inductance: Loop and Partial*, Wiley-IEEE Press, 2010: loop inductance and the partial inductances this lesson leaves out.
- H. W. Ott, *Electromagnetic Compatibility Engineering*, Wiley, 2009: return paths and board layout.
- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: stray inductance and overvoltage at turn-off.
- MIT 6.013 — Electromagnetics and Applications (Fall 2005), https://ocw.mit.edu/courses/6-013-electromagnetics-and-applications-fall-2005/
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Dead time, Miller turn-on and protection](/academy/power-electronics/dead-time-miller-turn-on-and-protection/). Next: [Conducted EMI and filter design](/academy/power-electronics/conducted-emi-and-filter-design/).
