---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/04-modeling-and-control/README.md
concept: dynamics-and-control-stage
covers:
- pe.control
- pe.simulation
domain: power-electronics
en_url: /academy/power-electronics/dynamics-and-control/
estimated_time: 30
lab_urls: []
labs: []
lang: en
layout: academy
lesson_format: legacy
lesson_status: outline
lesson_type: stage
level: undergraduate
math: true
module: pe.modelling
next_links:
- title: Magnetics and practical design
  url: /academy/power-electronics/practical-design/
permalink: /academy/power-electronics/dynamics-and-control/
prerequisite_links:
- title: Steady-state converters
  url: /academy/power-electronics/converters/
render_with_liquid: false
source_path: curriculum/04-modeling-and-control/README.md
source_revision: d192b573b3425644a1501a777d93b64eef152922
source_sha256: 558e6d1cb6338cc57dc586c766401bc65f3c6d9fcd37789476b8b4be7a00e012
title: Dynamics, transfer functions and control
track: modelling-and-control
translation_status: original
translations:
  en: /academy/power-electronics/dynamics-and-control/
  zh: null
zh_url: /zh/academy/
---

## Modules of this stage

In the teaching order of the [curriculum map](https://github.com/FulongLi/AIPE-Academy/blob/main/generated/curriculum-map.md), which is the one order of the course:

1. Converter modelling (`pe.modelling`)
2. Feedback and digital control (`pe.control`)

Transfer functions and feedback margins are prepared in the Foundations module `f.signals`. The sections below were written for the first edition of the path and describe the subject as a whole; where they and the map differ, the map decides.

## Purpose

This stage explains how converters move from "they convert power" to "they regulate power predictably."

It is where learners connect circuits, dynamics, feedback, and design-oriented analysis.

## Core Topics

- averaged models and small-signal thinking
- operating point, perturbation, and linearization
- transfer functions and Bode plots
- control-to-output, input-to-output, and output impedance
- feedback loops, compensation, crossover frequency, phase margin, and gain margin
- voltage-mode control, current-mode control, and digital control awareness
- transient response, load steps, startup, and saturation
- simulation workflows for control design

## Must-Know Ideas

- A converter has steady-state behavior and dynamic behavior.
- Feedback improves regulation but can create oscillation if designed poorly.
- A transfer function is a compact way to describe how one signal affects another.
- Stability margins are practical design tools, not just math exercises.
- Digital control adds sampling, delay, quantization, and firmware behavior.

## Practice Projects

- Plot a first-order and second-order Bode response in Python.
- Simulate a converter open-loop and closed-loop.
- Tune a simple compensator and observe load-step response.
- Ask an AI tutor to explain phase margin using a non-math analogy, then verify with equations.

## Exit Criteria

Before moving on, the learner should be able to:

- explain why feedback is needed
- read a Bode plot at a beginner level
- describe gain crossover and phase margin
- connect compensation changes to transient response
- understand the basic purpose of averaged modeling

