---
academic_references:
- mit-18-01sc-2010
- mit-18-03sc-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/mathematics/rates-areas-and-first-order-equations.md
concept: rates-areas-and-first-order-equations
covers: []
domain: foundations
en_url: /academy/foundations/rates-areas-and-first-order-equations/
estimated_time: 40
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/rates_and_areas.py
labs:
- labs/foundations/rates_and_areas.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: beginner
math: true
module: f.calculus
next_links:
- title: Capacitors, inductors and RC/RL transients
  url: /academy/foundations/capacitors-inductors-and-rc-rl-transients/
permalink: /academy/foundations/rates-areas-and-first-order-equations/
prerequisite_links:
- title: 'DC circuit fundamentals: voltage, current, power and the circuit laws'
  url: /academy/foundations/dc-circuit-fundamentals/
render_with_liquid: false
source_path: curriculum/foundations/mathematics/rates-areas-and-first-order-equations.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 20de017426936aa1112bcb8e3c3f2db916852f93c162de1de730137aa1d44f66
title: Rates, areas and first-order equations
track: mathematics
translation_status: original
translations:
  en: /academy/foundations/rates-areas-and-first-order-equations/
  zh: /academy/foundations/rates-areas-and-first-order-equations-zh/
zh_url: /academy/foundations/rates-areas-and-first-order-equations-zh/
---

> Module: `f.calculus` · Calculus and differential equations, lesson 1 · Level: beginner · Suggested time: 40 minutes · Lab: `labs/foundations/rates_and_areas.py`

Power electronics is read off waveforms. Almost everything read off them is one of two things: how steep a curve is, or how much area lies under it.

## What you will be able to do

- Read the slope of a waveform as a rate, with its unit.
- Read the area under a waveform as what has accumulated, and find an average from it.
- Sketch and compute a quantity whose rate is proportional to its distance from an end value.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a1-slope-and-area.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a1-slope-and-area.svg" alt="Two curves over the same 12 milliseconds: a current that rises to 2 A, stays and falls, and below it the charge that has passed so far, which ends at 18 millicoulombs" loading="lazy"></picture></figure>

*Figure 1. A current and the charge it has moved. Each curve can be found from the other.*

## Slope is a rate

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a1-slope.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a1-slope.svg" alt="The current with two triangles drawn on it: 2 A in 4 milliseconds on the rise, 2 A in 2 milliseconds on the fall" loading="lazy"></picture></figure>

*Figure 2. Reading a slope: a rise divided by the time it takes.*

The slope of a curve says how fast the quantity changes. Take any two points on a straight piece and divide the change by the time between them:

$$
\text{slope} = \frac{\Delta x}{\Delta t}
$$

Its unit is the unit of the quantity per second. On a curved piece the slope changes from point to point, and the slope at one point is that of the tangent there. This slope at a point is the derivative, written $$\mathrm{d}x/\mathrm{d}t$$.

## Area is what has accumulated

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a1-area.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a1-area.svg" alt="The area under the current cut into a triangle of 4 millicoulombs, a rectangle of 12 and a triangle of 2, with the average current of 1.5 A as a dashed line" loading="lazy"></picture></figure>

*Figure 3. The area under the current, piece by piece, and the average.*

A current is a rate: charge per second. Over a short time the charge that passes is the current times that time, a thin strip under the curve. All strips together are the area under the curve, the integral:

$$
Q = \int_0^{t} i\,\mathrm{d}t
$$

For straight pieces the area is a sum of rectangles and triangles. Dividing the area by the time gives the average: the constant value with the same area.

Slope and area undo each other. The lower curve of Figure 1 is the area under the upper one, and the upper curve is the slope of the lower one.

## A rate that depends on the quantity itself

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a1-rate-proportional.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a1-rate-proportional.svg" alt="A temperature falling from 90 to 25 degrees, with short tangent lines that are steep at the start and flatter later" loading="lazy"></picture></figure>

*Figure 4. Cooling towards the surrounding air: the slope shrinks with the distance that is left.*

A warm part loses heat faster the warmer it is than its surroundings. Its rate of change is proportional to its distance from the end value $$x_\infty$$:

$$
\frac{\mathrm{d}x}{\mathrm{d}t} = -\frac{x - x_\infty}{\tau}
$$

The constant $$\tau$$ is a time, and the minus sign makes the quantity move towards its end value. This is a first-order differential equation: it gives the slope, not the curve. A capacitor charging through a resistor and an inductor current settling follow the same equation.

## The time constant

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a1-time-constant.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a1-time-constant.svg" alt="The cooling curve with a dashed straight line from its start that reaches the end value after 120 seconds, and marks at 48.9, 28.2 and 25.4 degrees" loading="lazy"></picture></figure>

*Figure 5. The time constant read from the curve.*

The curve that satisfies the equation is an exponential that starts at $$x_0$$:

$$
x(t) = x_\infty + (x_0 - x_\infty)\,e^{-t/\tau}
$$

The time constant $$\tau$$ can be read from the curve in two ways. A straight line with the starting slope reaches the end value after $$\tau$$, and after $$\tau$$ the curve itself has covered 63 % of the way.

After five time constants less than 1 % is left, which for most purposes is the end. The time in which the distance shrinks from $$d_0$$ to $$d$$ is $$\tau\ln(d_0/d)$$.

## Solving by stepping

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;a1-stepping&quot;,&quot;id&quot;:&quot;steps&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Number of steps&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;a1-stepping.f01&quot;,&quot;value&quot;:&quot;2 steps&quot;,&quot;alt&quot;:&quot;2 steps of 60 seconds: the chain of straight pieces ends at 41.2 degrees, the exact curve at 48.9; the chain is 7.7 kelvin too low.&quot;,&quot;readouts&quot;:[[&quot;Stepped&quot;,&quot;41.2 °C&quot;],[&quot;Exact&quot;,&quot;48.9 °C&quot;],[&quot;Off by&quot;,&quot;−7.7 K&quot;]]},{&quot;frame&quot;:&quot;a1-stepping.f02&quot;,&quot;value&quot;:&quot;5 steps&quot;,&quot;alt&quot;:&quot;5 steps of 24 seconds: the chain of straight pieces ends at 46.3 degrees, the exact curve at 48.9; the chain is 2.6 kelvin too low.&quot;,&quot;readouts&quot;:[[&quot;Stepped&quot;,&quot;46.3 °C&quot;],[&quot;Exact&quot;,&quot;48.9 °C&quot;],[&quot;Off by&quot;,&quot;−2.6 K&quot;]]},{&quot;frame&quot;:&quot;a1-stepping&quot;,&quot;value&quot;:&quot;10 steps&quot;,&quot;alt&quot;:&quot;10 steps of 12 seconds: the chain of straight pieces ends at 47.7 degrees, the exact curve at 48.9; the chain is 1.2 kelvin too low.&quot;,&quot;readouts&quot;:[[&quot;Stepped&quot;,&quot;47.7 °C&quot;],[&quot;Exact&quot;,&quot;48.9 °C&quot;],[&quot;Off by&quot;,&quot;−1.2 K&quot;]]},{&quot;frame&quot;:&quot;a1-stepping.f04&quot;,&quot;value&quot;:&quot;20 steps&quot;,&quot;alt&quot;:&quot;20 steps of 6 seconds: the chain of straight pieces ends at 48.3 degrees, the exact curve at 48.9; the chain is 0.6 kelvin too low.&quot;,&quot;readouts&quot;:[[&quot;Stepped&quot;,&quot;48.3 °C&quot;],[&quot;Exact&quot;,&quot;48.9 °C&quot;],[&quot;Off by&quot;,&quot;−0.6 K&quot;]]},{&quot;frame&quot;:&quot;a1-stepping.f05&quot;,&quot;value&quot;:&quot;50 steps&quot;,&quot;alt&quot;:&quot;50 steps of 2.4 seconds: the chain of straight pieces ends at 48.7 degrees, the exact curve at 48.9; the chain is 0.2 kelvin too low.&quot;,&quot;readouts&quot;:[[&quot;Stepped&quot;,&quot;48.7 °C&quot;],[&quot;Exact&quot;,&quot;48.9 °C&quot;],[&quot;Off by&quot;,&quot;−0.2 K&quot;]]},{&quot;frame&quot;:&quot;a1-stepping.f06&quot;,&quot;value&quot;:&quot;100 steps&quot;,&quot;alt&quot;:&quot;100 steps of 1.2 seconds: the chain of straight pieces ends at 48.8 degrees, the exact curve at 48.9; the chain is 0.1 kelvin too low.&quot;,&quot;readouts&quot;:[[&quot;Stepped&quot;,&quot;48.8 °C&quot;],[&quot;Exact&quot;,&quot;48.9 °C&quot;],[&quot;Off by&quot;,&quot;−0.1 K&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/storage-and-waveforms/a1-stepping.narrow.svg"><img src="/assets/academy/foundations/storage-and-waveforms/a1-stepping.svg" alt="The first 120 seconds of the cooling: the exact curve and a chain of ten straight pieces that follows it slightly below" loading="lazy"></picture></figure>

*Figure 6. Ten steps against the exact curve. On the AIPE website the number of steps can be changed.*

The equation can also be taken at its word. Compute the slope now, move along it for a short step, and repeat. The shorter the step, the closer the chain of straight pieces comes to the exact curve; this is the idea behind every circuit simulator.

## Worked example

A current rises from zero in a straight line to 2 A in 4 ms, stays there for 6 ms and falls back to zero in 2 ms. Separately, a part at 90 °C cools in air at 25 °C with a time constant of 120 s.

1. Slopes: 2 A in 4 ms is 500 A/s on the rise; on the fall it is −1000 A/s.
2. Areas: 4 mC + 12 mC + 2 mC = 18 mC of charge.
3. Average: 18 mC in 12 ms is 1.5 A.
4. Cooling, first instant: the distance to the end value is 65 K, so the rate is 65 K/120 s = 0.54 K/s downward.
5. After 120 s: 25 °C + 65 K × $$e^{-1}$$ = 48.9 °C.
6. By stepping, ten steps of 12 s end at 47.7 °C, 1.2 K too low. A hundred steps are ten times closer.

A calculation on ideal shapes, not a measurement.

## Try it

```sh
python labs/foundations/rates_and_areas.py
python labs/foundations/rates_and_areas.py --tau 60
python labs/foundations/rates_and_areas.py --rise-time 0.001 --fall-time 0.001
```

The script needs only Python. Its output is long because it carries the curves; the numbers of this lesson stand at the head of `waveform` and of `first_order`, where `time_to_threshold` is the time to reach 40 °C.

It checks that the slope of the accumulated charge returns the current, and that smaller steps come closer to the exponential. Predict first: with half the time constant, as in the second command, how long does the part take to reach 40 °C?

## Check yourself

1. A voltage rises in a straight line from 3 V to 15 V in 4 ms. What is its slope?
2. A current is 3 A for 2 s and then 1 A for 6 s. How much charge has passed, and what is the average current?
3. A quantity starts at 100, ends at 20 and has a time constant of 5 s. What is its slope at the start, and its value after 5 s?
4. The part of the worked example is at 90 °C. How long does it take to reach 40 °C?
5. Why is "five time constants" used as the end of a transient, and not one?

<details markdown="1"><summary>Answers</summary>

1. 12 V in 4 ms: 3 V/ms, which is 3000 V/s.
2. 3 A × 2 s + 1 A × 6 s = 12 C. Average: 12 C/8 s = 1.5 A.
3. Slope: −(100 − 20)/5 s = −16 per second. After one time constant 63.2 % of the 80 is covered and 36.8 % is left: 20 + 80 × 0.368 = 49.4.
4. $$t = \tau \ln\frac{65}{15}$$ = 120 s × 1.466 = 176 s: the distance has to shrink from 65 K to 15 K.
5. After one time constant 37 % of the distance is still left. After five, $$e^{-5}$$ = 0.7 % is left, which for most purposes is the end.

</details>

## Where AIPE uses this

The AIPE labs that simulate in time step a circuit or a thermal network forward in the way of Figure 6, with shorter steps and a better rule for each step. The same exponential returns as the charging of a capacitor in the next lesson and as the heating of a junction in [Transient thermal design](/academy/power-electronics/transient-thermal-design/). No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- G. Strang, *Calculus*, 3rd edition, Wellesley-Cambridge Press, 2017: the chapters on derivatives, integrals and exponentials.
- MIT 18.01SC — Single Variable Calculus (Fall 2010), https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/
- MIT 18.03SC — Differential Equations (Fall 2011), https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Node, mesh and equivalent-circuit methods](/academy/foundations/circuit-analysis-methods/). Next: [Capacitors, inductors and RC/RL transients](/academy/foundations/capacitors-inductors-and-rc-rl-transients/).
