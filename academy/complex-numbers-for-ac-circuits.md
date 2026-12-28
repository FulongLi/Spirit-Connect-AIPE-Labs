---
academic_references:
- mit-6-002-2007
- mit-18-03sc-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/circuits/complex-numbers-for-ac-circuits.md
concept: complex-numbers-for-ac-circuits
covers: []
domain: foundations
en_url: /academy/foundations/complex-numbers-for-ac-circuits/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/complex_numbers.py
labs:
- labs/foundations/complex_numbers.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: beginner
math: true
module: f.ac
next_links:
- title: Phasors, impedance and AC power
  url: /academy/foundations/phasors-impedance-and-ac-power/
permalink: /academy/foundations/complex-numbers-for-ac-circuits/
prerequisite_links:
- title: 'Periodic waveforms: average, RMS and harmonics'
  url: /academy/foundations/periodic-waveforms-average-rms-and-harmonics/
render_with_liquid: false
source_path: curriculum/foundations/circuits/complex-numbers-for-ac-circuits.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 34536bb760e4a1756295890fa02d9ba772d167b8b4bceaa82033737a012857c8
title: Complex numbers for AC circuits
track: circuits
translation_status: original
translations:
  en: /academy/foundations/complex-numbers-for-ac-circuits/
  zh: /academy/foundations/complex-numbers-for-ac-circuits-zh/
zh_url: /academy/foundations/complex-numbers-for-ac-circuits-zh/
---

<p class="academy-lesson-position">Lesson 2 of 3 · Waveforms and AC</p>

A sine wave has a size and a position in time, and an ordinary number can hold only one of the two. A complex number holds both, and it is no more than an arrow drawn in a plane.

## What you will be able to do

- Write a complex number in rectangular and in polar form, and convert between the two.
- Add, multiply and divide complex numbers, and say what multiplying by $$j$$ does to an arrow.
- Explain why a sine of any amplitude and phase can be handled as one complex number.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/complex-numbers/k1-arrow.narrow.svg"><img src="/assets/academy/foundations/complex-numbers/k1-arrow.svg" alt="The same arrow drawn twice: left with its length of 100 V and its angle of 60 degrees, right with its horizontal part of 50.0 V and its vertical part of 86.6 V" loading="lazy"></picture></figure>

*Figure 1. One arrow from the origin of a plane: a voltage of 100 V at 60°.*

## Two ways to write one number

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/complex-numbers/k1-quadrants.narrow.svg"><img src="/assets/academy/foundations/complex-numbers/k1-quadrants.svg" alt="Three arrows of length 5 in a plane: to 3 + j4 at 53.1 degrees, to minus 3 + j4 at 126.9 degrees, and dashed to 3 minus j4 at minus 53.1 degrees, opposite to the second" loading="lazy"></picture></figure>

*Figure 2. Three arrows of length 5; the dashed one is where the ratio of the parts alone points.*

In rectangular form a complex number is written by its two parts, $$z = a + jb$$: the real part $$a$$ along the horizontal axis and the imaginary part $$b$$ along the vertical axis. For now the letter $$j$$ only marks the vertical part; mathematicians write $$i$$, which engineers keep for current.

In polar form the same arrow is given by its length $$\lvert z \rvert$$, the magnitude, and its angle $$\theta$$, counted anticlockwise from the horizontal axis:

$$
\lvert z \rvert = \sqrt{a^2 + b^2}
$$

$$
a = \lvert z \rvert\cos\theta
$$

$$
b = \lvert z \rvert\sin\theta
$$

The angle is the arctangent of $$b/a$$ only while $$a$$ is positive. For −3 + j4 the ratio gives −53.1°, the angle of the opposite arrow; the true angle is 180° away, 126.9°, added or subtracted so that the result stays between −180° and 180°. The function `atan2(b, a)` looks at both signs and does this by itself.

## Adding: head to tail

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/complex-numbers/k1-adding.narrow.svg"><img src="/assets/academy/foundations/complex-numbers/k1-adding.svg" alt="An arrow of 230.9 V along the horizontal axis, a second arrow of 100 V at 60 degrees placed at its tip, and the arrow of their sum from the origin, 294 V at 17.1 degrees" loading="lazy"></picture></figure>

*Figure 3. Two voltages added: the second arrow starts where the first one ends.*

Take two RMS voltages of one frequency. $$\underline{V}_1$$ is 230.9 V at 0°, the 400 V/$$\sqrt 3$$ from one line of a 400 V three-phase system to neutral, and $$\underline{V}_2$$ is 100 V at 60°. The underline marks a complex quantity; the next lesson calls such arrows phasors.

To add two arrows, place the tail of the second at the head of the first. In numbers, the horizontal parts add and the vertical parts add:

$$
(a + jb) + (c + jd)
$$

$$
{} = (a + c) + j(b + d)
$$

So addition is done in rectangular form. The sum here is 294 V long, less than the 330.9 V of the two lengths together.

## Multiplying: lengths multiply, angles add

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/complex-numbers/k1-multiplying.narrow.svg"><img src="/assets/academy/foundations/complex-numbers/k1-multiplying.svg" alt="Three arrows of 100 V on a circle: the voltage at 60 degrees, the same voltage times j at 150 degrees, and times j twice at minus 120 degrees, opposite to the first" loading="lazy"></picture></figure>

*Figure 4. The voltage of 100 V at 60°, multiplied by $$j$$ once and twice.*

In polar form, multiplying multiplies the magnitudes and adds the angles; dividing divides the magnitudes and subtracts the angles. With $$\angle z$$ for the angle of $$z$$:

$$
\lvert z\,w \rvert = \lvert z \rvert\,\lvert w \rvert
$$

$$
\angle(z\,w) = \angle z + \angle w
$$

The number $$j$$ is the arrow of length 1 at 90°, so multiplying by it turns any arrow by 90° anticlockwise and leaves its length alone: 100 V at 60° becomes 100 V at 150°. Two such turns reverse the arrow, which is multiplying by −1, so $$j \cdot j = -1$$. Dividing by $$j$$ turns an arrow 90° clockwise, so $$1/j = -j$$.

The mirror image of $$z$$ in the horizontal axis, $$z^* = a - jb$$, is its conjugate. A number times its conjugate is its magnitude squared, $$z\,z^* = \lvert z \rvert^2$$.

## The arrow of length one

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/complex-numbers/k1-unit-arrow.narrow.svg"><img src="/assets/academy/foundations/complex-numbers/k1-unit-arrow.svg" alt="A circle of radius 1 with an arrow at 60 degrees, its horizontal part 0.500 and its vertical part 0.866; a path of ever shorter straight pieces, each at a right angle to the last, runs from 1 on the horizontal axis to the tip of the arrow" loading="lazy"></picture></figure>

*Figure 5. The arrow of length 1 at 60°, and the series that arrives at its tip.*

An arrow of length 1 at the angle $$\theta$$ has the parts $$\cos\theta$$ and $$\sin\theta$$. Euler's formula gives this arrow a short name:

$$
e^{j\theta} = \cos\theta + j\sin\theta
$$

It is stated without proof; the lab checks it with numbers. The exponential function is the sum $$1 + x + x^2/2 + x^3/6 + \dots$$; put $$x = j\theta$$, with the angle in radians (a full turn is $$2\pi$$, so 60° is 1.047 rad). Every term is then turned 90° against the one before, and added one by one the terms spiral in to 0.500 + j 0.866, which is cos 60° + j sin 60°.

Any complex number is its magnitude times such an arrow, $$z = \lvert z \rvert\,e^{j\theta}$$.

## The arrow that turns

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;k1-rotating&quot;,&quot;id&quot;:&quot;angle&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Angle the arrow has turned&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;k1-rotating.f01&quot;,&quot;value&quot;:&quot;0°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 0 degrees, which takes 0.00 ms. Its horizontal part, and the point reached on the cosine curve below it, is 326.6 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;0°&quot;],[&quot;Time&quot;,&quot;0.00 ms&quot;],[&quot;Horizontal part&quot;,&quot;326.6 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f02&quot;,&quot;value&quot;:&quot;30°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 30 degrees, which takes 1.67 ms. Its horizontal part, and the point reached on the cosine curve below it, is 282.8 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;30°&quot;],[&quot;Time&quot;,&quot;1.67 ms&quot;],[&quot;Horizontal part&quot;,&quot;282.8 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating&quot;,&quot;value&quot;:&quot;60°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 60 degrees, which takes 3.33 ms. Its horizontal part, and the point reached on the cosine curve below it, is 163.3 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;60°&quot;],[&quot;Time&quot;,&quot;3.33 ms&quot;],[&quot;Horizontal part&quot;,&quot;163.3 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f04&quot;,&quot;value&quot;:&quot;90°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 90 degrees, which takes 5.00 ms. Its horizontal part, and the point reached on the cosine curve below it, is 0.0 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;90°&quot;],[&quot;Time&quot;,&quot;5.00 ms&quot;],[&quot;Horizontal part&quot;,&quot;0.0 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f05&quot;,&quot;value&quot;:&quot;120°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 120 degrees, which takes 6.67 ms. Its horizontal part, and the point reached on the cosine curve below it, is −163.3 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;120°&quot;],[&quot;Time&quot;,&quot;6.67 ms&quot;],[&quot;Horizontal part&quot;,&quot;−163.3 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f06&quot;,&quot;value&quot;:&quot;150°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 150 degrees, which takes 8.33 ms. Its horizontal part, and the point reached on the cosine curve below it, is −282.8 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;150°&quot;],[&quot;Time&quot;,&quot;8.33 ms&quot;],[&quot;Horizontal part&quot;,&quot;−282.8 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f07&quot;,&quot;value&quot;:&quot;180°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 180 degrees, which takes 10.00 ms. Its horizontal part, and the point reached on the cosine curve below it, is −326.6 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;180°&quot;],[&quot;Time&quot;,&quot;10.00 ms&quot;],[&quot;Horizontal part&quot;,&quot;−326.6 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f08&quot;,&quot;value&quot;:&quot;210°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 210 degrees, which takes 11.67 ms. Its horizontal part, and the point reached on the cosine curve below it, is −282.8 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;210°&quot;],[&quot;Time&quot;,&quot;11.67 ms&quot;],[&quot;Horizontal part&quot;,&quot;−282.8 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f09&quot;,&quot;value&quot;:&quot;240°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 240 degrees, which takes 13.33 ms. Its horizontal part, and the point reached on the cosine curve below it, is −163.3 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;240°&quot;],[&quot;Time&quot;,&quot;13.33 ms&quot;],[&quot;Horizontal part&quot;,&quot;−163.3 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f10&quot;,&quot;value&quot;:&quot;270°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 270 degrees, which takes 15.00 ms. Its horizontal part, and the point reached on the cosine curve below it, is 0.0 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;270°&quot;],[&quot;Time&quot;,&quot;15.00 ms&quot;],[&quot;Horizontal part&quot;,&quot;0.0 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f11&quot;,&quot;value&quot;:&quot;300°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 300 degrees, which takes 16.67 ms. Its horizontal part, and the point reached on the cosine curve below it, is 163.3 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;300°&quot;],[&quot;Time&quot;,&quot;16.67 ms&quot;],[&quot;Horizontal part&quot;,&quot;163.3 V&quot;]]},{&quot;frame&quot;:&quot;k1-rotating.f12&quot;,&quot;value&quot;:&quot;330°&quot;,&quot;alt&quot;:&quot;The arrow, 326.6 V long, has turned 330 degrees, which takes 18.33 ms. Its horizontal part, and the point reached on the cosine curve below it, is 282.8 V.&quot;,&quot;readouts&quot;:[[&quot;Angle&quot;,&quot;330°&quot;],[&quot;Time&quot;,&quot;18.33 ms&quot;],[&quot;Horizontal part&quot;,&quot;282.8 V&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/complex-numbers/k1-rotating.narrow.svg"><img src="/assets/academy/foundations/complex-numbers/k1-rotating.svg" alt="Above, a circle with an arrow 326.6 V long turned 60 degrees and a thick line for its horizontal part; below, a cosine curve drawn sideways with time running downwards; a dotted line joins the tip of the arrow to the point reached on the curve after 3.33 ms, 163.3 V" loading="lazy"></picture></figure>

*Figure 6. An arrow 326.6 V long after 60° of its turn; on the AIPE website the angle can be changed in steps of 30°.*

Let the angle grow steadily with time, $$\theta = \omega t$$, where $$\omega = 2\pi f$$ is the angular frequency in radians per second. The arrow $$e^{j\omega t}$$ then turns once per period, and its horizontal part is a cosine wave: the sine of the last lesson, started 90° earlier. Figure 6 shows an arrow as long as the peak of the 230.9 V sine, 326.6 V, at 50 Hz: after 3.33 ms it has turned 60° and its horizontal part is 163.3 V.

A sine wave of any peak value $$\hat{X}$$ and phase $$\varphi$$ is the horizontal part of one turning arrow, written $$\mathrm{Re}$$ for "the real part of":

$$
\hat{X}\cos(\omega t + \varphi) = \mathrm{Re}\left\{\hat{X}\,e^{j\varphi}\,e^{j\omega t}\right\}
$$

The factor $$e^{j\omega t}$$ is the same for every voltage and current of one frequency, so one sine wave differs from another only in the fixed complex number $$\hat{X}e^{j\varphi}$$. Divided by $$\sqrt 2$$ it is the RMS arrow used above; the next lesson makes that the rule.

The next lesson reads the vertical part instead, the height of the tip: the same wave 90° behind. Every arrow of a circuit is read the same way, so the angles between arrows, all that a calculation uses, do not change.

## Worked example

Two RMS voltages: $$\underline{V}_1$$ is 230.9 V at 0° and $$\underline{V}_2$$ is 100 V at 60°.

1. Rectangular form of $$\underline{V}_2$$: 100 V × cos 60° and 100 V × sin 60°, so $$\underline{V}_2$$ = (50.0 + j 86.6) V. $$\underline{V}_1$$ has no vertical part.
2. Sum, part by part: $$\underline{V}_1 + \underline{V}_2$$ = (280.9 + j 86.6) V.
3. Back to polar form: $$\sqrt{280.9^2 + 86.6^2}$$ V = 294 V, and `atan2` gives 17.1°.
4. Multiply $$\underline{V}_2$$ by $$j$$: 90° more gives 100 V at 150°. The two parts change places and one changes sign: (−86.6 + j 50.0) V.
5. Divide the sum by $$\underline{V}_2$$: 294 V/100 V = 2.94, and 17.1° − 60° = −42.9°.
6. The quotient in rectangular form, by way of the conjugate of $$\underline{V}_2$$: 2.15 − j 2.00.

Exact arithmetic on two given numbers, not a measurement.

## Try it

```sh
python labs/foundations/complex_numbers.py
python labs/foundations/complex_numbers.py --second-angle 90
python labs/foundations/complex_numbers.py --unit-angle 180
```

The script needs only Python and checks its arithmetic against Python's built-in complex numbers. Predict first: with the second voltage at 90°, is the sum longer or shorter than 294 V?

## Check yourself

1. Write a current of 5 A at −36.9° in rectangular form. What is its conjugate, in both forms?
2. Convert −6 − j8 to polar form. Which angle does the arctangent of the ratio give, and what is the right one?
3. Add 230.94 V at 0° and 12.6 V at 64.2°. Give the sum in both forms.
4. Multiply 2 at 30° by 3 at 45°, then divide the first by the second. What is $$1/j$$?
5. At 50 Hz, how long does the turning arrow need for 45° and for 90°? An arrow is 325 V long: what is its horizontal part at those two moments?

<details markdown="1"><summary>Answers</summary>

1. 5 A × cos(−36.9°) = 4.0 A and 5 A × sin(−36.9°) = −3.0 A, so (4.0 − j 3.0) A. The conjugate is its mirror image: (4.0 + j 3.0) A, which is 5 A at +36.9°.
2. The magnitude is $$\sqrt{6^2 + 8^2}$$ = 10. The arctangent of (−8)/(−6) is 53.1°, the angle of 6 + j8. Both parts are negative, so the arrow points the opposite way: 53.1° − 180° = −126.9°.
3. The second voltage is (5.48 + j 11.34) V, so the sum is (236.42 + j 11.34) V, which is 236.7 V at 2.7°. The next lesson meets these two voltages again.
4. Product: 2 × 3 = 6 at 30° + 45° = 75°. Quotient: 2/3 = 0.667 at 30° − 45° = −15°. And $$1/j$$ is 1 at 0° − 90° = −90°, which is $$-j$$: dividing by $$j$$ turns an arrow 90° clockwise.
5. A period is 20 ms, so 45° takes 2.5 ms and 90° takes 5 ms. The horizontal part is 325 V × cos 45° = 229.8 V, and 325 V × cos 90° = 0 V.

</details>

## Where AIPE uses this

[Phasors, impedance and AC power](/academy/foundations/phasors-impedance-and-ac-power/) freezes the turning arrows of a circuit and computes with them. Later, the inverter lessons combine three phase quantities into one rotating vector, the space vector, and [The dq frame and the current loop](/academy/power-electronics/dq-frame-and-current-loop/) looks at it from axes that rotate with it, so that sines become constants. No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- J. W. Nilsson and S. A. Riedel, *Electric Circuits*, 11th edition, Pearson, 2019: the appendix on complex numbers and the chapter on sinusoidal steady-state analysis.
- A. Agarwal and J. H. Lang, *Foundations of Analog and Digital Electronic Circuits*, Morgan Kaufmann, 2005: the appendix on complex numbers.
- MIT 6.002 — Circuits and Electronics (Spring 2007), https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/
- MIT 18.03SC — Differential Equations (Fall 2011), https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/

This lesson has been independently developed by AIPE Academy with reference to the academic scope of the above courses. MIT OpenCourseWare is an external educational resource released under its own licence (generally CC BY-NC-SA 4.0). AIPE Academy is not affiliated with or endorsed by MIT.

Previous: [Periodic waveforms: average, RMS and harmonics](/academy/foundations/periodic-waveforms-average-rms-and-harmonics/). Next: [Phasors, impedance and AC power](/academy/foundations/phasors-impedance-and-ac-power/).
