---
academic_references:
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/ac-power-networks/lines-and-cables.md
concept: lines-and-cables
covers: []
domain: power-systems
en_url: /academy/power-systems/lines-and-cables/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_lines.py
labs:
- labs/power-systems/ps_lines.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.components
next_links:
- title: 'Transformers in the network: connections, vector groups and taps'
  url: /academy/power-systems/three-phase-transformer-connections/
permalink: /academy/power-systems/lines-and-cables/
prerequisite_links:
- title: 'The network in per unit: from single-line diagram to impedance diagram'
  url: /academy/power-systems/per-unit-network-and-single-line-diagram/
render_with_liquid: false
source_path: curriculum/power-systems/ac-power-networks/lines-and-cables.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: de3ab1d817927553ed60e4ea3ca751426246773e268f57ef3e24a9968160894b
title: 'Lines and cables: resistance, reactance and voltage drop'
track: ac-power-networks
translation_status: original
translations:
  en: /academy/power-systems/lines-and-cables/
  zh: /academy/power-systems/lines-and-cables-zh/
zh_url: /academy/power-systems/lines-and-cables-zh/
---

<p class="academy-lesson-position">Lesson 1 of 1 · Power system components, transmission and distribution</p>

Every kilowatt that reaches a load has passed through a conductor, and the conductor takes its share: some voltage and some power. This lesson finds both from the power a feeder carries, and shows why a low-voltage cable and a high-voltage line answer differently to the same load.

## What you will be able to do

- Compute the series impedance and the charging power of a cable from its data per kilometre, and decide when the capacitance may be left out.
- Find the voltage drop and the loss of a feeder from the power it carries, from the phasor diagram and from the approximation r p + x q.
- Explain why the ratio of resistance to reactance decides whether active or reactive power moves the voltage, and check a feeder against its current rating and a voltage band.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-cable.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-cable.svg" alt="A circuit of one phase of a cable: between the sending end and the far end a resistance and a reactance in series in the upper conductor, the neutral below, and a dashed capacitor across each end; arrows mark the voltage of each end and the current" loading="lazy"></picture></figure>

*Figure 1. One phase of cable A: resistance and reactance in series, and the capacitance, which is left out.*

A cable is described per kilometre and per phase: a series resistance, a series reactance and a capacitance to neutral. The cable of the course network has 0.32 + j0.08 Ω/km and 0.30 μF/km. These are assumed values that describe no product; multiplied by the length they give the circuit of Figure 1.

The capacitance draws a charging current even without a load. With the capacitance $$C$$ per phase, in F, the line-to-line voltage $$V$$, in V, and the angular frequency $$\omega$$, in rad/s, its reactive power in var, for the three phases together, is

$$
Q_c = \omega\,C\,V^2
$$

For cable A that is 6.0 var, against the 19.4 kvar that the load draws: the capacitance is left out, and the series impedance alone remains. It grows with the length and the square of the voltage: at 11 kV the same capacitance would give 4.56 kvar.

## The drop as phasors

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-drop.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-drop.svg" alt="A phasor diagram of three arrows: the drop across the resistance points down to the right along the current, the drop across the reactance stands on its tip a quarter turn ahead, and their sum, the voltage drop, lies a little below the horizontal axis" loading="lazy"></picture></figure>

*Figure 2. The voltage drop of cable A, enlarged at the tips of the two voltage phasors; a calculation.*

Let the load draw the current $$I$$ at the far-end voltage $$V_2$$. With the series impedance $$r + jx$$, all in per unit, the sending-end voltage is

$$
V_1 = V_2 + (r + jx)\,I
$$

The difference $$\Delta V = V_1 - V_2$$ is the voltage drop, a phasor. The loss of voltage is the difference of the two magnitudes, which is what matters to a load.

Figure 2 enlarges the place where the two tips lie. The drop across the resistance points along the current, which lags the voltage, and the drop across the reactance stands a quarter turn ahead. Their sum, 3.66 % of nominal voltage, lies only 11.8° below the direction of $$V_2$$, so the magnitude grows by 3.59 %, and the sending end is 0.41° behind the far end.

## The rule r p + x q

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-approximation.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-approximation.svg" alt="Three horizontal bars in per cent of nominal voltage: the first is made of a long part from the resistance and the active power and a short part from the reactance and the reactive power; the second, the exact loss of magnitude, is equally long; the third, the drop of the phasors, is slightly longer" loading="lazy"></picture></figure>

*Figure 3. The two terms of the approximation, the exact loss of voltage and the drop of the phasors for cable A.*

Write the load as $$p + jq$$ in per unit and let $$V_2$$ be 1 pu on the real axis. Then $$I = p - jq$$, and the drop splits into a part along the voltage and a part across it:

$$
\Delta V = (r p + x q) + j\,(x p - r q)
$$

A small part across a long phasor hardly changes its length. In a resistive cable $$x p - r q$$ is negative, which is why the sending end lags. The loss of voltage is the part along the voltage:

$$
\lvert V_1 \rvert - \lvert V_2 \rvert \approx r p + x q
$$

The power lost in the cable is the resistance times the square of the current:

$$
P_{loss} = r\,\lvert I \rvert^2 = r\,\frac{p^2 + q^2}{\lvert V_2 \rvert^2}
$$

## Which power moves the voltage

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-ratio.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-ratio.svg" alt="Four stacked bars: for this cable the part from the active power is long and the part from the reactive power short, and compensating the reactive power changes little; for a line with resistance and reactance exchanged the part from the reactive power is the longer one, and compensating it removes most of the loss of voltage" loading="lazy"></picture></figure>

*Figure 4. The same load over this cable and over a line with resistance and reactance exchanged, with and without the reactive power of the load.*

The rule says it directly: resistance acts on active power, reactance on reactive power. This cable has four times as much resistance as reactance. Active power causes nearly all of its loss of voltage, and compensating the reactive power of the load only brings it from 3.59 % to 3.20 %.

Exchange the two values per kilometre, as in an overhead line at higher voltage. This is a variation made in the lab, not part of the design. The same load now loses 2.39 %, and 0.85 % once its reactive power is compensated.

In a network of reactances the voltage is held with reactive power. In a low-voltage cable network it follows the active power.

## Length, band and rating

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps02-length&quot;,&quot;id&quot;:&quot;cable-length&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Length of the cable&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps02-length.f01&quot;,&quot;value&quot;:&quot;100 m&quot;,&quot;alt&quot;:&quot;Cable of 100 m, sending end at nominal voltage: voltage drop 0.92 %, far end at 0.991 pu, inside the band; loss 0.40 kW, current 64.7 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.991 pu&quot;],[&quot;Loss in the cable&quot;,&quot;0.40 kW&quot;],[&quot;Against the voltage band&quot;,&quot;inside the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f02&quot;,&quot;value&quot;:&quot;200 m&quot;,&quot;alt&quot;:&quot;Cable of 200 m, sending end at nominal voltage: voltage drop 1.87 %, far end at 0.982 pu, inside the band; loss 0.82 kW, current 65.3 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.982 pu&quot;],[&quot;Loss in the cable&quot;,&quot;0.82 kW&quot;],[&quot;Against the voltage band&quot;,&quot;inside the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f03&quot;,&quot;value&quot;:&quot;300 m&quot;,&quot;alt&quot;:&quot;Cable of 300 m, sending end at nominal voltage: voltage drop 2.83 %, far end at 0.972 pu, inside the band; loss 1.25 kW, current 66.0 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.972 pu&quot;],[&quot;Loss in the cable&quot;,&quot;1.25 kW&quot;],[&quot;Against the voltage band&quot;,&quot;inside the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length&quot;,&quot;value&quot;:&quot;400 m&quot;,&quot;alt&quot;:&quot;Cable of 400 m, sending end at nominal voltage: voltage drop 3.81 %, far end at 0.963 pu, inside the band; loss 1.71 kW, current 66.6 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.963 pu&quot;],[&quot;Loss in the cable&quot;,&quot;1.71 kW&quot;],[&quot;Against the voltage band&quot;,&quot;inside the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f05&quot;,&quot;value&quot;:&quot;500 m&quot;,&quot;alt&quot;:&quot;Cable of 500 m, sending end at nominal voltage: voltage drop 4.81 %, far end at 0.953 pu, inside the band; loss 2.18 kW, current 67.3 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.953 pu&quot;],[&quot;Loss in the cable&quot;,&quot;2.18 kW&quot;],[&quot;Against the voltage band&quot;,&quot;inside the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f06&quot;,&quot;value&quot;:&quot;600 m&quot;,&quot;alt&quot;:&quot;Cable of 600 m, sending end at nominal voltage: voltage drop 5.83 %, far end at 0.943 pu, below the band; loss 2.67 kW, current 68.0 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.943 pu&quot;],[&quot;Loss in the cable&quot;,&quot;2.67 kW&quot;],[&quot;Against the voltage band&quot;,&quot;below the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f07&quot;,&quot;value&quot;:&quot;700 m&quot;,&quot;alt&quot;:&quot;Cable of 700 m, sending end at nominal voltage: voltage drop 6.88 %, far end at 0.933 pu, below the band; loss 3.18 kW, current 68.8 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.933 pu&quot;],[&quot;Loss in the cable&quot;,&quot;3.18 kW&quot;],[&quot;Against the voltage band&quot;,&quot;below the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f08&quot;,&quot;value&quot;:&quot;800 m&quot;,&quot;alt&quot;:&quot;Cable of 800 m, sending end at nominal voltage: voltage drop 7.95 %, far end at 0.922 pu, below the band; loss 3.72 kW, current 69.6 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.922 pu&quot;],[&quot;Loss in the cable&quot;,&quot;3.72 kW&quot;],[&quot;Against the voltage band&quot;,&quot;below the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f09&quot;,&quot;value&quot;:&quot;900 m&quot;,&quot;alt&quot;:&quot;Cable of 900 m, sending end at nominal voltage: voltage drop 9.05 %, far end at 0.911 pu, below the band; loss 4.28 kW, current 70.4 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.911 pu&quot;],[&quot;Loss in the cable&quot;,&quot;4.28 kW&quot;],[&quot;Against the voltage band&quot;,&quot;below the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f10&quot;,&quot;value&quot;:&quot;1000 m&quot;,&quot;alt&quot;:&quot;Cable of 1000 m, sending end at nominal voltage: voltage drop 10.18 %, far end at 0.900 pu, below the band; loss 4.88 kW, current 71.3 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.900 pu&quot;],[&quot;Loss in the cable&quot;,&quot;4.88 kW&quot;],[&quot;Against the voltage band&quot;,&quot;below the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f11&quot;,&quot;value&quot;:&quot;1100 m&quot;,&quot;alt&quot;:&quot;Cable of 1100 m, sending end at nominal voltage: voltage drop 11.34 %, far end at 0.889 pu, below the band; loss 5.50 kW, current 72.2 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.889 pu&quot;],[&quot;Loss in the cable&quot;,&quot;5.50 kW&quot;],[&quot;Against the voltage band&quot;,&quot;below the band&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f12&quot;,&quot;value&quot;:&quot;1200 m&quot;,&quot;alt&quot;:&quot;Cable of 1200 m, sending end at nominal voltage: voltage drop 12.54 %, far end at 0.877 pu, below the band; loss 6.16 kW, current 73.2 A of a rating of 200 A.&quot;,&quot;readouts&quot;:[[&quot;Voltage at the far end&quot;,&quot;0.877 pu&quot;],[&quot;Loss in the cable&quot;,&quot;6.16 kW&quot;],[&quot;Against the voltage band&quot;,&quot;below the band&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-length.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-length.svg" alt="Above, two arrows from one origin: the voltage drop, a little below the horizontal axis, and the current, further below. Below, the far-end voltage against the length of the cable, falling in a nearly straight line from 1 per unit and crossing a dashed line at 0.95 per unit near 530 m" loading="lazy"></picture></figure>

*Figure 5. Voltage drop, current and far-end voltage of the cable with the sending end at nominal voltage. On the AIPE website the length of the cable can be changed.*

A feeder has to pass two checks. Its current must stay below the rating of the cable, 200 A here, which heating sets. And the voltage at its far end must stay inside a band, here 5 % either side of nominal; both values are assumed and are no standard's.

Figure 5 holds the sending end at nominal voltage and lengthens the cable. At 400 m the far end stands at 0.963 pu; beyond 529 m it leaves the band, while the current is still a third of the rating.

The band binds long before the rating. The loss grows as well, from 1.71 kW at 400 m to 6.16 kW at 1200 m. The worked example holds the far end at nominal voltage instead: there the loss is 1.58 kW.

## Worked example

Cable A with the load of the course network, the far end at nominal voltage; every value is assumed.

1. The cable: 400 m give 0.128 + j0.032 Ω, which is 0.08 + j0.02 pu.
2. The load, 40 kW at a power factor of 0.9 lagging, has the apparent power $$S = P/\cos\varphi$$ and the reactive power $$q = p \tan\varphi$$. It draws $$I = S/(\sqrt{3}\,V)$$ = 64.2 A.
3. The rule: r p + x q = 3.20 % + 0.39 % = 3.59 %.
4. Exactly, the drop of the phasors is 3.66 % and the loss of magnitude 3.59 %.
5. The loss in the cable is 1.58 kW.
6. The capacitance gives 6.0 var against 19.4 kvar of the load, and is left out.

Model results from assumed data, not a measurement.

## Try it

```sh
python labs/power-systems/ps_lines.py
python labs/power-systems/ps_lines.py --length 800 --hold source
python labs/power-systems/ps_lines.py --r-per-km 0.08 --x-per-km 0.32 --no-sweep
```

The script needs only Python. It checks that the sending end delivers the load and the loss, and that the rule differs from the exact value by less than its bound.

Predict first: the second command doubles the length and holds the sending end at nominal voltage. Is the far end still inside the band, and does the loss double?

## Check yourself

1. A load of 10 kW at unity power factor stands at the end of cable B, 200 m, at nominal voltage. Find the loss of voltage and the loss of power.
2. Why is the loss of voltage magnitude smaller than the drop between the phasors?
3. The load of cable A is compensated to unity power factor, the far end still at nominal voltage. What is the loss in the cable now, and what happens to the loss of voltage?
4. What charging power would 2 km of this cable have at 11 kV?
5. With the sending end at nominal voltage, how long may the cable be for a load of 20 kW at a power factor of 0.9 to stay inside the band?

<details markdown="1"><summary>Answers</summary>

1. The cable is 0.04 + j0.01 pu and the load 0.1 pu, so r p = 0.40 %; without reactive power that is all. The loss is $$r\,p^2$$ = 0.0004 pu = 40 W.
2. The drop is a phasor that does not point exactly along the voltage. Only its part along the voltage changes the magnitude; the part across it mostly turns the phasor. Here 3.66 % of drop give 3.59 % of loss.
3. The current falls with the power factor, the loss with its square: $$1.58\ \mathrm{kW} \times 0.9^2$$ = 1.28 kW, 19 % less. The loss of voltage falls only from 3.59 % to 3.20 %, because the resistance causes most of it.
4. $$Q_c = \omega C V^2$$ with 0.60 μF and 11 kV: 22.8 kvar.
5. Half the power drops half the voltage per metre, so the length doubles: 1058 m instead of 529 m.

</details>

## Where AIPE uses this

No AIPE tool computes the voltage drop of a feeder yet. Cable A and cable B are the two feeders of the course network in `labs/power-systems/network_design.py`; later labs take their impedance from there.

## Sources

Further reading; nothing below is reproduced here.

- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [The network in per unit: from single-line diagram to impedance diagram](/academy/power-systems/per-unit-network-and-single-line-diagram/). Next: [Transformers in the network: connections, vector groups and taps](/academy/power-systems/three-phase-transformer-connections/).
