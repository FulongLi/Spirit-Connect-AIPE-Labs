---
academic_references:
- mit-6-622-2023
- mit-6-334-2007
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/ac-dc-and-dc-ac/two-level-inverter-switching-states.md
concept: inverter-switching-states
covers: []
domain: power-electronics
en_url: /academy/power-electronics/two-level-inverter-switching-states/
estimated_time: 35
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/inverter_switching_states.py
labs:
- labs/power-electronics/inverter_switching_states.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.inverters
next_links:
- title: Sine-triangle PWM
  url: /academy/power-electronics/sine-triangle-pwm/
permalink: /academy/power-electronics/two-level-inverter-switching-states/
prerequisite_links:
- title: 'Three-phase system fundamentals: balanced operation, power and the per-unit
    system'
  url: /academy/power-systems/three-phase-fundamentals/
- title: Steady-state converters
  url: /academy/power-electronics/converters/
render_with_liquid: false
source_path: curriculum/power-electronics/ac-dc-and-dc-ac/two-level-inverter-switching-states.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 84c69167f90e52d649db33cee9781e737f3a8a68c8845e07bccfbbf4b3197d49
title: 'From DC to three-phase AC: the two-level bridge'
track: ac-dc-and-dc-ac
translation_status: original
translations:
  en: /academy/power-electronics/two-level-inverter-switching-states/
  zh: /academy/power-electronics/two-level-inverter-switching-states-zh/
zh_url: /academy/power-electronics/two-level-inverter-switching-states-zh/
---

<p class="academy-lesson-position">Lesson 1 of 4 · Three-phase inverter and modulation</p>

Six switches and a DC voltage are enough to make three-phase AC. This lesson shows what the bridge can produce before any modulation is added.

## What you will be able to do

- List the eight switching states of a two-level bridge and the voltages each one applies.
- Tell pole, line and phase voltage apart and convert between them.
- State the largest fundamental voltage a given DC link can deliver.

## The key picture

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;l1-bridge-state&quot;,&quot;id&quot;:&quot;state&quot;,&quot;kind&quot;:&quot;steps&quot;,&quot;label&quot;:&quot;Switching state&quot;,&quot;default&quot;:1,&quot;steps&quot;:[{&quot;frame&quot;:&quot;l1-bridge-state.f01&quot;,&quot;value&quot;:&quot;V0 (0, 0, 0)&quot;,&quot;alt&quot;:&quot;State V0 (0, 0, 0). All three legs are connected to the negative rail, so the load sees no voltage. Line voltage a to b 0 V, phase voltage of a 0 V, star point against the midpoint −400 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;0 V&quot;],[&quot;Phase voltage of a&quot;,&quot;0 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;−400 V&quot;]]},{&quot;frame&quot;:&quot;l1-bridge-state&quot;,&quot;value&quot;:&quot;V1 (1, 0, 0)&quot;,&quot;alt&quot;:&quot;State V1 (1, 0, 0). Leg a is connected to the positive rail, legs b and c to the negative rail. Line voltage a to b +800 V, phase voltage of a +533 V, star point against the midpoint −133 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;+800 V&quot;],[&quot;Phase voltage of a&quot;,&quot;+533 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;−133 V&quot;]]},{&quot;frame&quot;:&quot;l1-bridge-state.f03&quot;,&quot;value&quot;:&quot;V2 (1, 1, 0)&quot;,&quot;alt&quot;:&quot;State V2 (1, 1, 0). Legs a and b are connected to the positive rail, leg c to the negative rail. Line voltage a to b 0 V, phase voltage of a +267 V, star point against the midpoint +133 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;0 V&quot;],[&quot;Phase voltage of a&quot;,&quot;+267 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;+133 V&quot;]]},{&quot;frame&quot;:&quot;l1-bridge-state.f04&quot;,&quot;value&quot;:&quot;V3 (0, 1, 0)&quot;,&quot;alt&quot;:&quot;State V3 (0, 1, 0). Leg b is connected to the positive rail, legs a and c to the negative rail. Line voltage a to b −800 V, phase voltage of a −267 V, star point against the midpoint −133 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;−800 V&quot;],[&quot;Phase voltage of a&quot;,&quot;−267 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;−133 V&quot;]]},{&quot;frame&quot;:&quot;l1-bridge-state.f05&quot;,&quot;value&quot;:&quot;V4 (0, 1, 1)&quot;,&quot;alt&quot;:&quot;State V4 (0, 1, 1). Legs b and c are connected to the positive rail, leg a to the negative rail. Line voltage a to b −800 V, phase voltage of a −533 V, star point against the midpoint +133 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;−800 V&quot;],[&quot;Phase voltage of a&quot;,&quot;−533 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;+133 V&quot;]]},{&quot;frame&quot;:&quot;l1-bridge-state.f06&quot;,&quot;value&quot;:&quot;V5 (0, 0, 1)&quot;,&quot;alt&quot;:&quot;State V5 (0, 0, 1). Leg c is connected to the positive rail, legs a and b to the negative rail. Line voltage a to b 0 V, phase voltage of a −267 V, star point against the midpoint −133 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;0 V&quot;],[&quot;Phase voltage of a&quot;,&quot;−267 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;−133 V&quot;]]},{&quot;frame&quot;:&quot;l1-bridge-state.f07&quot;,&quot;value&quot;:&quot;V6 (1, 0, 1)&quot;,&quot;alt&quot;:&quot;State V6 (1, 0, 1). Legs a and c are connected to the positive rail, leg b to the negative rail. Line voltage a to b +800 V, phase voltage of a +267 V, star point against the midpoint +133 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;+800 V&quot;],[&quot;Phase voltage of a&quot;,&quot;+267 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;+133 V&quot;]]},{&quot;frame&quot;:&quot;l1-bridge-state.f08&quot;,&quot;value&quot;:&quot;V7 (1, 1, 1)&quot;,&quot;alt&quot;:&quot;State V7 (1, 1, 1). All three legs are connected to the positive rail, so the load sees no voltage. Line voltage a to b 0 V, phase voltage of a 0 V, star point against the midpoint +400 V.&quot;,&quot;readouts&quot;:[[&quot;Line voltage a to b&quot;,&quot;0 V&quot;],[&quot;Phase voltage of a&quot;,&quot;0 V&quot;],[&quot;Star point against midpoint O&quot;,&quot;+400 V&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l1-bridge-state.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l1-bridge-state.svg" alt="Three half-bridge legs between the DC rails feed a star-connected load; leg a is connected to the positive rail, legs b and c to the negative rail" loading="lazy"></picture></figure>

*Figure 1. The two-level bridge in state (1, 0, 0) with an 800 V DC link. Each leg connects its output to one of the two rails; that is all the bridge can do. On the AIPE website the switching state can be changed.*

## One leg, two states

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l1-pole-voltage.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l1-pole-voltage.svg" alt="One half-bridge leg drawn twice: upper switch closed gives plus half the DC-link voltage at the output, lower switch closed gives minus half" loading="lazy"></picture></figure>

*Figure 2. The pole voltage of a leg, measured against the DC-link midpoint O.*

The two switches of a leg are never on together and, apart from a short dead time ignored here, one of them is always on. So one number describes the leg: $$s_a = 1$$ when the upper switch is on, $$s_a = 0$$ when the lower one is. The output against the midpoint O is the **pole voltage**:

$$
v_{aO} = (2 s_a - 1)\,\frac{V_{dc}}{2}
$$

It has two levels, $$\pm V_{dc}/2$$. That is why the bridge is called two-level.

## Three legs, eight states

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l1-eight-states.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l1-eight-states.svg" alt="Grid of the eight switching states V0 to V7 with the state of each leg and the resulting line and phase voltage" loading="lazy"></picture></figure>

*Figure 3. All eight states for $$V_{dc}$$ = 800 V. V0 and V7 connect all three outputs to the same rail and give no output voltage.*

Three legs with two positions each give $$2^3 = 8$$ states. Six of them apply a voltage to the load and are called active; two are zero states. A modulator does nothing but choose which state is on, and for how long.

## Pole, line and phase voltage

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l1-voltage-definitions.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l1-voltage-definitions.svg" alt="The leg outputs a, b and c, the DC-link midpoint O and the load star point n, with arrows for pole voltage, line voltage, phase voltage and common-mode voltage" loading="lazy"></picture></figure>

*Figure 4. The same output a, measured against three different points.*

Three different voltages are easily mixed up. The **line voltage** is the difference of two pole voltages, so the midpoint drops out:

$$
v_{ab} = v_{aO} - v_{bO} = (s_a - s_b)\,V_{dc}
$$

The **phase voltage** is measured against the star point n of the load. For a balanced load without a neutral wire the three phase voltages add up to zero, which gives

$$
v_{an} = \frac{V_{dc}}{3}\,(2 s_a - s_b - s_c)
$$

The line voltage has three levels (0 and $$\pm V_{dc}$$) and the phase voltage five (0, $$\pm V_{dc}/3$$, $$\pm 2V_{dc}/3$$; 0 only in the zero states).

The star point itself moves against O by $$v_{nO} = (v_{aO} + v_{bO} + v_{cO})/3$$. This common-mode voltage does not appear across the load phases, only between the star point and the DC link. Lesson 3 exploits that.

## Six-step operation sets the ceiling

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l1-six-step.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l1-six-step.svg" alt="Pole voltage, line voltage and phase voltage over one period in six-step operation, with the fundamental of the phase voltage" loading="lazy"></picture></figure>

*Figure 5. Stepping through the six active states once per period, 60° each.*

If each switch simply turns on once per period, for 180°, the phase voltage is a six-step staircase. Its fundamental is the largest that any modulation can obtain from this DC link for a balanced three-phase output:

$$
\hat V_{an,1} = \frac{2}{\pi}\,V_{dc}, \qquad V_{ll,1} = \frac{\sqrt 6}{\pi}\,V_{dc} \;\;\text{(RMS)}
$$

Note the mix: the first is a phase peak value, the second a line RMS value. The price is low-order harmonics: every order 6k ± 1 (5, 7, 11, 13, …) appears with 1/5, 1/7, 1/11, 1/13, … of the fundamental. Pulse-width modulation, the next lesson, gives up some voltage to move the harmonics far away from the fundamental.

## The same states as vectors

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/three-phase-inverter/l1-space-vectors.narrow.svg"><img src="/assets/academy/power-electronics/three-phase-inverter/l1-space-vectors.svg" alt="Six active vectors pointing to the corners of a hexagon, 60 degrees apart, and two zero vectors at the centre" loading="lazy"></picture></figure>

*Figure 6. The eight states in the $$\alpha\beta$$ plane (amplitude-invariant scaling).*

Three voltages that add up to zero carry two independent values, so they fit in a plane. With $$v_\alpha = (2v_a - v_b - v_c)/3$$ and $$v_\beta = (v_b - v_c)/\sqrt 3$$, applied to pole or phase voltages alike, each active state becomes a vector of length $$2V_{dc}/3$$.

Six-step operation jumps from corner to corner of this hexagon. The picture returns in lesson 3.

## Worked example

DC link $$V_{dc}$$ = 800 V, state V2 = (1, 1, 0).

1. Pole voltages: $$v_{aO} = v_{bO}$$ = +400 V, $$v_{cO}$$ = −400 V.
2. Line voltages: $$v_{ab}$$ = 0 V, $$v_{bc}$$ = +800 V, $$v_{ca}$$ = −800 V. They add up to zero.
3. Phase voltages: $$v_{an} = v_{bn}$$ = 800 × (2 − 1 − 0)/3 = +267 V and $$v_{cn}$$ = 800 × (0 − 1 − 1)/3 = −533 V.
4. Common-mode voltage: $$v_{nO}$$ = (400 + 400 − 400)/3 = +133 V. Check: $$v_{an} + v_{nO}$$ = 267 + 133 = 400 V = $$v_{aO}$$.

In six-step operation this DC link gives a phase fundamental of 509.3 V peak and a line fundamental of 623.8 V RMS. The line voltage has 653.2 V RMS in total, so its total harmonic distortion (harmonics relative to the fundamental) is 31.1 %; the fifth harmonic alone is 124.8 V RMS.

These are results of an ideal-switch model, not measurements.

## Try it

```sh
python labs/power-electronics/inverter_switching_states.py
python labs/power-electronics/inverter_switching_states.py --v-dc 600
```

The script prints the state table and the six-step figures above as JSON and needs only Python 3.10 or newer. Predict first: by what factor do all voltages change when the DC link falls from 800 V to 600 V?

## Check yourself

1. Which states give $$v_{ab}$$ = +$$V_{dc}$$?
2. A leg is at $$s_a = 1$$. Can you tell $$v_{an}$$ without knowing the other two legs?
3. In state (1, 0, 0) with $$V_{dc}$$ = 600 V, what are $$v_{an}$$ and $$v_{bn}$$?
4. Why is there no third harmonic in the phase voltage of six-step operation, although the pole voltage is a square wave?
5. A 400 V (line-to-line RMS) motor is fed in six-step operation. What DC-link voltage is needed?

<details markdown="1"><summary>Answers</summary>

1. Those with $$s_a = 1$$ and $$s_b = 0$$: V1 (1, 0, 0) and V6 (1, 0, 1).
2. No. $$v_{aO}$$ is fixed at +$$V_{dc}/2$$, but $$v_{an}$$ depends on all three legs: it is $$2V_{dc}/3$$, $$V_{dc}/3$$ or 0.
3. $$v_{an}$$ = 600 × 2/3 = +400 V and $$v_{bn}$$ = 600 × (−1)/3 = −200 V.
4. The third harmonics of the three square waves are in phase with each other. An equal part of all three pole voltages is common-mode voltage: it moves the star point and cancels in line and phase voltages.
5. From $$V_{ll,1} = \sqrt 6\,V_{dc}/\pi$$: $$V_{dc}$$ = 400 × π/√6 = 513 V.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) models this bridge as its three-phase inverter unit: the same switch states $$s \in \{0, 1\}$$ and the same expression for the phase voltage drive its switched model and its generated ngspice circuit. The next lessons use that package to check their numbers. It implements sine-triangle PWM only: the injection and space-vector modulation of lesson 3 are not in the AIPE tool today.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: the chapter on switch-mode DC-AC inverters.
- D. G. Holmes and T. A. Lipo, *Pulse Width Modulation for Power Converters: Principles and Practice*, Wiley-IEEE Press, 2003.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/
- MIT 6.334 — Power Electronics (Spring 2007), https://ocw.mit.edu/courses/6-334-power-electronics-spring-2007/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Power factor correction with a boost rectifier](/academy/power-electronics/power-factor-correction-boost-rectifier/). Next: [Sine-triangle PWM](/academy/power-electronics/sine-triangle-pwm/).
