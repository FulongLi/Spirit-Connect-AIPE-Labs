---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/devices-and-components/capacitors-in-power-converters.md
concept: capacitors-in-power-converters
covers: []
domain: power-electronics
en_url: /academy/power-electronics/capacitors-in-power-converters/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/capacitor_selection.py
labs:
- labs/power-electronics/capacitor_selection.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.passives
next_links:
- title: 'The boost converter: a higher voltage from a lower one'
  url: /academy/power-electronics/boost-converter-fundamentals/
permalink: /academy/power-electronics/capacitors-in-power-converters/
prerequisite_links:
- title: Devices and switching models
  url: /academy/power-electronics/components/
- title: 'The switching cell: buck, boost and the half-bridge'
  url: /academy/power-electronics/switching-cells-and-steady-state-balance/
render_with_liquid: false
source_path: curriculum/power-electronics/devices-and-components/capacitors-in-power-converters.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 599e775648c0d712743bfd36e7909484124cc08cd0e7a442ec6d5b677bd69581
title: Capacitors in power converters
track: devices-and-components
translation_status: original
translations:
  en: /academy/power-electronics/capacitors-in-power-converters/
  zh: /academy/power-electronics/capacitors-in-power-converters-zh/
zh_url: /academy/power-electronics/capacitors-in-power-converters-zh/
---

> Module: `pe.passives` · Passive and magnetic components, lesson 1 · Level: undergraduate · Suggested time: 45 minutes · Lab: `labs/power-electronics/capacitor_selection.py`

In the balances a capacitor is one number, its capacitance. On the board it also has a resistance, an inductance, a temperature and a lifetime, and those usually decide which part is chosen.

## What you will be able to do

- Read the impedance curve of a capacitor and say what the part is at the switching frequency.
- Compute the ripple voltage with series resistance, the loss of the ripple current and the temperature of the core.
- Check a capacitor as an output filter and as a DC link: ripple current, lifetime and voltage.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/k1-impedance.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/k1-impedance.svg" alt="A flat-bottomed V on logarithmic axes: the impedance falls with frequency, stays flat around the switching frequency and rises again above about one megahertz" loading="lazy"></picture></figure>

*Figure 1. Impedance of a capacitor with its series resistance and series inductance.*

Every capacitor has an equivalent series resistance (ESR) in its foils, its electrolyte and its leads, and an equivalent series inductance (ESL) from its shape. Below the frequency $$1/(2\pi\,ESR\,C)$$ the capacitance rules. Above it the part is a resistor of the value ESR, and higher still the inductance takes over.

A part with a very low series resistance has no such flat stretch: it passes from capacitance through a sharp resonance straight to inductance.

## Two parts of the ripple voltage

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;k1-ripple&quot;,&quot;id&quot;:&quot;esr&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Series resistance of the capacitor&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;k1-ripple.f01&quot;,&quot;value&quot;:&quot;5 mΩ&quot;,&quot;alt&quot;:&quot;Series resistance 5 milliohms: the charge alone gives 5.0 mV, the resistance alone 2.0 mV, and the ripple voltage at the terminals is 5.2 mV peak to peak.&quot;,&quot;readouts&quot;:[[&quot;Charge alone&quot;,&quot;5.0 mV&quot;],[&quot;Resistance alone&quot;,&quot;2.0 mV&quot;],[&quot;Ripple voltage&quot;,&quot;5.2 mV&quot;]]},{&quot;frame&quot;:&quot;k1-ripple.f02&quot;,&quot;value&quot;:&quot;10 mΩ&quot;,&quot;alt&quot;:&quot;Series resistance 10 milliohms: the charge alone gives 5.0 mV, the resistance alone 4.0 mV, and the ripple voltage at the terminals is 5.8 mV peak to peak.&quot;,&quot;readouts&quot;:[[&quot;Charge alone&quot;,&quot;5.0 mV&quot;],[&quot;Resistance alone&quot;,&quot;4.0 mV&quot;],[&quot;Ripple voltage&quot;,&quot;5.8 mV&quot;]]},{&quot;frame&quot;:&quot;k1-ripple.f03&quot;,&quot;value&quot;:&quot;20 mΩ&quot;,&quot;alt&quot;:&quot;Series resistance 20 milliohms: the charge alone gives 5.0 mV, the resistance alone 8.0 mV, and the ripple voltage at the terminals is 8.2 mV peak to peak.&quot;,&quot;readouts&quot;:[[&quot;Charge alone&quot;,&quot;5.0 mV&quot;],[&quot;Resistance alone&quot;,&quot;8.0 mV&quot;],[&quot;Ripple voltage&quot;,&quot;8.2 mV&quot;]]},{&quot;frame&quot;:&quot;k1-ripple.f04&quot;,&quot;value&quot;:&quot;40 mΩ&quot;,&quot;alt&quot;:&quot;Series resistance 40 milliohms: the charge alone gives 5.0 mV, the resistance alone 16.0 mV, and the ripple voltage at the terminals is 16.0 mV peak to peak.&quot;,&quot;readouts&quot;:[[&quot;Charge alone&quot;,&quot;5.0 mV&quot;],[&quot;Resistance alone&quot;,&quot;16.0 mV&quot;],[&quot;Ripple voltage&quot;,&quot;16.0 mV&quot;]]},{&quot;frame&quot;:&quot;k1-ripple&quot;,&quot;value&quot;:&quot;60 mΩ&quot;,&quot;alt&quot;:&quot;Series resistance 60 milliohms: the charge alone gives 5.0 mV, the resistance alone 24.0 mV, and the ripple voltage at the terminals is 24.0 mV peak to peak.&quot;,&quot;readouts&quot;:[[&quot;Charge alone&quot;,&quot;5.0 mV&quot;],[&quot;Resistance alone&quot;,&quot;24.0 mV&quot;],[&quot;Ripple voltage&quot;,&quot;24.0 mV&quot;]]},{&quot;frame&quot;:&quot;k1-ripple.f06&quot;,&quot;value&quot;:&quot;100 mΩ&quot;,&quot;alt&quot;:&quot;Series resistance 100 milliohms: the charge alone gives 5.0 mV, the resistance alone 40.0 mV, and the ripple voltage at the terminals is 40.0 mV peak to peak.&quot;,&quot;readouts&quot;:[[&quot;Charge alone&quot;,&quot;5.0 mV&quot;],[&quot;Resistance alone&quot;,&quot;40.0 mV&quot;],[&quot;Ripple voltage&quot;,&quot;40.0 mV&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/k1-ripple.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/k1-ripple.svg" alt="Three curves over two periods: a small smooth wave from the charge, a larger triangle from the series resistance, and their sum drawn thick, which nearly follows the triangle" loading="lazy"></picture></figure>

*Figure 2. Ripple voltage of the output capacitor with a series resistance of 60 mΩ. On the AIPE website the series resistance can be changed.*

The output capacitor of the switching cell carries the triangle of the inductor ripple $$\Delta i_L$$. Its charge moves the voltage by $$\Delta i_L/(8 f C)$$, with $$f$$ the switching frequency, as in the first lesson. The same current through the series resistance adds a triangle of

$$
\Delta v_{ESR} = ESR\,\Delta i_L
$$

The two parts do not peak together: the charge is largest when the current crosses zero, the resistive part when the current is at its peak. Once the resistive part is about twice the other, it alone sets the ripple. More capacitance then changes nothing; a lower series resistance does.

## Ripple current: which capacitor works hard

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/k1-currents.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/k1-currents.svg" alt="Above, the current of the DC-link capacitor: a rectangle that jumps between about plus and minus 1.25 A. Below, on the same scale, the small triangle of the output capacitor" loading="lazy"></picture></figure>

*Figure 3. Currents of the two capacitors of the cell.*

The output capacitor stands behind the inductor and sees only the triangle, with the RMS value $$\Delta i_L/\sqrt{12}$$. The capacitor at the high-voltage port, the DC link, supplies the chopped current of the upper switch, less its average, which comes from the source. With a small ripple and the inductor current $$I_L$$:

$$
I_{C,rms} = I_L\,\sqrt{D\,(1 - D)}
$$

The capacitor next to the switches carries up to half the inductor current. The port with the inductor is the quiet one. The same holds for the output of a boost converter and for the DC link of an inverter.

## Heat and lifetime

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;k1-lifetime&quot;,&quot;id&quot;:&quot;ambient&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Ambient temperature&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;k1-lifetime.f01&quot;,&quot;value&quot;:&quot;45 °C&quot;,&quot;alt&quot;:&quot;Ambient temperature 45 degrees Celsius: the core is at 48.8 degrees, and the rule gives a lifetime of 246500 h, 28.1 years of continuous operation.&quot;,&quot;readouts&quot;:[[&quot;Core temperature&quot;,&quot;48.8 °C&quot;],[&quot;Lifetime&quot;,&quot;246500 h&quot;],[&quot;Continuous operation&quot;,&quot;28.1 years&quot;]]},{&quot;frame&quot;:&quot;k1-lifetime.f02&quot;,&quot;value&quot;:&quot;55 °C&quot;,&quot;alt&quot;:&quot;Ambient temperature 55 degrees Celsius: the core is at 58.8 degrees, and the rule gives a lifetime of 123200 h, 14.1 years of continuous operation.&quot;,&quot;readouts&quot;:[[&quot;Core temperature&quot;,&quot;58.8 °C&quot;],[&quot;Lifetime&quot;,&quot;123200 h&quot;],[&quot;Continuous operation&quot;,&quot;14.1 years&quot;]]},{&quot;frame&quot;:&quot;k1-lifetime&quot;,&quot;value&quot;:&quot;65 °C&quot;,&quot;alt&quot;:&quot;Ambient temperature 65 degrees Celsius: the core is at 68.8 degrees, and the rule gives a lifetime of 61600 h, 7.0 years of continuous operation.&quot;,&quot;readouts&quot;:[[&quot;Core temperature&quot;,&quot;68.8 °C&quot;],[&quot;Lifetime&quot;,&quot;61600 h&quot;],[&quot;Continuous operation&quot;,&quot;7.0 years&quot;]]},{&quot;frame&quot;:&quot;k1-lifetime.f04&quot;,&quot;value&quot;:&quot;75 °C&quot;,&quot;alt&quot;:&quot;Ambient temperature 75 degrees Celsius: the core is at 78.8 degrees, and the rule gives a lifetime of 30800 h, 3.5 years of continuous operation.&quot;,&quot;readouts&quot;:[[&quot;Core temperature&quot;,&quot;78.8 °C&quot;],[&quot;Lifetime&quot;,&quot;30800 h&quot;],[&quot;Continuous operation&quot;,&quot;3.5 years&quot;]]},{&quot;frame&quot;:&quot;k1-lifetime.f05&quot;,&quot;value&quot;:&quot;85 °C&quot;,&quot;alt&quot;:&quot;Ambient temperature 85 degrees Celsius: the core is at 88.8 degrees, and the rule gives a lifetime of 15400 h, 1.8 years of continuous operation.&quot;,&quot;readouts&quot;:[[&quot;Core temperature&quot;,&quot;88.8 °C&quot;],[&quot;Lifetime&quot;,&quot;15400 h&quot;],[&quot;Continuous operation&quot;,&quot;1.8 years&quot;]]},{&quot;frame&quot;:&quot;k1-lifetime.f06&quot;,&quot;value&quot;:&quot;95 °C&quot;,&quot;alt&quot;:&quot;Ambient temperature 95 degrees Celsius: the core is at 98.8 degrees, and the rule gives a lifetime of 7700 h, 0.9 years of continuous operation.&quot;,&quot;readouts&quot;:[[&quot;Core temperature&quot;,&quot;98.8 °C&quot;],[&quot;Lifetime&quot;,&quot;7700 h&quot;],[&quot;Continuous operation&quot;,&quot;0.9 years&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/k1-lifetime.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/k1-lifetime.svg" alt="A straight line on a logarithmic scale that falls from several hundred thousand hours at 40 degrees to a few thousand hours at 115 degrees, with one marked point" loading="lazy"></picture></figure>

*Figure 4. Lifetime of the DC-link capacitor against core temperature, at an ambient temperature of 65 °C. On the AIPE website the ambient temperature can be changed.*

The ripple current heats the capacitor through its series resistance, and the core is warmer than the ambient by the loss times a thermal resistance $$R_{th}$$:

$$
P = I_{C,rms}^2\,ESR, \qquad T_{core} = T_{amb} + P\,R_{th}
$$

In an aluminium electrolytic capacitor the electrolyte slowly dries out, and faster when it is hot. A rule of thumb gives the lifetime $$L$$ from the rated life $$L_0$$ at the rated temperature $$T_0$$, taken here as a temperature of the core, which errs on the safe side:

$$
L = L_0 \cdot 2^{(T_0 - T_{core})/10\,\mathrm{K}}
$$

Film and ceramic capacitors do not dry out; their limits are voltage and self-heating.

## Voltage: margin and shrinking capacitance

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/dc-dc-steady-state/k1-voltage.narrow.svg"><img src="/assets/academy/power-electronics/dc-dc-steady-state/k1-voltage.svg" alt="A curve that starts at 100 per cent with no voltage and falls to below 30 per cent at the rated voltage, with two marked points, and a dashed horizontal line at 100 per cent" loading="lazy"></picture></figure>

*Figure 5. Capacitance of a ceramic part rated 25 V under DC voltage, with the two port voltages of the cell marked; an assumed curve that describes no product. At 24 V this part would have no margin left.*

The DC voltage, the ripple and any overshoot together must stay below the rated voltage, and a design keeps a margin. Ceramic capacitors of the high-permittivity classes also lose capacitance under DC voltage. The capacitance that enters the ripple formula is the one at the working voltage, read from the maker's curve for the part.

## Worked example

The switching cell of the first lesson at 100 kHz, with the same capacitor at both ports: 100 μF, a series resistance of 60 mΩ, 40 K/W from core to ambient, rated 35 V and 5000 h at 105 °C. The ambient is at 65 °C. All capacitor values are assumed and describe no product.

1. Output capacitor: the triangle of 0.4 A gives 5 mV through the charge and 0.4 A × 60 mΩ = 24 mV through the series resistance. The ripple voltage is 24 mV.
2. DC-link capacitor: an RMS current of 1.25 A, so the loss is (1.25 A)² × 60 mΩ = 94 mW.
3. Core temperature: 65 °C + 94 mW × 40 K/W = 68.8 °C.
4. Lifetime: by the rule, the 5000 h at 105 °C become 61600 h at 68.8 °C, which is 7.0 years of continuous operation. The lab carries more digits than are printed here.
5. Voltage: the DC link at 24 V uses 69 % of the 35 V rating.

A calculation with assumed component values, not a measurement and not a choice from a catalogue.

## Try it

```sh
python labs/power-electronics/capacitor_selection.py
python labs/power-electronics/capacitor_selection.py --ambient 85
python labs/power-electronics/capacitor_selection.py --esr 0.01 --capacitance 47e-6
```

The script needs only Python and uses no AIPE tool. It takes the currents from the switching-cell lab and checks that both capacitor currents average to zero.

Predict first: with an ambient of 85 °C instead of 65 °C, what is left of the lifetime?

## Check yourself

1. A capacitor of 470 μF has a series resistance of 30 mΩ. Below which frequency does its capacitance rule?
2. A triangular ripple current of 2 A, peak to peak, flows through it. What is the resistive part of the ripple voltage?
3. A cell runs at a duty cycle of 0.25 with an inductor current of 8 A. What is the RMS current of its DC-link capacitor?
4. An electrolytic capacitor is rated 2000 h at 105 °C. What does the rule give with the core at 75 °C?
5. The ripple of an output is set by the series resistance. Why does a second, equal capacitor in parallel help, while a larger capacitance of the same series resistance does not?

<details markdown="1"><summary>Answers</summary>

1. $$1/(2\pi \times 30\ \mathrm{m\Omega} \times 470\ \mathrm{\mu F})$$ = 11.3 kHz.
2. 2 A × 30 mΩ = 60 mV.
3. $$8\ \mathrm{A} \times \sqrt{0.25 \times 0.75}$$ = 3.46 A.
4. The core is 30 K cooler, which is three steps of 10 K: 2000 h × 8 = 16 000 h.
5. Two equal parts in parallel have half the series resistance, so the resistive ripple is halved, and each carries half the current. A larger capacitance with the same series resistance lowers only the part from the charge, which was already the smaller one.

</details>

## Where AIPE uses this

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/component-stress.md) computes the RMS current of the DC-link capacitor of its three-phase inverter and writes it into the Component Stress document that other tools read. [What the switches and the DC link carry](/academy/power-electronics/inverter-device-and-dc-link-currents/) derives that current. No AIPE tool selects a capacitor or estimates its lifetime today, so the lab of this lesson stands on its own.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- J. G. Kassakian, D. J. Perreault, G. C. Verghese and M. F. Schlecht, *Principles of Power Electronics*, 2nd edition, Cambridge University Press, 2023: the chapters on components.
- H. Wang and F. Blaabjerg, "Reliability of capacitors for DC-link applications in power electronic converters: an overview", *IEEE Transactions on Industry Applications*, vol. 50, no. 5, 2014: failure mechanisms and lifetime models.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above course. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Safe operating area](/academy/power-electronics/safe-operating-area/). Next: [The boost converter: a higher voltage from a lower one](/academy/power-electronics/boost-converter-fundamentals/), which builds on the reference lesson [Buck converter fundamentals](/academy/power-electronics/buck-converter-fundamentals/).
