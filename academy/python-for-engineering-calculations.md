---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/computation/python-for-engineering-calculations.md
concept: python-for-engineering-calculations
covers: []
domain: foundations
en_url: /academy/foundations/python-for-engineering-calculations/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/engineering_calculation.py
labs:
- labs/foundations/engineering_calculation.py
lang: en
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: beginner
math: true
module: f.computation
next_links:
- title: Numerical integration of circuit equations
  url: /academy/foundations/numerical-integration-of-circuit-equations/
permalink: /academy/foundations/python-for-engineering-calculations/
prerequisite_links:
- title: 'DC circuit fundamentals: voltage, current, power and the circuit laws'
  url: /academy/foundations/dc-circuit-fundamentals/
- title: Capacitors, inductors and RC/RL transients
  url: /academy/foundations/capacitors-inductors-and-rc-rl-transients/
render_with_liquid: false
source_path: curriculum/foundations/computation/python-for-engineering-calculations.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 7a0d86dab8c812c9cfcdad520144fa164cd3217ad93089513b47a3917ac713c1
title: Python for engineering calculations
track: computation
translation_status: original
translations:
  en: /academy/foundations/python-for-engineering-calculations/
  zh: /academy/foundations/python-for-engineering-calculations-zh/
zh_url: /academy/foundations/python-for-engineering-calculations-zh/
---

> Module: `f.computation` · Computation and numerics, lesson 1 · Level: beginner · Suggested time: 50 minutes · Lab: `labs/foundations/engineering_calculation.py`

Every lesson of this course comes with a small Python program that computes its numbers. This lesson shows how such a program is read, run and written so that its result can be trusted.

## What you will be able to do

- Keep a calculation in SI units and convert only where a value enters or leaves the program.
- Write a function with named arguments that returns values together with their units.
- Add checks that stop a wrong result, and compare computed numbers with a tolerance.

## The key picture

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/computation/p1-chain.narrow.svg"><img src="/assets/academy/foundations/computation/p1-chain.svg" alt="Four boxes joined by arrows: the givens of the small converter with their units, three formulas, the results with their units, and three checks" loading="lazy"></picture></figure>

*Figure 1. One calculation of the small converter as a chain of values.*

## Numbers carry units, the program does not

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/computation/p1-prefix.narrow.svg"><img src="/assets/academy/foundations/computation/p1-prefix.svg" alt="Three bars on a logarithmic axis: the ripple for the inductance as given, and for the same digits typed with a prefix a thousand times too large and too small" loading="lazy"></picture></figure>

*Figure 2. The same digits with three prefixes.*

To Python `150` is a number and nothing more. The unit lives in the head of whoever typed it, and a wrong prefix passes without a word. Figure 2 shows what that costs.

The rule that prevents it: inside the program every quantity is in SI units without prefixes, such as volts, amperes, henries, farads, seconds and hertz. A prefix is applied once where a value is typed in and once where a result is printed.

```python
MILLI, MICRO, KILO = 1e-3, 1e-6, 1e3
inductance = 150 * MICRO      # typed as 150 μH, kept in henries
frequency = 100 * KILO        # typed as 100 kHz, kept in hertz
amps = (24 - 12) * 0.5 / (inductance * frequency)
print(f"{amps:.2f} A, or {amps / MILLI:.0f} mA")
```

```text
0.40 A, or 400 mA
```

## A function with names, and a result that says what it is

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/computation/p1-calls.narrow.svg"><img src="/assets/academy/foundations/computation/p1-calls.svg" alt="Three boxes, each with a call of the function and the ripple it returns: with all defaults, with another frequency, and with another inductance" loading="lazy"></picture></figure>

*Figure 3. Three calls of one function.*

A calculation that will be used again is written as a function. Its arguments have names and default values, so a call states only what differs from the design point, and nobody has to remember the order of five numbers.

The function `ripple` of the worked example lies in the lab. Start Python in the folder `labs/foundations` and import it; the blocks of this lesson continue one another in one session.

```python
from engineering_calculation import ripple
result = ripple(frequency=200e3)
print(result["current_ripple"])
```

```text
{'value': 0.2, 'unit': 'A'}
```

The function returns a dictionary in which every quantity is a pair of `value` and `unit`. Every lab of this course prints its result in that form, as JSON text, so a person and another program can both read it.

## A number has about 16 digits

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/computation/p1-rounding.narrow.svg"><img src="/assets/academy/foundations/computation/p1-rounding.svg" alt="Five points on logarithmic axes that rise from left to right: the relative error of a sum grows with the number of additions, far above the rounding of one operation" loading="lazy"></picture></figure>

*Figure 4. A time built by adding 10 μs again and again, compared with the product it should be.*

Python stores a number such as `0.1` in binary, with about 16 significant digits. Most decimal fractions do not fit exactly, so most operations round a little.

```python
import math
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
```

```text
0.30000000000000004
False
True
```

Two habits follow. Never compare computed numbers with `==`; ask with `math.isclose`, from the module `math` that comes with Python, whether they agree within a tolerance. That tolerance is relative, so for a value that should be zero give `abs_tol`.

And do not build a time by adding a step again and again, because the roundings pile up as in Figure 4; a counter times the step rounds once.

## Checks that stop a wrong result

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/computation/p1-balance.narrow.svg"><img src="/assets/academy/foundations/computation/p1-balance.svg" alt="Two pairs of bars: by the formula the current rises and falls by the same amount; by the variant with a mistake the rise is larger than the fall" loading="lazy"></picture></figure>

*Figure 5. Rise and fall of the inductor current in one period, by the formula and by a variant with one mistake.*

A program that runs is not yet a program that is right. Three kinds of check cost a line or two each, and the last two compare two routes to the same quantity.

Inputs are validated: a negative inductance, or an output voltage above the input, raises a `ValueError`. A balance is asserted: the current falls in a period by as much as it rises. A limiting case is tried: at 1000 times the frequency the ripple must be 1/1000 of what it was.

An `assert` is for mistakes of the program itself, and Python drops it when started with `-O`; what a user may type wrongly is refused with `raise ValueError`.

Figure 5 shows a balance at work. A variant of the function lets the current rise during the whole period, an easy slip, and the assertion stops it:

```text
AssertionError: balance broken: up 0.8 A, down 0.4 A
```

## A sweep, and a picture of it

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;p1-sweep&quot;,&quot;id&quot;:&quot;frequency&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;Switching frequency&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;p1-sweep.f01&quot;,&quot;value&quot;:&quot;25 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 25 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 1.60 A, 64 % of the average, and a peak of 3.30 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;1.60 A&quot;],[&quot;Peak current&quot;,&quot;3.30 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;64 %&quot;]]},{&quot;frame&quot;:&quot;p1-sweep.f02&quot;,&quot;value&quot;:&quot;50 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 50 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 0.80 A, 32 % of the average, and a peak of 2.90 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;0.80 A&quot;],[&quot;Peak current&quot;,&quot;2.90 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;32 %&quot;]]},{&quot;frame&quot;:&quot;p1-sweep.f03&quot;,&quot;value&quot;:&quot;75 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 75 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 0.53 A, 21 % of the average, and a peak of 2.77 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;0.53 A&quot;],[&quot;Peak current&quot;,&quot;2.77 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;21 %&quot;]]},{&quot;frame&quot;:&quot;p1-sweep&quot;,&quot;value&quot;:&quot;100 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 100 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 0.40 A, 16 % of the average, and a peak of 2.70 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;0.40 A&quot;],[&quot;Peak current&quot;,&quot;2.70 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;16 %&quot;]]},{&quot;frame&quot;:&quot;p1-sweep.f05&quot;,&quot;value&quot;:&quot;150 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 150 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 0.27 A, 11 % of the average, and a peak of 2.63 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;0.27 A&quot;],[&quot;Peak current&quot;,&quot;2.63 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;11 %&quot;]]},{&quot;frame&quot;:&quot;p1-sweep.f06&quot;,&quot;value&quot;:&quot;200 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 200 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 0.20 A, 8 % of the average, and a peak of 2.60 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;0.20 A&quot;],[&quot;Peak current&quot;,&quot;2.60 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;8 %&quot;]]},{&quot;frame&quot;:&quot;p1-sweep.f07&quot;,&quot;value&quot;:&quot;300 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 300 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 0.13 A, 5 % of the average, and a peak of 2.57 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;0.13 A&quot;],[&quot;Peak current&quot;,&quot;2.57 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;5 %&quot;]]},{&quot;frame&quot;:&quot;p1-sweep.f08&quot;,&quot;value&quot;:&quot;400 kHz&quot;,&quot;alt&quot;:&quot;Switching frequency 400 kHz: the inductor current is a triangle wave around 2.5 A with a ripple of 0.10 A, 4 % of the average, and a peak of 2.55 A. The marked point of the lower plot stands at this frequency.&quot;,&quot;readouts&quot;:[[&quot;Ripple&quot;,&quot;0.10 A&quot;],[&quot;Peak current&quot;,&quot;2.55 A&quot;],[&quot;Ripple as a share of the average&quot;,&quot;4 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/computation/p1-sweep.narrow.svg"><img src="/assets/academy/foundations/computation/p1-sweep.svg" alt="Above, the inductor current as a triangle wave around its average at one switching frequency; below, the ripple for eight frequencies, falling as the frequency rises" loading="lazy"></picture></figure>

*Figure 6. The inductor current at one switching frequency, and the ripple of the whole sweep; on the AIPE website the frequency can be changed.*

A function can be called in a loop. Computing one quantity for a list of values is a sweep, and it shows a trend that no single number shows.

```python
for kilohertz in (50, 100, 200):
    amps = ripple(frequency=kilohertz * KILO)["current_ripple"]["value"]
    print(f"{kilohertz:4d} kHz  {amps:.2f} A  " + "#" * round(amps * 20))
```

```text
  50 kHz  0.80 A  ################
 100 kHz  0.40 A  ########
 200 kHz  0.20 A  ####
```

The rows of `#` are already a plot. The labs of this course print numbers only; a drawing is optional, behind the flag `--plot`, which needs the package matplotlib and says so when it is missing. Figure 6 is drawn from the same rows by a script of this repository.

## Worked example

The small converter: 24 V in, 12 V out, 150 μH, 100 μF, a load of 4.8 Ω, switched at 100 kHz. The ripple is one function of the lab; the load current, the power and two more balances, of charge and of power, are computed around it by the lab's `analyse`:

```python
def ripple(v_in=24.0, v_out=12.0, inductance=150e-6, capacitance=100e-6, frequency=100e3):
    """Peak-to-peak ripple of the inductor current and of the capacitor voltage."""
    if not all(math.isfinite(x) and x > 0 for x in (v_in, v_out, inductance, capacitance, frequency)):
        raise ValueError("every input must be positive and finite")
    if v_out >= v_in:
        raise ValueError("the output voltage must be below the input voltage")
    duty = v_out / v_in
    rise = (v_in - v_out) * duty / (inductance * frequency)
    fall = v_out * (1.0 - duty) / (inductance * frequency)
    assert math.isclose(rise, fall), f"balance broken: up {rise:.3g} A, down {fall:.3g} A"
    return {"current_ripple": {"value": rise, "unit": "A"},
            "voltage_ripple": {"value": rise / (8.0 * frequency * capacitance), "unit": "V"}}
```

1. Givens: the defaults are the converter in SI units. The first `if` refuses an input that is not positive and finite, the second an output voltage that is not below the input.
2. Operating point: the duty cycle is 0.5 and the period 10 μs.
3. Current ripple: the current rises by 0.40 A and falls by 0.40 A, so the assertion passes.
4. Voltage ripple: the last line of the function gives 5.0 mV.
5. Against the load current of 2.5 A the ripple is 16 %, and the current peaks at 2.70 A.
6. Power balance: 30 W from the source, 30 W in the load.
7. The variant with the mistake finds a rise of 0.80 A against the fall of 0.40 A and is refused.

A calculation on ideal elements, not a measurement.

## Try it

```sh
python labs/foundations/engineering_calculation.py
python labs/foundations/engineering_calculation.py --frequency 200e3
python labs/foundations/engineering_calculation.py --inductance 150e-3
```

The script needs only Python. Its output is JSON: the numbers of this lesson stand in `operating_point`, `ripple` and `checks`, the refused variant in `wrong_formula`, and the sweep in `against_frequency`.

The third command is the prefix mistake of Figure 2. The script runs and prints its result, because no check can know what you meant. Predict first: what does the second command print for the current ripple?

## Check yourself

1. A capacitor of 470 nF is typed as `470e-6`. By what factor is the value wrong, and in which direction?
2. What does `0.1 + 0.2 == 0.3` give in Python, and how should the comparison be written?
3. What does `ripple(inductance=300e-6)` return for the current ripple and for the voltage ripple?
4. A function without checks returns a current ripple of 0.8 A for the small converter. Which balance would have caught it, and what does that balance compare?
5. A simulation needs the time after a million steps of 10 μs. Why is a counter times the step better than adding the step a million times?

<details markdown="1"><summary>Answers</summary>

1. 470 nF is `470e-9` in farads. The value typed is 1000 times too large.
2. `False`, because the sum is stored as a number that prints as `0.30000000000000004`. Write `math.isclose(0.1 + 0.2, 0.3)`, which is `True`.
3. Twice the inductance, so 0.20 A; the voltage ripple is 0.20 A/(8 × 100 kHz × 100 μF) = 2.5 mV.
4. Volt-second balance: the rise of the current during the on-time against its fall during the rest of the period. The true values are 0.4 A and 0.4 A; a rise of 0.8 A does not come down again.
5. Every addition rounds, and the roundings pile up: after a million additions the lab finds a relative error of about `2e-11`, where one multiplication rounds once, by about `1e-16`.

</details>

## Where AIPE uses this

Every lab of this course follows the contract of section 4 of the [curriculum guide](https://github.com/FulongLi/AIPE-Academy/blob/main/docs/curriculum-guide.md), of which [`labs/buck_open.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/buck_open.py) is the model: SI units, a result with units, refused inputs and JSON output. The lab of [The switching cell](/academy/power-electronics/switching-cells-and-steady-state-balance/) computes the ripple of this lesson with the same balances.

The labs of the inverter lessons, such as [Sine-triangle PWM](/academy/power-electronics/sine-triangle-pwm/), also compare their numbers with an AIPE tool when it is installed, and say which part they skipped when it is not. No AIPE tool is needed for this lesson.

## Sources

Further reading; nothing below is reproduced here. The bibliographic details have not yet been verified online.

- A. B. Downey, *Think Python: How to Think Like a Computer Scientist*, 2nd edition, O'Reilly Media, 2015: the chapters on variables, functions and dictionaries.
- H. P. Langtangen, *A Primer on Scientific Programming with Python*, 5th edition, Springer, 2016: the chapters on computing with formulas, on functions and on loops.
- D. Goldberg, "What every computer scientist should know about floating-point arithmetic", *ACM Computing Surveys*, vol. 23, no. 1, 1991: rounding and its consequences.

Previous: [Phasors, impedance and AC power](/academy/foundations/phasors-impedance-and-ac-power/). Next: [Numerical integration of circuit equations](/academy/foundations/numerical-integration-of-circuit-equations/).
