---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/losses-and-thermal/transient-thermal-design.md
concept: transient-thermal-design
covers: []
domain: power-electronics
en_url: /academy/power-electronics/transient-thermal-design/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/thermal_transient.py
labs:
- labs/power-electronics/thermal_transient.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.thermal
next_links:
- title: Electro-thermal iteration
  url: /academy/power-electronics/electro-thermal-iteration/
permalink: /academy/power-electronics/transient-thermal-design/
prerequisite_links:
- title: Thermal networks and heat-sink selection
  url: /academy/power-electronics/thermal-networks-and-heatsink-selection/
render_with_liquid: false
source_path: curriculum/power-electronics/losses-and-thermal/transient-thermal-design.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 1b3e2959b9c38c830140e6fe3fb67039c10384061e772c686ffc1186e53be380
title: Transient thermal design
track: losses-and-thermal
translation_status: original
translations:
  en: /academy/power-electronics/transient-thermal-design/
  zh: /academy/power-electronics/transient-thermal-design-zh/
zh_url: /academy/power-electronics/transient-thermal-design-zh/
---

<p class="academy-lesson-position">Lesson 2 of 3 · Thermal management</p>

The chain of resistances gives the mean junction temperature. The junction itself is small and follows the loss within milliseconds, so it swings around that mean, and in an overload it rises well above it.

## What you will be able to do

- Read a thermal impedance curve and a Foster network.
- Estimate the swing of the junction temperature under a periodic loss.
- Check an overload and a standstill against the junction limit.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-ripple.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-ripple.svg" alt="Over one 50 Hz period: the loss of one position pulses up to 34 W, and the junction temperature swings between 119.0 and 122.6 degrees Celsius around a mean of 120.3" loading="lazy"></picture></figure>

*Figure 1. Loss of one position and its junction temperature over one output period.*

## Thermal impedance

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-impedance.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-impedance.svg" alt="Thermal impedance against time on logarithmic axes: junction to case reaches 0.20 kelvin per watt after 10 milliseconds and 0.5 in the end; junction to ambient keeps rising for minutes to 7.95" loading="lazy"></picture></figure>

*Figure 2. Temperature rise per watt against the time since a power step.*

Every part of the heat path stores heat as well as conducting it. After a step of power $$P$$ the junction therefore rises gradually,

$$
\Delta T_j(t) = P\,Z_{th}(t)
$$

and the thermal impedance $$Z_{th}(t)$$ ends at the thermal resistance. For a pulse of ten milliseconds the junction sees less than half of its junction-to-case resistance, and nothing of the heat sink.

## A network that reproduces the curve

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-foster.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-foster.svg" alt="A chain of four blocks, each a thermal resistance with a heat capacity across it, with time constants from 0.4 milliseconds to 300 milliseconds" loading="lazy"></picture></figure>

*Figure 3. Junction to case as four pairs of resistance and time constant.*

A datasheet gives $$Z_{th}$$ as a curve, or as a few pairs of resistance $$R_k$$ and time constant $$\tau_k$$:

$$
Z_{th}(t) = \sum_k R_k\left(1 - e^{-t/\tau_k}\right)
$$

This Foster form is a fit. Its pairs reproduce the junction temperature, but they are not layers of the device, and its inner nodes have no physical temperature.

The case with its pad and the heat sink follow here as further, slower pairs. That is an approximation: it lets them warm from the first instant, so a rise over seconds to minutes comes out too fast.

## Ripple at the output frequency

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-ripple-frequency.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-ripple-frequency.svg" alt="Peak-to-peak junction temperature against output frequency: 15.4 kelvin at 0.5 Hz, 8.9 at 5 Hz, 3.6 at 50 Hz and 1.8 at 200 Hz" loading="lazy"></picture></figure>

*Figure 4. Swing of the junction temperature against output frequency at the same loss.*

In an inverter the loss of each position pulses once per output period, as in Figure 1. Fast stages of the network follow the pulse and slow ones see only its mean. The lower the output frequency, the more stages follow and the larger the swing.

The swing counts twice. Its peak, not the mean, is what the temperature limit applies to. Its size, repeated many millions of times, wears out bond wires and solder layers, the more so the larger it is.

## Standstill

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-standstill.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-standstill.svg" alt="Loss of the six devices with the currents frozen at the worst angle: one device loses 23.2 W, the others between 3.7 and 14.6 W, against 10.1 W each when the output rotates" loading="lazy"></picture></figure>

*Figure 5. Loss of the six devices at standstill, at the angle that loads one device most.*

A drive that holds torque at zero speed freezes the currents, at almost no output voltage. One device then carries the peak current all the time, and the averaging over the period is gone. The heat sink sees about the same total, so the extra rise falls on the resistances of that one device.

Drives are derated at low output frequency for this reason; here the margin of the design covers it.

## Overload

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;t4-overload&quot;,&quot;id&quot;:&quot;overload-duration&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Duration of the overload&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;t4-overload.f01&quot;,&quot;value&quot;:&quot;1 s&quot;,&quot;alt&quot;:&quot;After 1 second of overload the mean junction temperature is 123.4 degrees Celsius and the peak of its ripple 126.8 degrees, 23.2 kelvin below the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;123.4 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;126.8 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;23.2 K below&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f02&quot;,&quot;value&quot;:&quot;3 s&quot;,&quot;alt&quot;:&quot;After 3 seconds of overload the mean junction temperature is 124.4 degrees Celsius and the peak of its ripple 127.8 degrees, 22.2 kelvin below the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;124.4 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;127.8 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;22.2 K below&quot;]]},{&quot;frame&quot;:&quot;t4-overload&quot;,&quot;value&quot;:&quot;10 s&quot;,&quot;alt&quot;:&quot;After 10 seconds of overload the mean junction temperature is 126.2 degrees Celsius and the peak of its ripple 129.6 degrees, 20.4 kelvin below the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;126.2 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;129.6 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;20.4 K below&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f04&quot;,&quot;value&quot;:&quot;30 s&quot;,&quot;alt&quot;:&quot;After 30 seconds of overload the mean junction temperature is 130.2 degrees Celsius and the peak of its ripple 133.7 degrees, 16.3 kelvin below the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;130.2 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;133.7 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;16.3 K below&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f05&quot;,&quot;value&quot;:&quot;60 s&quot;,&quot;alt&quot;:&quot;After 60 seconds of overload the mean junction temperature is 135.4 degrees Celsius and the peak of its ripple 138.8 degrees, 11.2 kelvin below the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;135.4 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;138.8 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;11.2 K below&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f06&quot;,&quot;value&quot;:&quot;100 s&quot;,&quot;alt&quot;:&quot;After 100 seconds of overload the mean junction temperature is 140.8 degrees Celsius and the peak of its ripple 144.2 degrees, 5.8 kelvin below the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;140.8 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;144.2 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;5.8 K below&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f07&quot;,&quot;value&quot;:&quot;300 s&quot;,&quot;alt&quot;:&quot;After 300 seconds of overload the mean junction temperature is 153.9 degrees Celsius and the peak of its ripple 157.4 degrees, 7.4 kelvin above the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;153.9 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;157.4 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;7.4 K above&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f08&quot;,&quot;value&quot;:&quot;1000 s&quot;,&quot;alt&quot;:&quot;After 1000 seconds of overload the mean junction temperature is 158.6 degrees Celsius and the peak of its ripple 162.0 degrees, 12.0 kelvin above the design limit of 150 degrees. The peak reaches the limit after 159 seconds.&quot;,&quot;readouts&quot;:[[&quot;Mean junction temperature&quot;,&quot;158.6 °C&quot;],[&quot;Peak of the ripple&quot;,&quot;162.0 °C&quot;],[&quot;Peak against the design limit&quot;,&quot;12.0 K above&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-overload.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-overload.svg" alt="Mean and peak junction temperature against time during an overload of 125 percent on a logarithmic time axis: the peak is at 129.6 degrees after 10 seconds and reaches the design limit of 150 degrees after 159 seconds" loading="lazy"></picture></figure>

*Figure 6. Junction temperature after a step from rated load to 125 %. On the AIPE website the duration of the overload can be changed.*

A short overload is a step of loss on top of a steady state. An extra loss $$\Delta P$$ raises the junction by

$$
\Delta T_j(t) = \Delta P\,Z_{th(j-a)}(t)
$$

where the impedance to ambient includes the heat sink, loaded by all its devices. The heat sink, with a time constant of minutes, buys time: an overload that would be too hot in steady state can be allowed for seconds.

## Worked example

One position of the inverter on the cooling path of the lesson before, with the loss taken hot. The thermal time constants are **assumed**.

1. Loss over one output period: mean 10.105 W, peak 34.0 W.
2. Impedance from junction to case: 0.069 K/W after 1 ms, 0.5 K/W in the end.
3. At 50 Hz the junction swings by 3.65 K peak to peak around its mean of 120.3 °C.
4. At 5 Hz, with the same loss waveform, the swing is 8.9 K.
5. Standstill, with each device of a leg on for half of the time: the most loaded device loses 23.2 W and its junction reaches 130.8 °C.
6. Overload of 125 % for 10 s: the mean junction temperature rises by 5.8 K, and the peak of the ripple reaches 129.6 °C. The lab prints when the design limit would be crossed.

Model results with assumed figures, not measurements. The loss is not corrected for temperature here, so a lasting overload ends hotter than this model says.

## Try it

```sh
python labs/power-electronics/thermal_transient.py
python labs/power-electronics/thermal_transient.py --f-out 5
python labs/power-electronics/thermal_transient.py --overload-time 60
```

The script needs only Python; with the optional AIPE tools installed it also compares its ripple with theirs. Predict first: after 60 s instead of 10 s, is the rise six times as large?

## Check yourself

1. The thermal impedance of a device is 0.15 K/W at 10 ms. A single pulse of 200 W lasts 10 ms and starts from 80 °C. What is the junction temperature at its end?
2. A Foster network has one pair, 0.4 K/W and 50 ms. What is its impedance after 50 ms?
3. The output frequency falls from 50 Hz to 2 Hz at the same loss. What happens to the mean and to the peak of the junction temperature?
4. At standstill one junction is much hotter, yet the heat sink is hardly warmer. Why?
5. A heat sink has 1.0 K/W and a time constant of 200 s. By how much has it warmed 20 s after a step of 50 W?

<details markdown="1"><summary>Answers</summary>

1. 80 °C + 200 W × 0.15 K/W = 110 °C.
2. 0.4 K/W × (1 − 1/e) = 0.25 K/W.
3. The mean stays, because the mean loss is the same. The peak rises, because slower stages of the network now follow the pulse.
4. The six devices together lose about what they lose when the output rotates. Only the distribution changes, and the sink sees the sum.
5. 50 W × 1.0 K/W × (1 − e^(−0.1)) = 4.8 K.

</details>

## Where AIPE uses this

[AIPE Thermal Design](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/v0.3.2/docs/models.md) computes the junction ripple over a repetition period from a loss profile and a Foster or Cauer impedance. With it installed, the lab hands it the same loss profile and network and prints both results; the ripple of the junction against the case agrees to rounding error.

The standstill case and the overload step are computed by the lab alone and were not compared with a tool.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- N. Mohan, T. M. Undeland and W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 3rd edition, Wiley, 2003: transient thermal impedance in the chapter on component temperature control.
- J. G. Kassakian, D. J. Perreault, G. C. Verghese and M. F. Schlecht, *Principles of Power Electronics*, 2nd edition, Cambridge University Press, 2023: the chapter on thermal modelling and heat sinking.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Thermal networks and heat-sink selection](/academy/power-electronics/thermal-networks-and-heatsink-selection/). Next: [Electro-thermal iteration](/academy/power-electronics/electro-thermal-iteration/).
