---
academic_references:
- mit-6-691-2006
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/dynamics-and-stability/voltage-stability-and-the-pv-curve.md
concept: voltage-stability-and-the-pv-curve
covers: []
domain: power-systems
en_url: /academy/power-systems/voltage-stability-and-the-pv-curve/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_voltage_stability.py
labs:
- labs/power-systems/ps_voltage_stability.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.stability
next_links:
- title: 'Frequency control: inertia, droop and bringing the frequency back'
  url: /academy/power-systems/frequency-control-and-droop/
permalink: /academy/power-systems/voltage-stability-and-the-pv-curve/
prerequisite_links:
- title: 'Newton-Raphson power flow: voltages, flows and losses'
  url: /academy/power-systems/newton-raphson-power-flow/
- title: Three-phase faults and the short-circuit level
  url: /academy/power-systems/symmetrical-fault-currents/
render_with_liquid: false
source_path: curriculum/power-systems/dynamics-and-stability/voltage-stability-and-the-pv-curve.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 19b7a260091f0119cd60b48563991b92393a504507f3464de6357d8c1928cd05
title: 'Voltage stability: how much power a feeder can deliver'
track: dynamics-and-stability
translation_status: original
translations:
  en: /academy/power-systems/voltage-stability-and-the-pv-curve/
  zh: /academy/power-systems/voltage-stability-and-the-pv-curve-zh/
zh_url: /academy/power-systems/voltage-stability-and-the-pv-curve-zh/
---

<p class="academy-lesson-position">Lesson 2 of 2 · Power system stability and dynamics</p>

A feeder loses voltage as it is loaded, and a load that insists on its power answers a lower voltage with more current. This lesson draws the curve of voltage against delivered power and finds the power beyond which no voltage will do.

## What you will be able to do

- Derive the voltage at the end of a feeder as a function of the power delivered and draw the curve.
- Find the largest power a feeder can deliver at a given power factor and the voltage at which it does, and relate that limit to the short-circuit power of the bus.
- Explain what reactive support does to the limit, and what a constant-power load does beyond it.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/dynamics-and-stability/ps12-circuit.narrow.svg"><img src="/assets/academy/power-systems/dynamics-and-stability/ps12-circuit.svg" alt="A circuit from top to bottom: a voltage source of 1 per unit feeds one impedance, whose lower end is bus 3; at the bus a load draws the power p plus j q, and an arrow beside the impedance marks the current" loading="lazy"></picture></figure>

*Figure 1. Bus 3 of the course network as its load sees it: one source behind one impedance.*

Seen from bus 3, the network is a source $$E$$ of 1 pu behind an impedance $$z = r + jx$$. Here $$z$$ is the grid, T1 and cable A in series, 0.0900 + j0.0637 pu: the impedance of [the fault study](/academy/power-systems/symmetrical-fault-currents/), which gave the bus a short-circuit power of 907 kVA. The converter at bus 4 and cable B are left out.

The load draws the power $$p + jq$$ at the voltage $$V$$ of the bus, in per unit on 100 kVA, whatever that voltage is. Every value is assumed.

## Two voltages for one power

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/dynamics-and-stability/ps12-curve.narrow.svg"><img src="/assets/academy/power-systems/dynamics-and-stability/ps12-curve.svg" alt="A curve shaped like a nose lying on its side: the upper branch falls from 1 per unit at no load, the lower branch rises from zero, and the two meet at the nose; a dashed vertical line at the load of the design crosses the curve twice" loading="lazy"></picture></figure>

*Figure 2. Voltage of bus 3 against the power delivered at a power factor of 0.9 lagging; a calculation.*

Put $$V$$ on the real axis. The load current is $$I = (p - jq)/V$$ and the source is $$E = V + zI$$, whose magnitude gives

$$
E^2 = \left(V + \frac{rp + xq}{V}\right)^2
$$

$$
{} + \left(\frac{xp - rq}{V}\right)^2
$$

Multiplied by $$V^2$$ this is a quadratic in the square of the voltage:

$$
V^4 - \left(E^2 - 2\,(rp + xq)\right)V^2
$$

$$
{} + \lvert z \rvert^2\,(p^2 + q^2) = 0
$$

It has two solutions. For the load of the design, 40 kW at a power factor of 0.9 lagging, they are 0.949 pu and 0.052 pu: a high voltage with a small current, or the reverse. The upper one is below the 0.963 pu of [the cable lesson](/academy/power-systems/lines-and-cables/), cable A alone: here the grid and T1 are in the path too.

As the power grows the two approach, and at 205.4 kW they meet at 0.502 pu, the nose of the curve. Beyond it there is no real solution.

## The limit and the short-circuit power

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/dynamics-and-stability/ps12-limit.narrow.svg"><img src="/assets/academy/power-systems/dynamics-and-stability/ps12-limit.svg" alt="Five horizontal bars on one scale: the short-circuit power of bus 3 is the longest; the limit behind a pure reactance at unity power factor is half as long; the two limits of this path are about a quarter as long; the load of the design is the shortest" loading="lazy"></picture></figure>

*Figure 3. The short-circuit power of bus 3, the largest power the bus can draw, and the load.*

Let $$\theta$$ be the angle of $$z$$ and $$\varphi$$ the angle by which the load current lags, both in degrees. The short-circuit power is $$S_{sc} = E^2/\lvert z \rvert$$, and setting the two solutions equal gives the apparent power and the voltage at the nose:

$$
S_{max} = \frac{S_{sc}}{2\,\bigl(1 + \cos(\theta - \varphi)\bigr)}
$$

$$
V_{nose} = \frac{E}{2\cos\frac{\theta - \varphi}{2}}
$$

The limit is a share of the short-circuit power, set by the angle between the two impedances. Behind a pure reactance, at unity power factor, that angle is 90° and the limit is half the short-circuit power; a leading load can take more. Here $$\theta$$ = 35.3° and $$\varphi$$ = 25.8° lie close together: 228.2 kVA, 25.2 % of it.

At the nose the impedance of the load has the magnitude of $$z$$.

## Reactive support

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps12-power-factor&quot;,&quot;id&quot;:&quot;load-power-factor&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Power factor seen by the feeder&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps12-power-factor.f01&quot;,&quot;value&quot;:&quot;0.80 lagging&quot;,&quot;alt&quot;:&quot;Power factor 0.80 lagging: the nose of the curve lies at 181.4 kW and 0.500 pu; the apparent power there is 226.7 kVA, 25.0 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;181.4 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.500 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;25.0 %&quot;]]},{&quot;frame&quot;:&quot;ps12-power-factor.f02&quot;,&quot;value&quot;:&quot;0.85 lagging&quot;,&quot;alt&quot;:&quot;Power factor 0.85 lagging: the nose of the curve lies at 192.9 kW and 0.500 pu; the apparent power there is 226.9 kVA, 25.0 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;192.9 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.500 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;25.0 %&quot;]]},{&quot;frame&quot;:&quot;ps12-power-factor&quot;,&quot;value&quot;:&quot;0.90 lagging&quot;,&quot;alt&quot;:&quot;Power factor 0.90 lagging: the nose of the curve lies at 205.4 kW and 0.502 pu; the apparent power there is 228.2 kVA, 25.2 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;205.4 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.502 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;25.2 %&quot;]]},{&quot;frame&quot;:&quot;ps12-power-factor.f04&quot;,&quot;value&quot;:&quot;0.95 lagging&quot;,&quot;alt&quot;:&quot;Power factor 0.95 lagging: the nose of the curve lies at 220.2 kW and 0.506 pu; the apparent power there is 231.8 kVA, 25.6 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;220.2 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.506 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;25.6 %&quot;]]},{&quot;frame&quot;:&quot;ps12-power-factor.f05&quot;,&quot;value&quot;:&quot;0.98 lagging&quot;,&quot;alt&quot;:&quot;Power factor 0.98 lagging: the nose of the curve lies at 232.1 kW and 0.511 pu; the apparent power there is 236.8 kVA, 26.1 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;232.1 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.511 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;26.1 %&quot;]]},{&quot;frame&quot;:&quot;ps12-power-factor.f06&quot;,&quot;value&quot;:&quot;1.00&quot;,&quot;alt&quot;:&quot;Power factor 1.00: the nose of the curve lies at 249.7 kW and 0.525 pu; the apparent power there is 249.7 kVA, 27.5 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;249.7 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.525 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;27.5 %&quot;]]},{&quot;frame&quot;:&quot;ps12-power-factor.f07&quot;,&quot;value&quot;:&quot;0.98 leading&quot;,&quot;alt&quot;:&quot;Power factor 0.98 leading: the nose of the curve lies at 263.7 kW and 0.545 pu; the apparent power there is 269.1 kVA, 29.7 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;263.7 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.545 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;29.7 %&quot;]]},{&quot;frame&quot;:&quot;ps12-power-factor.f08&quot;,&quot;value&quot;:&quot;0.95 leading&quot;,&quot;alt&quot;:&quot;Power factor 0.95 leading: the nose of the curve lies at 270.1 kW and 0.560 pu; the apparent power there is 284.3 kVA, 31.4 % of the short-circuit power of the bus.&quot;,&quot;readouts&quot;:[[&quot;Largest power&quot;,&quot;270.1 kW&quot;],[&quot;Voltage at the limit&quot;,&quot;0.560 pu&quot;],[&quot;Share of the short-circuit power&quot;,&quot;31.4 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/dynamics-and-stability/ps12-power-factor.narrow.svg"><img src="/assets/academy/power-systems/dynamics-and-stability/ps12-power-factor.svg" alt="Eight nose-shaped curves that start together at 1 per unit; the further the power factor moves from lagging to leading, the further right and the higher the nose lies; the curve for 0.9 lagging is drawn thick" loading="lazy"></picture></figure>

*Figure 4. The curve of bus 3 for eight power factors from 0.80 lagging to 0.95 leading. On the AIPE website the power factor can be changed.*

A capacitor bank, the excitation of a generator or a converter at the bus supplies reactive power there, and the feeder sees a load of a smaller $$\varphi$$. Supplying all the reactive power of the load is a variation made in the lab, not part of the design: the limit rises to 249.7 kW at 0.525 pu.

Supplying more makes the bus leading: at 0.95 leading the limit is 270.1 kW at 0.560 pu. The gain is modest, because this path has more resistance than reactance and reactive power cannot cancel a drop across resistance.

## What binds first

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/dynamics-and-stability/ps12-binding.narrow.svg"><img src="/assets/academy/power-systems/dynamics-and-stability/ps12-binding.svg" alt="The upper branch of the curve from no load to the nose with four points marked: where the voltage reaches the dashed lower edge of the band, where the current reaches the rated current of the transformer, where it reaches the rating of the cable, and the nose far to the right" loading="lazy"></picture></figure>

*Figure 5. The upper solutions of bus 3 and the power at which each limit of the design is reached.*

The limit is 5.1 times the load. Long before it the limits of the design bind: the voltage band of 5 %, which is assumed and no standard's, the rated current of T1 and the rating of the cable, 200 A.

The voltage reaches 0.95 pu at 39.3 kW, just below the load: with the reactance of the grid and without the converter, the load stands a little outside the band. The current reaches the 144.3 A of T1 at 80.2 kW and the rating of the cable at 105.9 kW; at the nose it would be 657 A.

Here the band and the ratings decide. The nose decides where the source impedance is large against the load: a long line, a weak grid.

## Beyond the nose

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/dynamics-and-stability/ps12-load.narrow.svg"><img src="/assets/academy/power-systems/dynamics-and-stability/ps12-load.svg" alt="The nose-shaped curve with five load lines: a vertical line at the load of the design crosses it twice, a dashed vertical line to the right of the nose does not cross it, and three parabolas through the origin cross it once each, on the upper branch, at the nose and on the lower branch" loading="lazy"></picture></figure>

*Figure 6. Loads of constant power and of constant impedance drawn against the curve of bus 3; the loads are variations.*

A load of constant impedance draws power with the square of its voltage. Its line crosses the curve exactly once, so it always finds a voltage.

A load of constant power is a vertical line. At 220 kW, beyond the nose, it crosses nothing, and [the power flow](/academy/power-systems/newton-raphson-power-flow/) does not converge. Solved without the converter, it stops 0.04 % below the lab's limit for its own path, 210.2 kW.

A drive or a tap changer restores power: when the voltage falls it draws more current. That deepens the drop, and beyond the nose nothing ends the fall: voltage collapse.

## Worked example

Bus 3 of the course network, the source at 1 pu, the converter left out; every value is assumed.

1. The source: the bus stands behind 0.0900 + j0.0637 pu, a short-circuit power of 907 kVA.
2. The load, 40 kW at a power factor of 0.9 lagging: the quadratic gives 0.949 pu and 0.052 pu.
3. The limit: the apparent power at the nose is 228.2 kVA, 25.2 % of the short-circuit power. That is 205.4 kW at 0.502 pu, 5.1 times the load.
4. With unity power factor at the bus the limit is 249.7 kW.
5. Before the nose the voltage leaves the band at 39.3 kW, the current reaches the rated current of T1 at 80.2 kW and the rating of the cable at 105.9 kW.

Model results from assumed data, not a measurement.

## Try it

```sh
python labs/power-systems/ps_voltage_stability.py
python labs/power-systems/ps_voltage_stability.py --compensation 1
python labs/power-systems/ps_voltage_stability.py --power 220e3
```

The script needs only Python. It compares its limit with the point at which the power flow stops.

Predict first: the third command asks for 220 kW. What does the lab answer, and what when `--compensation 1` is added?

## Check yourself

1. A bus has a short-circuit power of 2 MVA behind a pure reactance. What is the largest power a load at unity power factor can draw, and at what voltage?
2. At 40 kW the lower solution of bus 3 is 0.052 pu. What current flows there, and how does it compare with the upper solution?
3. Bus 2 of the course network stands behind 0.0100 + j0.0437 pu, a short-circuit power of 2.229 MVA. Find its limit at a power factor of 0.9 lagging.
4. Compensating the load of bus 3 to unity power factor raises the limit by how much? Why not by more?
5. The power flow of the course network, solved without the converter, stops near 210 kW and not at 205 kW. Why?

<details markdown="1"><summary>Answers</summary>

1. Half the short-circuit power, 1000 kW, at $$E/\sqrt{2}$$ = 0.707 pu: the angle between the two impedances is 90°.
2. 1242 A against 67.6 A, 18 times as much, because the voltage is that many times smaller. Nearly all the voltage of the source lies across $$z$$.
3. $$\theta$$ = 77.1° and $$\varphi$$ = 25.8°, so $$S_{max}$$ = 685.7 kVA, 30.8 % of the short-circuit power: 617.1 kW at 0.555 pu.
4. From 205.4 kW to 249.7 kW, 22 % more. The path has more resistance than reactance, and reactive power does nothing to the drop that active power causes across the resistance.
5. The power flow holds bus 1 at 1 pu, so its path has no reactance of the grid: 0.0900 + j0.0587 pu. Its limit is 210.2 kW.

</details>

## Where AIPE uses this

No AIPE tool computes a voltage-stability limit yet. The source impedance and the limits are those of the course network in `labs/power-systems/network_design.py`.

## Sources

Further reading; nothing below is reproduced here.

- MIT 6.691 — Seminar in Electric Power Systems (Spring 2006), https://ocw.mit.edu/courses/6-691-seminar-in-electric-power-systems-spring-2006/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [The swing equation and the equal-area criterion](/academy/power-systems/swing-equation-and-equal-area-criterion/). Next: [Frequency control: inertia, droop and bringing the frequency back](/academy/power-systems/frequency-control-and-droop/).
