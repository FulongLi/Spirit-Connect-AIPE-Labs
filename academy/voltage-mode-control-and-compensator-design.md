---
academic_references:
- mit-6-622-2023
- mit-6-302-2007
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/modelling-and-control/voltage-mode-control-and-compensator-design.md
concept: voltage-mode-control-and-compensator-design
covers: []
domain: power-electronics
en_url: /academy/power-electronics/voltage-mode-control-and-compensator-design/
estimated_time: 60
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/control_voltage_mode.py
labs:
- labs/power-electronics/control_voltage_mode.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.control
next_links:
- title: Current-mode control
  url: /academy/power-electronics/current-mode-control/
permalink: /academy/power-electronics/voltage-mode-control-and-compensator-design/
prerequisite_links:
- title: Averaging and the small-signal model of the buck converter
  url: /academy/power-electronics/averaging-and-the-buck-small-signal-model/
- title: Feedback, loop gain and stability margins
  url: /academy/foundations/feedback-loop-gain-and-stability-margins/
render_with_liquid: false
source_path: curriculum/power-electronics/modelling-and-control/voltage-mode-control-and-compensator-design.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: f5f41571a5b4afc099ca7306ae5579cf8a11307088e69bad5511350b51a68349
title: Voltage-mode control and compensator design
track: modelling-and-control
translation_status: original
translations:
  en: /academy/power-electronics/voltage-mode-control-and-compensator-design/
  zh: /academy/power-electronics/voltage-mode-control-and-compensator-design-zh/
zh_url: /academy/power-electronics/voltage-mode-control-and-compensator-design-zh/
---

> Module: `pe.control` · Feedback and digital control, lesson 1 · Level: undergraduate · Suggested time: 60 minutes · Lab: `labs/power-electronics/control_voltage_mode.py`

A converter with a fixed duty cycle holds its output only while input and load hold still. Voltage-mode control measures the output voltage and corrects the duty cycle, and the design question is which compensator makes that loop fast without making it unstable.

## What you will be able to do

- Read from the converter's phase at the wanted crossover frequency how much phase a compensator must add.
- Place the zeros, poles and gain of a type-3 compensator, and say when a type 2 is enough.
- Predict what the loop does to a load step and to the output impedance.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/modelling-and-control/k1-loop.narrow.svg"><img src="/assets/academy/power-electronics/modelling-and-control/k1-loop.svg" alt="A block diagram: the reference and the sensed output meet in a summing junction; the error passes through the compensator, the modulator and the converter to the output voltage, which returns through the sensing gain; the load current enters at the output through the output impedance" loading="lazy"></picture></figure>

*Figure 1. The voltage loop: compensator, modulator and converter in the forward path, the sensed output fed back, the load current as a disturbance.*

The loop compares the sensed output $$H\,v_{out}$$ with a reference $$v_{ref}$$ (V). The compensator $$G_c(s)$$ turns the error into a control voltage $$v_c$$ (V), the modulator turns that into the duty cycle $$d$$, and the converter answers with its control-to-output response $$G_{vd}(s)$$ (V). Their product is the loop gain:

$$
T(s) = H\,G_c(s)\,\frac{1}{V_{ramp}}\,G_{vd}(s)
$$

The converter: 24 V in, 12 V out, 100 kHz. Three values are assumed and describe no product: a capacitor series resistance of 0.05 Ω, a ramp $$V_{ramp}$$ of 2 V and a sensing gain $$H$$ of one.

## The modulator has a gain

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/modelling-and-control/k1-modulator.narrow.svg"><img src="/assets/academy/power-electronics/modelling-and-control/k1-modulator.svg" alt="Above, a sawtooth rising from zero to 2 V in every period of 10 microseconds and a horizontal control voltage at 1 V; below, the upper switch on for the first half of every period" loading="lazy"></picture></figure>

*Figure 2. The sawtooth, the control voltage and the switch signal they make.*

The upper switch is on from the start of each period until a sawtooth of peak $$V_{ramp}$$ passes the control voltage, so

$$
d = \frac{v_c}{V_{ramp}}
$$

Its gain is $$1/V_{ramp}$$, here 0.5 per volt.

## What the converter asks for

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/modelling-and-control/k1-plant-phase.narrow.svg"><img src="/assets/academy/power-electronics/modelling-and-control/k1-plant-phase.svg" alt="Above, the phase of the converter against frequency: near zero at low frequency, falling steeply at the resonance towards minus 180 degrees, with a dot at minus 160 degrees at 10 kHz. Below, the phase a type 2 adds, which stays below 90 degrees, and the phase a type 3 adds, about 137 degrees at 10 kHz, with a dashed line at the 130 degrees that are needed" loading="lazy"></picture></figure>

*Figure 3. The phase of the converter, and the phase boost of a type 2 and of a type 3 placed by the rule of the next section.*

Past its resonance at 1.29 kHz the converter's phase falls towards −180°, and the zero of the capacitor branch at 31.8 kHz brings only part of it back. A fast loop must cross above the resonance: at a crossover frequency $$f_c$$ of 10 kHz the converter stands at −160.3°.

Every compensator here begins with an integrator, which removes the steady-state error and costs 90°. Zeros and poles add a boost $$\varphi_{boost}$$ to it, and the phase margin, the loop's distance from −180° at the crossover, is

$$
\varphi_m = 180^\circ - 90^\circ
$$

$$
{} + \angle G_{vd}(j 2\pi f_c) + \varphi_{boost}
$$

An integrator alone leaves −70.3°, and a margin of 60° needs a boost of 130.3°. One zero with a pole above it adds less than 90°: a type 2 has one such pair, a type 3 two.

## The type-3 rule

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;k1-loop-gain&quot;,&quot;id&quot;:&quot;compensator&quot;,&quot;kind&quot;:&quot;steps&quot;,&quot;label&quot;:&quot;Kind of compensator&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;k1-loop-gain.f01&quot;,&quot;value&quot;:&quot;Integrator&quot;,&quot;alt&quot;:&quot;Loop gain with the integrator, crossing one at 10 kHz. The compensator adds 0.0 degrees there, the phase margin is −70.3 degrees and the loop is unstable.&quot;,&quot;readouts&quot;:[[&quot;Phase boost at the crossover&quot;,&quot;0.0°&quot;],[&quot;Phase margin&quot;,&quot;−70.3°&quot;],[&quot;Loop&quot;,&quot;unstable&quot;]]},{&quot;frame&quot;:&quot;k1-loop-gain.f02&quot;,&quot;value&quot;:&quot;Type 2&quot;,&quot;alt&quot;:&quot;Loop gain with the type 2, crossing one at 10 kHz. The compensator adds 65.2 degrees there, the phase margin is −5.1 degrees and the loop is unstable.&quot;,&quot;readouts&quot;:[[&quot;Phase boost at the crossover&quot;,&quot;65.2°&quot;],[&quot;Phase margin&quot;,&quot;−5.1°&quot;],[&quot;Loop&quot;,&quot;unstable&quot;]]},{&quot;frame&quot;:&quot;k1-loop-gain&quot;,&quot;value&quot;:&quot;Type 3&quot;,&quot;alt&quot;:&quot;Loop gain with the type 3, crossing one at 10 kHz. The compensator adds 136.5 degrees there, the phase margin is 66.2 degrees and the loop is stable.&quot;,&quot;readouts&quot;:[[&quot;Phase boost at the crossover&quot;,&quot;136.5°&quot;],[&quot;Phase margin&quot;,&quot;66.2°&quot;],[&quot;Loop&quot;,&quot;stable&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/modelling-and-control/k1-loop-gain.narrow.svg"><img src="/assets/academy/power-electronics/modelling-and-control/k1-loop-gain.svg" alt="Above, the magnitude of the loop gain falling through one at 10 kHz. Below, its phase, which dips after the resonance and stands 66 degrees above minus 180 degrees at 10 kHz; a highlighted bar marks that margin" loading="lazy"></picture></figure>

*Figure 4. The loop gain with the type 3. On the AIPE website the compensator can be exchanged for the integrator and the type 2.*

$$
G_c(s)
$$

$$
{} = \frac{\omega_i}{s}\,\frac{(1 + s/\omega_{zc})^2}{(1 + s/\omega_{p1})(1 + s/\omega_{p2})}
$$

Both zeros $$\omega_{zc}$$ sit on the resonance, where they undo the phase fall of the converter's pole pair. The first pole sits on the zero of the capacitor branch and the second at half the switching frequency, against ripple. The gain $$\omega_i$$ (1/s) then sets the loop gain to one at the wanted crossover.

Here the boost is 136.5° and the margin 66.2°. The type 2, with a zero on the resonance and a pole on the capacitor-branch zero, reaches 65.2° and a margin of −5.1°: unstable. A type 2 is enough where the converter falls by little more than 90° at the crossover, as under current-mode control.

The phase of this loop never reaches −180° below half the switching frequency, so the model states no gain margin. That is no licence to raise the gain: near half the switching frequency the model predicts nothing. And 66.2° here belongs to an analogue loop without delay: [The dq frame and the current loop](/academy/power-electronics/dq-frame-and-current-loop/) shows what a digital controller's delay costs.

## A load step in time

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;k1-load-step&quot;,&quot;id&quot;:&quot;crossover&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Crossover frequency&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;k1-load-step.f01&quot;,&quot;value&quot;:&quot;3 kHz&quot;,&quot;alt&quot;:&quot;Type-3 loop crossing at 3 kHz with a phase margin of 48.8 degrees. After the load step the output dips by 167.9 mV and stays within 5 mV of its reference after 840 microseconds.&quot;,&quot;readouts&quot;:[[&quot;Phase margin&quot;,&quot;48.8°&quot;],[&quot;Dip&quot;,&quot;167.9 mV&quot;],[&quot;Back within 5 mV after&quot;,&quot;840 μs&quot;]]},{&quot;frame&quot;:&quot;k1-load-step.f02&quot;,&quot;value&quot;:&quot;5 kHz&quot;,&quot;alt&quot;:&quot;Type-3 loop crossing at 5 kHz with a phase margin of 60.0 degrees. After the load step the output dips by 105.9 mV and stays within 5 mV of its reference after 590 microseconds.&quot;,&quot;readouts&quot;:[[&quot;Phase margin&quot;,&quot;60.0°&quot;],[&quot;Dip&quot;,&quot;105.9 mV&quot;],[&quot;Back within 5 mV after&quot;,&quot;590 μs&quot;]]},{&quot;frame&quot;:&quot;k1-load-step.f03&quot;,&quot;value&quot;:&quot;7 kHz&quot;,&quot;alt&quot;:&quot;Type-3 loop crossing at 7 kHz with a phase margin of 64.3 degrees. After the load step the output dips by 80.1 mV and stays within 5 mV of its reference after 520 microseconds.&quot;,&quot;readouts&quot;:[[&quot;Phase margin&quot;,&quot;64.3°&quot;],[&quot;Dip&quot;,&quot;80.1 mV&quot;],[&quot;Back within 5 mV after&quot;,&quot;520 μs&quot;]]},{&quot;frame&quot;:&quot;k1-load-step&quot;,&quot;value&quot;:&quot;10 kHz&quot;,&quot;alt&quot;:&quot;Type-3 loop crossing at 10 kHz with a phase margin of 66.2 degrees. After the load step the output dips by 60.5 mV and stays within 5 mV of its reference after 450 microseconds.&quot;,&quot;readouts&quot;:[[&quot;Phase margin&quot;,&quot;66.2°&quot;],[&quot;Dip&quot;,&quot;60.5 mV&quot;],[&quot;Back within 5 mV after&quot;,&quot;450 μs&quot;]]},{&quot;frame&quot;:&quot;k1-load-step.f05&quot;,&quot;value&quot;:&quot;15 kHz&quot;,&quot;alt&quot;:&quot;Type-3 loop crossing at 15 kHz with a phase margin of 64.9 degrees. After the load step the output dips by 45.2 mV and stays within 5 mV of its reference after 370 microseconds.&quot;,&quot;readouts&quot;:[[&quot;Phase margin&quot;,&quot;64.9°&quot;],[&quot;Dip&quot;,&quot;45.2 mV&quot;],[&quot;Back within 5 mV after&quot;,&quot;370 μs&quot;]]},{&quot;frame&quot;:&quot;k1-load-step.f06&quot;,&quot;value&quot;:&quot;20 kHz&quot;,&quot;alt&quot;:&quot;Type-3 loop crossing at 20 kHz with a phase margin of 61.9 degrees. After the load step the output dips by 38.1 mV and stays within 5 mV of its reference after 290 microseconds.&quot;,&quot;readouts&quot;:[[&quot;Phase margin&quot;,&quot;61.9°&quot;],[&quot;Dip&quot;,&quot;38.1 mV&quot;],[&quot;Back within 5 mV after&quot;,&quot;290 μs&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/modelling-and-control/k1-load-step.narrow.svg"><img src="/assets/academy/power-electronics/modelling-and-control/k1-load-step.svg" alt="The deviation of the output voltage against time after a load step: a dip of about 60 mV within a few switching periods, a slight overshoot and a slow return to zero; the curves of the switched circuit and of the averaged model lie on each other" loading="lazy"></picture></figure>

*Figure 5. The output voltage after the load current steps from 2.5 A to 3 A, with the crossover at 10 kHz. On the AIPE website the crossover frequency can be changed.*

The loop cannot answer at once: the capacitor supplies the missing current and the output dips until the duty cycle has risen. The load steps at the start of a switching period, and dip and recovery are read on means over each period, so the ripple is not in them.

At a crossover of 10 kHz the switched circuit dips by 60.5 mV and is back within 5 mV after 450 μs; at 3 kHz the dip is 167.9 mV. A step to 5 A drives the control voltage to the peak of the ramp, where this model holds it: the loop is no longer linear, and the dip is 0.51 V where proportion would give 0.30 V.

## The loop lowers the output impedance

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/modelling-and-control/k1-impedance.narrow.svg"><img src="/assets/academy/power-electronics/modelling-and-control/k1-impedance.svg" alt="The magnitude of the output impedance against frequency on logarithmic axes: the open-loop curve peaks at about 4 ohms at the resonance; the closed-loop curve lies far below it at low frequency, peaks at about 0.18 ohms near 5 kHz and joins the open-loop curve above 10 kHz" loading="lazy"></picture></figure>

*Figure 6. The output impedance without the loop and with the type-3 loop.*

The load current acts on the output through the output impedance $$Z_{out}(s)$$ (Ω); the loop divides it:

$$
Z_{out,cl}(s) = \frac{Z_{out}(s)}{1 + T(s)}
$$

Where the loop gain is large the impedance is divided by it: the peak of 4.14 Ω at the resonance is gone, and the largest value is 0.176 Ω at 5.34 kHz. Above the crossover the loop no longer helps and adds a little: at 30 kHz it gives 0.083 Ω against 0.072 Ω in open loop.

## Worked example

The converter and the assumed values stated under Figure 1. Wanted: a crossover at 10 kHz and a phase margin of at least 60°.

1. Converter at the crossover: −160.3°. Integrator alone: margin −70.3°.
2. Boost needed: 130.3°. A type 2 gives 65.2° and a margin of −5.1°: not enough.
3. Type 3: both zeros at 1.29 kHz, poles at 31.8 kHz and 50 kHz, boost 136.5°, margin 66.2°.
4. Switched circuit in time: integrator and type 2 oscillate, the type 3 settles.
5. Load step of Figure 5: dip 60.5 mV in the switched circuit and 61.3 mV in the averaged model, back within 5 mV after 450 μs.

Model results with ideal elements, not a measurement; crossover, margin, load step and band are assumed.

## Try it

```sh
python labs/power-electronics/control_voltage_mode.py
python labs/power-electronics/control_voltage_mode.py --crossover 5e3
python labs/power-electronics/control_voltage_mode.py --step-load 2.4
```

The script needs only Python. It checks the margins' verdicts against a time simulation of the switched circuit and that circuit against the averaged model, and says what `--no-simulation` skipped; `--step-load` is the load resistance after the step, 2.4 Ω for 5 A. Predict first: at 5 kHz, are the phase margin and the dip larger or smaller than at 10 kHz?

## Check yourself

1. At the wanted crossover a converter stands at −150°. Which boost gives a phase margin of 45°, and which kind of compensator can supply it?
2. The ramp of this lesson is doubled to 4 V and the compensator is left as it is. What happens to the loop gain, and does the loop now cross lower or higher?
3. Why can no type 2 give this converter 60° of phase margin at 10 kHz?
4. At 100 Hz the loop gain of the worked example has a magnitude of 99.9 and the open-loop output impedance is 94.8 mΩ. What is the closed-loop output impedance there?
5. The model shows no gain margin for the type-3 loop. May the gain be raised tenfold?

<details markdown="1"><summary>Answers</summary>

1. The integrator alone leaves 180° − 90° − 150° = −60°, so the boost must be 105°. That is more than one zero-pole pair can add: a type 3.
2. The loop gain halves at every frequency (−6 dB). The loop gain falls with frequency, so it reaches one earlier and the loop crosses lower: the lab's functions give 5.47 kHz with a margin of 61.4°.
3. It needs a boost of 130.3°, and one zero with one pole adds less than 90° wherever they are placed. Placed on the corners of the converter they add 65.2°.
4. Beside a loop gain of this size the one hardly counts, and $$\lvert 1 + T \rvert$$ is close to 100: 94.8 mΩ/100 = 0.95 mΩ.
5. Not on this evidence. The crossover would lie beyond half the switching frequency, where the averaged model predicts nothing, and the ripple on the control voltage becomes comparable with the ramp. This analogue modulator adds no delay; a digital controller does, which [Digital control: sampling, delay and discrete compensators](/academy/power-electronics/digital-control-sampling-and-delay/) treats.

</details>

## Where AIPE uses this

No AIPE tool designs a type-2 or type-3 compensator for a buck converter today, so this lab stands on its own. [AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/dab-control.md) designs a related discrete compensator, an integrator with two zeros and one pole, for a dual active bridge, and calls its margins model margins.

The website article [Buck Converter: From Zero to Everything](https://aipel.co.uk/resources/blog/buck-converter-from-zero-to-everything/) names the type 3 without designing one.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- R. W. Erickson and D. Maksimović, *Fundamentals of Power Electronics*, 3rd edition, Springer, 2020: the chapter on controller design.
- J. G. Kassakian, D. J. Perreault, G. C. Verghese and M. F. Schlecht, *Principles of Power Electronics*, 2nd edition, Cambridge University Press, 2023: the chapters on feedback control design.
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/
- MIT 6.302 — Feedback Systems (Spring 2007), https://ocw.mit.edu/courses/6-302-feedback-systems-spring-2007/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Design-oriented analysis of transfer functions](/academy/power-electronics/design-oriented-analysis-of-transfer-functions/). Next: [Current-mode control](/academy/power-electronics/current-mode-control/). This lesson builds on [Averaging and the small-signal model of the buck converter](/academy/power-electronics/averaging-and-the-buck-small-signal-model/) and on [Feedback, loop gain and stability margins](/academy/foundations/feedback-loop-gain-and-stability-margins/), which defines the terms used here.
